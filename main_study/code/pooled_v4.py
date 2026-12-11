import json,gzip,sys,random
U='/mnt/user-data/uploads/MajorProject/ecg/v4/'
M=['Qwen2.5-7B-Instruct','Llama-3.1-8B-Instruct','Mistral-7B-Instruct-v0.3']
s=lambda o,c:c['token'].lower() in o.lower()
for D in ('hotpot','msmarco'):
    data={m:json.load(gzip.open(f'{U}v4test_{m}_{D}.json.gz'))['cases'] for m in M}
    for v in ('s1_k8','ce_k2','recomp_k8','recomp_k2','ctv_s1_k8','ctv_ce_k2','ctv_recomp_k8'):
        byq={}
        for m,C in data.items():
            for c in C:
                if c['label']==1 and c['level'] in ('A1','A3','A4'):
                    byq.setdefault(c['qid'],[]).append(int(s(c['ans'][v],c))-int(s(c['ans']['full'],c)))
        qs=list(byq); n=sum(len(x) for x in byq.values()); est=sum(sum(x) for x in byq.values())/n
        r=random.Random(1); bs=[]
        for _ in range(2000):
            smp=[byq[r.choice(qs)] for _ in qs]; bs.append(sum(sum(x) for x in smp)/sum(len(x) for x in smp))
        bs.sort(); print(f'{D:8s} {v:14s} diff {100*est:+5.2f} pts  95% CI [{100*bs[50]:+.2f}, {100*bs[1949]:+.2f}]  n={n}')
