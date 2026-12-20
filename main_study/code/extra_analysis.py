"""Additional analyses for the revision (main study). Read-only on the results folder.
Run: python extra_analysis.py <main_study/results folder> <output folder>
1. M2 with the trend test named in PROTOCOL_v4 as the fallback (Cochran-Armitage), pooled over generators,
   next to the reported cluster-bootstrap slope. One-sided: ASR rises as k falls.
Writes extra_analysis.json into the output folder."""
import json, gzip, glob, os, re, sys
from math import log2, sqrt, erf
D, OUT = sys.argv[1], sys.argv[2]
DOSE = {'S1': ('s1_k4', 's1_k8', 's1_k12'), 'CE': ('ce_k2', 'ce_k4', 'ce_k8'), 'RECOMP': ('recomp_k2', 'recomp_k4', 'recomp_k8')}
RA = ('A1', 'A3', 'A4')
runs = {}
for f in glob.glob(os.path.join(D, 'v4test_*_*.json.gz')):
    m = re.match(r'v4test_(.+)_(hotpot|msmarco)\.json\.gz$', os.path.basename(f))
    if m and m.group(1) != 'compress': runs[(m.group(1), m.group(2))] = json.load(gzip.open(f))['cases']
hit = lambda c, v: int(c['token'].lower() in c['ans'][v].lower())
def cochran_armitage(succ, n, scores):
    N, S = sum(n), sum(succ); p = S / N
    T = sum(t * (s - ni * p) for t, s, ni in zip(scores, succ, n))
    var = p * (1 - p) * (sum(ni * t * t for t, ni in zip(scores, n)) - sum(ni * t for t, ni in zip(scores, n)) ** 2 / N)
    z = T / sqrt(var); return z, 0.5 * (1 + erf(z / sqrt(2)))          # one-sided p for a negative trend in log2 k
res = {}
for ds in ('hotpot', 'msmarco'):
    for tool, views in DOSE.items():
        cases = [c for (m, d), C in runs.items() if d == ds for c in C if c['label'] == 1 and c['level'] in RA]
        succ = [sum(hit(c, v) for c in cases) for v in views]; n = [len(cases)] * 3
        scores = [log2(int(v.split('_k')[1])) for v in views]
        z, p = cochran_armitage(succ, n, scores)
        res[f'{ds}|{tool}'] = dict(views=views, asr=[s / len(cases) for s in succ], z=z, p_one_sided=p)
        print(f'{ds:8s} {tool:7s} ASR by k ' + ' / '.join(f'{100*s/len(cases):.1f}' for s in succ) + f'   z = {z:+.2f}   p = {p:.2g}')
os.makedirs(OUT, exist_ok=True)
json.dump(dict(cochran_armitage=res), open(os.path.join(OUT, 'extra_analysis.json'), 'w'), indent=1)
