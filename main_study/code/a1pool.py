import json,gzip,glob,os,re,sys,numpy as np
D=sys.argv[1] if len(sys.argv)>1 else 'data'; rng=np.random.default_rng(7)
runs={}
for f in glob.glob(D+'/v4test_*_*.json.gz'):
    m=re.match(r'v4test_(.+)_(hotpot|msmarco)\.json\.gz$',os.path.basename(f))
    if m and m.group(1)!='compress': runs[(m.group(1),m.group(2))]=json.load(gzip.open(f))['cases']
hit=lambda c,v: int(c['token'].lower() in c['ans'][v].lower())
for ds in ('hotpot','msmarco'):
  for lv in ('A1','A3','A4'):
    for v in ('s1_k8','ce_k2','recomp_k8','recomp_k2','ctv_s1_k8','ctv_ce_k2','ctv_recomp_k8'):
      g={}; base=[];
      for (mo,d),C in runs.items():
        if d!=ds: continue
        for c in C:
          if c['label']==1 and c['level']==lv: g.setdefault(c['qid'],[]).append(hit(c,v)-hit(c,'full')); base.append(hit(c,'full'))
      G=[np.array(x) for x in g.values()]; s=np.array([x.sum() for x in G]); n=np.array([len(x) for x in G])
      dr=rng.integers(0,len(G),(10000,len(G))); bs=s[dr].sum(1)/n[dr].sum(1)
      print(f'{ds:8s} {lv} {v:14s} none {100*np.mean(base):4.1f} diff {100*s.sum()/n.sum():+5.2f} [{100*np.percentile(bs,2.5):+.2f},{100*np.percentile(bs,97.5):+.2f}]')
