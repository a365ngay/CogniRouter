"""Scope Guardian deterministic advisory engine; reads JSON, writes stdout only."""

import argparse, json, sys
from pathlib import Path

def require(condition, message):
    if not condition: raise ValueError(message)

def obj(v):
    require(isinstance(v,dict),'expected object'); return v

def seq(v):
    require(isinstance(v,list),'expected list'); return v

def string(v):
    require(isinstance(v,str) and bool(v.strip()),'expected nonempty string'); return v.strip()

def integer(v, low=0):
    require(type(v) is int and v>=low,'invalid integer'); return v

def flag(v):
    require(type(v) is bool,'expected boolean'); return v

def unique(rows,key):
    seen=set()
    for row in seq(rows):
        k=string(obj(row).get(key)); require(k==row[key],'ID has surrounding whitespace'); require(k not in seen,'duplicate '+key); seen.add(k)
    return rows

def utf8_streams():
    # Windows consoles and pipes default to a legacy code page; JSON output may hold non-ASCII text.
    for stream in (sys.stdout, sys.stderr):
        try: stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError): pass

def main():
    utf8_streams()
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('input',help='JSON input file or - for stdin'); a=p.parse_args()
    try:
        if a.input=='-': data=sys.stdin.buffer.read(4000001)
        else:
            with Path(a.input).open('rb') as f: data=f.read(4000001)
        require(len(data)<=4000000,'input too large')
        raw=data.decode('utf-8-sig')  # accept a BOM (PowerShell, Notepad) and any line endings
        result=run(obj(json.loads(raw))); print(json.dumps(result,ensure_ascii=False,indent=2,allow_nan=False))
    except (ValueError, TypeError, KeyError, OSError, RecursionError) as e:
        print(json.dumps({'error':str(e)},ensure_ascii=False),file=sys.stderr); return 2
    return 0

import fnmatch, re

def path(v):
    original=v; v=string(v); require(original==v,'path has surrounding whitespace'); require(not v.startswith('/') and not re.match(r'^[A-Za-z]:',v) and '\\' not in v and all(ord(c)>=32 for c in v) and all(p not in ('','.','..') for p in v.split('/')),'unsafe path'); return v

def snap(v):
    v=obj(v); files=obj(v['files']); result={}
    for k,h in files.items():
        k=path(k); require(isinstance(h,str) and re.fullmatch('[a-f0-9]{64}',h),'bad hash'); result[k]=h
    return result,seq(v.get('warnings',[]))

def run(d):
    allow=[path(x) for x in seq(d.get('allow',[]))]; protect=[path(x) for x in seq(d.get('protect',[]))]; warnings=[]
    if 'before' in d or 'after' in d:
        require('before' in d and 'after' in d and 'changes' not in d,'provide either changes or both snapshots')
        a,wa=snap(d['before']); b,wb=snap(d['after']); warnings=wa+wb; changes=[k for k in sorted(a.keys()|b.keys()) if a.get(k)!=b.get(k)]
    else: changes=sorted(set(path(x) for x in seq(d['changes'])))
    rows=[]
    for k in changes:
        status='PROTECTED' if any(fnmatch.fnmatchcase(k,p) for p in protect) else 'IN_SCOPE' if any(fnmatch.fnmatchcase(k,p) for p in allow) else 'OUT_OF_SCOPE'; rows.append({'path':k,'status':status})
    flagged=[r for r in rows if r['status']!='IN_SCOPE']; return {'status':'REVIEW_REQUIRED' if flagged or warnings else 'PATH_CHECK_CLEAR','changes':rows,'flagged':flagged,'coverage_warnings':warnings,'semantic_review_required':True,'write_blocked':False}

if __name__=="__main__": sys.exit(main())
