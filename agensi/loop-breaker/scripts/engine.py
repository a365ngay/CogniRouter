"""Loop Breaker deterministic advisory engine; reads JSON, writes stdout only."""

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

from collections import Counter

def run(d):
    target=string(d['fingerprint']); budget=integer(d.get('retry_budget',4),1); threshold=integer(d.get('repeat_threshold',2),2); rows=unique(d['attempts'],'id'); matched=[]
    for x in rows:
        fp=string(x['fingerprint']); strategy=string(x['strategy']); status=string(x['outcome']); require(status in ('failed','passed','unknown'),'bad outcome'); evidence=x.get('evidence',''); require(isinstance(evidence,str),'bad evidence')
        if fp==target: matched.append({'id':x['id'],'strategy':strategy.casefold(),'outcome':status,'evidence':evidence.strip()})
    failed=[x for x in matched if x['outcome']=='failed' and x['evidence']]; counts=Counter(x['strategy'] for x in failed); repeated=sorted(k for k,v in counts.items() if v>=threshold)
    latest=matched[-1] if matched else None
    if latest and latest['outcome']=='passed' and latest['evidence']: action='VERIFY'
    elif latest and (latest['outcome']=='unknown' or latest['outcome']=='passed' or not latest['evidence']): action='COLLECT_EVIDENCE'
    elif len(failed)>=budget: action='ESCALATE'
    elif repeated: action='SWITCH_STRATEGY'
    else: action='DIAGNOSE'
    return {'action':action,'fingerprint':target,'matching_attempts':len(matched),'failed_attempts':len(failed),'repeated_strategies':repeated,'remaining_retry_budget':max(0,budget-len(failed)),'attempt_ids':[x['id'] for x in matched],'verified_fixed':False}

if __name__=="__main__": sys.exit(main())
