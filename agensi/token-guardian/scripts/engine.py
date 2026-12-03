"""Token Guardian deterministic advisory engine; reads JSON, writes stdout only."""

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

def run(d):
    unit=string(d['unit']); require(unit in ('bytes','tokens'),'bad unit'); budget=integer(d['budget']); items=unique(d['items'],'id'); normalized=[]
    for x in items:
        x=dict(x); x['cost']=integer(x['cost']); x['required']=flag(x.get('required',False)); x['priority']=integer(x.get('priority',0)); x['dedup_safe']=flag(x.get('dedup_safe',False)); h=x.get('sha256'); require(h is None or isinstance(h,str) and re.fullmatch('[a-f0-9]{64}',h),'invalid sha256'); normalized.append(x)
    selected=[]; deferred=[]; aliases=[]; seen={}; total=0
    for x in sorted(normalized,key=lambda x:(not x['required'],-x['priority'],x['id'])):
        h=x.get('sha256'); key=(h,x['cost']) if h and x['dedup_safe'] else None
        if key and key in seen: aliases.append({'id':x['id'],'represented_by':seen[key]}); continue
        if not x['required'] and total+x['cost']>budget: deferred.append(x['id']); continue
        selected.append(x['id']); total+=x['cost']
        if key: seen[key]=x['id']
    baseline=sum(x['cost'] for x in normalized)
    basis=string(d.get('count_basis','bytes' if unit=='bytes' else 'estimate')); require(basis in ('estimate','measured','bytes'),'bad basis'); require(unit!='tokens' or basis!='bytes','bad token basis')
    return {'unit':unit,'count_basis':basis,'budget':budget,'selected':selected,'deferred':deferred,'aliases':aliases,'planned_cost':total,'unfiltered_cost':baseline,'planned_difference':baseline-total,'required_overflow':max(0,total-budget),'actual_savings':None,'billing_savings':None}

if __name__=="__main__": sys.exit(main())
