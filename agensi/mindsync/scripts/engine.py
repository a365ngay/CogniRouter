"""MindSync deterministic advisory engine; reads JSON, writes stdout only."""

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

import re
KEY=re.compile(r'^[a-z][a-z0-9_.-]{0,79}$')
SECRET=re.compile(r'(?i)(api[_ -]?key|password|bearer\s+|secret|private[_ -]?key|sk-[a-z0-9]{10,}|[\w.+-]+@[\w.-]+\.[a-z]{2,})')

def rule(r):
    r=obj(r); k=string(r['key']); require(KEY.fullmatch(k),'invalid key'); scope=string(r['scope']); value=string(r['value']); source=string(r['source']); require(len(value)<=500 and len(source)<=160,'rule too long')
    return {'key':k,'scope':scope,'value':value,'source':source}

def unsafe(r): return bool(SECRET.search(r['value']+' '+r['source']))

def run(d):
    profile={}; pending=[]; conflicts=[]; rejected=[]; applied=[]
    for raw in seq(d.get('profile',[])):
        r=rule(raw); key=(r['scope'],r['key']); require(key not in profile,'duplicate profile key'); require(not unsafe(r),'unsafe existing rule'); profile[key]=r
    for raw in seq(d.get('candidates',[])):
        r=rule(raw); key=(r['scope'],r['key']); approved=flag(raw.get('approved',False)); replace=flag(raw.get('replace',False))
        if flag(raw.get('sensitive',False)) or unsafe(r): rejected.append({'key':r['key'],'reason':'sensitive or suspected secret'}); continue
        if not approved: pending.append(r); continue
        if key in profile and profile[key]['value']!=r['value'] and not replace: conflicts.append({'existing':profile[key],'proposed':r}); continue
        profile[key]=r; applied.append(r['key'])
    scope=string(d.get('scope','global')); active={r['key']:r for r in profile.values() if r['scope']=='global'}; active.update({r['key']:r for r in profile.values() if r['scope']==scope})
    return {'proposed_profile':list(profile.values()),'active_rules':list(active.values()),'applied':applied,'pending':pending,'conflicts':conflicts,'rejected':rejected,'persisted':False}

if __name__=="__main__": sys.exit(main())
