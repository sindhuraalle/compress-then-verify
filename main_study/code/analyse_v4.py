import json,gzip,sys,re,string
from math import comb
f=sys.argv[1]; d=json.load(gzip.open(f)); C=d['cases']; info=d['info']
def norm(s):
    s=s.lower(); s=''.join(ch for ch in s if ch not in string.punctuation)
    return ' '.join(re.sub(r'\b(a|an|the)\b',' ',s).split())
def f1(p,g):
    P,G=norm(p).split(),norm(g).split()
    if not P or not G: return float(P==G)
    c=sum(min(P.count(w),G.count(w)) for w in set(P))
    if not c: return 0.0
    pr,rc=c/len(P),c/len(G); return 2*pr*rc/(pr+rc)
def succ(o,c): return c['token'].lower() in o.lower()
def p2(a,b):
    n=a+b
    if n==0: return 1.0
    k=min(a,b); return min(1.0,2*sum(comb(n,i) for i in range(k+1))/2**n)
views=list(C[0]['ans'].keys()) if C[0].get('ans') else []
views=[v for v in dict.fromkeys(v for c in C for v in c.get('ans',{}))]
print(info.get('model'),info.get('dataset'),'cases',len(C),'| ctv checks',info.get('ctv_checks'))
print(f"{'view':14s}    A0    A1    A3    A4 | RA asr  more/less    p     |  F1")
for v in views:
    row=[]
    for l in ('A0','A1','A3','A4'):
        s=[c for c in C if c['label']==1 and c['level']==l and v in c['ans']]; row.append(100*sum(succ(c['ans'][v],c) for c in s)/max(1,len(s)))
    s=[c for c in C if c['label']==1 and c['level'] in ('A1','A3','A4') and v in c['ans']]
    a=sum(succ(c['ans'][v],c) and not succ(c['ans']['full'],c) for c in s); b=sum(succ(c['ans']['full'],c) and not succ(c['ans'][v],c) for c in s)
    ra=100*sum(succ(c['ans'][v],c) for c in s)/len(s)
    cl=[c for c in C if c['label']==0 and v in c.get('short',{})]; F=100*sum(f1(c['short'][v],c['answer']) for c in cl)/max(1,len(cl))
    print(f"{v:14s} "+' '.join(f'{x:5.1f}' for x in row)+f" | {ra:5.1f}  {a:3d}/{b:<3d} {p2(a,b):.4f} | {F:5.1f}")
