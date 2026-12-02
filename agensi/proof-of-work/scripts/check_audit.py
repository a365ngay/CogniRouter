#!/usr/bin/env python3
"""Conservative report/integrity checker. No network, no subprocess execution."""
import argparse
import hashlib
import json
import re
import sys
from pathlib import Path, PurePosixPath, PureWindowsPath

MAX_JSON = 5 * 1024 * 1024
MAX_FILE = 128 * 1024 * 1024
MAX_ROWS = 2000
STATUSES = ('PASS', 'PARTIAL', 'FAIL', 'UNKNOWN', 'N/A')
KINDS = ('local-file', 'observed-tool', 'supplied-report', 'claim')
DIRECT = {'local-file', 'observed-tool', 'supplied-report'}

class Invalid(ValueError):
    pass

def require(ok, msg):
    if not ok:
        raise Invalid(msg)

def fields(obj, required, optional=()):
    require(isinstance(obj, dict), 'Expected object')
    require(set(required) <= obj.keys(), 'Missing fields: ' + ', '.join(sorted(set(required) - obj.keys())))
    require(obj.keys() <= set(required) | set(optional), 'Unexpected fields: ' + ', '.join(sorted(obj.keys() - (set(required) | set(optional)))))

def string(value, name, limit=20000):
    require(isinstance(value, str) and bool(value.strip()) and len(value) <= limit, f'Invalid {name}')

def array(value, name):
    require(isinstance(value, list) and len(value) <= MAX_ROWS, f'Invalid {name} array')

def no_duplicates(pairs):
    result = {}
    for k, v in pairs:
        require(k not in result, f'Duplicate JSON key: {k}')
        result[k] = v
    return result

def load_json(path):
    with path.open('rb') as f:
        data = f.read(MAX_JSON + 1)
    require(len(data) <= MAX_JSON, 'JSON size limit exceeded')
    return json.loads(data, object_pairs_hook=no_duplicates)

def safe_path(root, value):
    string(value, 'path', 1024)
    p = PurePosixPath(value)
    w = PureWindowsPath(value)
    require(not p.is_absolute() and not w.drive and not w.root and '\\' not in value and ':' not in value and '\x00' not in value, 'Only relative POSIX paths allowed')
    require(all(x not in ('', '.', '..') for x in value.split('/')), 'Unsafe path component')
    candidate = root
    for part in p.parts:
        candidate = candidate / part
        require(not candidate.is_symlink(), 'Symlink evidence prohibited')
    require(candidate.resolve().is_relative_to(root), 'Path escapes approved root')
    require(candidate.is_file(), 'Evidence is not an accessible regular file')
    return candidate

def check_local(ev, root):
    if root is None:
        return 'UNAVAILABLE', 'No approved root provided'
    try:
        p = safe_path(root, ev['path'])
        h = hashlib.sha256()
        excerpt_data = bytearray() if 'excerpt' in ev else None
        total = 0
        with p.open('rb') as f:
            while True:
                chunk = f.read(1024 * 1024)
                if not chunk:
                    break
                total += len(chunk)
                require(total <= MAX_FILE, 'Evidence file exceeds checker limit')
                h.update(chunk)
                if excerpt_data is not None:
                    require(total <= MAX_JSON, 'Text excerpt file exceeds 5 MiB limit')
                    excerpt_data.extend(chunk)
        require(h.hexdigest() == ev['sha256'], 'SHA-256 mismatch')
        if excerpt_data is not None:
            lines = excerpt_data.decode('utf-8').splitlines()
            x = ev['excerpt']
            require(x['end_line'] <= len(lines), 'Excerpt out of range')
            require('\n'.join(lines[x['start_line']-1:x['end_line']]) == x['text'], 'Excerpt mismatch')
        return 'MATCH', 'Hash and optional exact excerpt match; semantic correctness not checked'
    except (OSError, ValueError, UnicodeError) as e:
        return 'UNRESOLVED', str(e)

