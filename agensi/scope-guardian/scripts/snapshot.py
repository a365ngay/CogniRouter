"""Capture hashes of tracked and nonignored untracked regular files; no repo writes."""
import argparse, hashlib, json, os, stat, subprocess, sys
from pathlib import Path

def capture(root, max_bytes=16*1024*1024):
    root=Path(root).resolve(strict=True)
    env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
    for key in ('GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_COMMON_DIR','GIT_PREFIX'):
        env.pop(key,None)
    def git(*args): return subprocess.check_output(['git','-C',str(root),*args],env=env,stderr=subprocess.PIPE,timeout=30)
    actual=Path(os.fsdecode(git('rev-parse','--show-toplevel').rstrip(b'\n'))).resolve()
    if actual!=root: raise ValueError('pass the Git worktree root')
    raw=git('ls-files','-z','--cached','--others','--exclude-standard'); files={}; warnings=[]
    for name in sorted(set(raw.split(b'\0'))-{b''}):
        rel=os.fsdecode(name); p=root/rel
        try:
            if any(ord(c)<32 or 0xD800<=ord(c)<=0xDFFF for c in rel) or '\\' in rel: warnings.append('unsupported path: '+ascii(rel)); continue
            if p.is_symlink() or any(x.is_symlink() for x in p.parents if x!=root and root in x.parents): warnings.append('symlink skipped: '+rel); continue
            if not p.exists(): continue
            if not p.is_file() or not p.resolve().is_relative_to(root): warnings.append('nonregular or external path: '+rel); continue
            if p.stat().st_size>max_bytes: warnings.append('oversized file: '+rel); continue
            with p.open('rb') as f: data=f.read(max_bytes+1)
            if len(data)>max_bytes: warnings.append('oversized file: '+rel); continue
            files[rel]=hashlib.sha256(data).hexdigest()
        except OSError: warnings.append('unreadable file: '+rel)
    return {'files':files,'warnings':warnings}

def main():
    for stream in (sys.stdout, sys.stderr):
        try: stream.reconfigure(encoding='utf-8')
        except (AttributeError, ValueError): pass
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('repo'); p.add_argument('--max-bytes',type=int,default=16*1024*1024); a=p.parse_args()
    try:
        if a.max_bytes<1: raise ValueError('max bytes must be positive')
        print(json.dumps(capture(a.repo,a.max_bytes),indent=2,ensure_ascii=False))
    except (OSError,ValueError,subprocess.SubprocessError) as e: print(str(e),file=sys.stderr); return 2
    return 0
if __name__=='__main__': sys.exit(main())
