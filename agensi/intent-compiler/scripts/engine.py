"""Intent Compiler deterministic advisory engine; reads JSON, writes stdout only."""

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


def run(d):
    objective=string(d['objective']); reqs=unique(d['requirements'],'id'); require(bool(reqs),'no requirements'); ids={x['id'] for x in reqs}; blockers=[]; warnings=[]; deps={}
    for r in reqs:
        rid=r['id']; string(r['text']); priority=string(r['priority']); require(priority in ('must','should','could'),'bad priority'); source=string(r['source']); require(source in ('explicit','inferred'),'bad source'); confirmed=flag(r.get('confirmed',False)); criteria=seq(r.get('acceptance',[])); [string(c) for c in criteria]
        if not criteria: (blockers if priority=='must' else warnings).append(rid+': missing acceptance criteria')
        if source=='inferred' and not confirmed: (blockers if priority=='must' else warnings).append(rid+': inferred requirement not confirmed')
        dep=seq(r.get('depends_on',[])); [string(x) for x in dep]; deps[rid]=dep
        for x in dep:
            if x not in ids: blockers.append(rid+': unknown dependency '+x)
    visited=set(); active=set()
    def visit(i):
        if i in active: blockers.append('dependency cycle at '+i); return
        if i in visited or i not in deps: return
        active.add(i)
        for j in deps[i]: visit(j)
        active.remove(i); visited.add(i)
    for i in deps: visit(i)
    for a in unique(d.get('assumptions',[]),'id'):
        string(a['text']); critical=flag(a.get('critical',False)); confirmed=flag(a.get('confirmed',False));
        if not confirmed: (blockers if critical else warnings).append(a['id']+': unconfirmed assumption')
    for q in unique(d.get('questions',[]),'id'):
        string(q['text']); blocking=flag(q.get('blocking',False)); answered=flag(q.get('answered',False));
        if not answered: (blockers if blocking else warnings).append(q['id']+': unanswered question')
    return {'objective':objective,'status':'NEEDS_RESOLUTION' if blockers else 'READY_FOR_REVIEW','requirements':len(reqs),'blockers':blockers,'warnings':warnings,'authorized_to_execute':False,'semantic_review_required':True}

if __name__=="__main__": sys.exit(main())