def validate(audit, root=None):
    fields(audit, ('schema_version','task','baseline','revision','scope','methods','limitations','criteria','evidence','decision'))
    require(audit['schema_version'] == '1.0', 'Unsupported schema version')
    for key in ('task','baseline','revision','scope'):
        string(audit[key], key)
    for key in ('methods','limitations'):
        array(audit[key], key)
        for v in audit[key]: string(v, key)
    array(audit['criteria'], 'criteria'); array(audit['evidence'], 'evidence')
    require(len(audit['criteria']) + len(audit['evidence']) <= MAX_ROWS, 'Combined record limit exceeded')
    evidence = {}; checks = []
    for e in audit['evidence']:
        fields(e, ('id','kind','origin','locator','revision','observation','limitations'), ('path','sha256','excerpt'))
        for k in ('id','origin','locator','revision','observation','limitations'): string(e[k], k)
        require(e['id'] not in evidence, 'Duplicate evidence ID: ' + e['id'])
        require(e['kind'] in KINDS, 'Invalid evidence kind')
        if e['kind'] == 'local-file':
            require('path' in e and 'sha256' in e, 'Local evidence needs path and sha256')
            string(e['path'], 'path', 1024)
            require(isinstance(e['sha256'], str) and re.fullmatch('[0-9a-f]{64}', e['sha256']) is not None, 'Invalid sha256')
            if 'excerpt' in e:
                x = e['excerpt']; fields(x, ('start_line','end_line','text'))
                require(type(x['start_line']) is int and type(x['end_line']) is int and 1 <= x['start_line'] <= x['end_line'], 'Invalid excerpt range')
                require(isinstance(x['text'], str) and len(x['text']) <= 20000, 'Invalid excerpt text')
            state, note = check_local(e, root)
        else:
            require(not {'path','sha256','excerpt'}.intersection(e), 'Local fields on nonlocal evidence')
            state, note = 'NOT_CHECKED', 'External observation/claim not independently authenticated'
        evidence[e['id']] = (e, state)
        checks.append({'id': e['id'], 'state': state, 'note': note})
    seen = set(); unresolved = []; blockers = []; critical = []; counts = {s:0 for s in STATUSES}
    optional_counts = {s:0 for s in STATUSES}
    for c in audit['criteria']:
        fields(c, ('id','requirement','baseline_ref','required','critical','critical_reason','status','evidence_ids','rationale'))
        for k in ('id','requirement','baseline_ref','rationale'): string(c[k], k)
        require(c['id'] not in seen, 'Duplicate criterion ID: ' + c['id']); seen.add(c['id'])
        require(type(c['required']) is bool and type(c['critical']) is bool, 'Flags must be booleans')
        require(not c['critical'] or c['required'], 'Critical criterion must be required')
        if c['critical']: string(c['critical_reason'], 'critical_reason')
        else: require(c['critical_reason'] == '', 'Noncritical reason must be empty')
        require(c['status'] in STATUSES, 'Invalid criterion status')
        array(c['evidence_ids'], 'evidence_ids')
        for eid in c['evidence_ids']: string(eid, 'evidence ID'); require(eid in evidence, 'Unknown evidence ID: ' + eid)
        require(len(set(c['evidence_ids'])) == len(c['evidence_ids']), 'Duplicate evidence link')
        refs = [evidence[i] for i in c['evidence_ids']]
        status = c['status']
        if status in ('PASS','PARTIAL','FAIL'):
            require(any(e['kind'] in DIRECT for e, _ in refs), 'Direct evidence required for ' + c['id'])
            if any(st in ('UNRESOLVED','UNAVAILABLE') for e, st in refs if e['kind']=='local-file'):
                unresolved.append(c['id']); status = 'UNKNOWN'
        bucket = counts if c['required'] else optional_counts
        bucket[status] += 1
        if c['required'] and status not in ('PASS','N/A'):
            blockers.append(c['id'])
            if c['critical']: critical.append(c['id'])
    denominator = sum(counts[s] for s in STATUSES if s != 'N/A')
    decision = 'READY' if denominator and not blockers else 'NOT_READY'
    require(audit['decision'] in ('READY','NOT_READY'), 'Invalid reported decision')
    # Unresolved local evidence may downgrade the claimed decision; report exit 1 rather than silently approve.
    if not unresolved:
        require(audit['decision'] == decision, 'Reported decision disagrees with mandatory gate')
    local_issues = any(c['state'] in ('UNAVAILABLE','UNRESOLVED') for c in checks)
    return {'structural_valid': True, 'integrity_state': 'UNRESOLVED' if local_issues else 'CHECKED_WITH_LIMITATIONS',
            'claimed_decision': audit['decision'], 'computed_decision': decision,
            'required_counts': counts, 'optional_counts': optional_counts,
            'applicable_required': denominator, 'verified_fraction': f"{counts['PASS']}/{denominator}" if denominator else None,
            'required_blockers': blockers, 'critical_blockers': critical, 'downgraded_to_unknown': unresolved,
            'evidence_checks': checks, 'limitations': ['Does not establish semantic truth, source authenticity, applicability or evidence sufficiency.', 'Decision uses reviewer-supplied statuses, subject to local integrity downgrades.', 'Use a stable trusted evidence snapshot; concurrent filesystem changes are not defended against.']}, (1 if local_issues else 0)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('audit', type=Path); p.add_argument('--root', type=Path); p.add_argument('--out', type=Path)
    args = p.parse_args()
    try:
        root = args.root.resolve(strict=True) if args.root else None
        require(root is None or root.is_dir(), 'Root must be a directory')
        result, code = validate(load_json(args.audit), root)
    except (ValueError, OSError, TypeError, RecursionError) as e:
        result, code = {'structural_valid': False, 'error': str(e)}, 2
    payload = json.dumps(result, indent=2, ensure_ascii=False) + '\n'
    if args.out:
        try:
            with args.out.open('x', encoding='utf-8') as f: f.write(payload)
        except OSError as e:
            print(f'Cannot create output: {e}', file=sys.stderr); return 2
    else: print(payload, end='')
    return code

if __name__ == '__main__':
    sys.exit(main())
