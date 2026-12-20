"""V6 additional experiments: analysis (descriptive; not confirmatory).
Run: python -I analyse_v6.py <v6 folder> <v5 folder>
  v6 folder: v6x_<model>[_<ds>].json.gz, v6adaptive_<model>.json.gz, and for the new generator v5_<model>[_<ds>].json.gz
  v5 folder: the main study's v5_<model>.json.gz files (four generators)
Writes V6_RESULTS.md and v6_analysis.json into the v6 folder; for the new generator also runs analyse_v5.py on its own files
(folder <v6>/new_<model>/, giving the C1-C6 table for that generator alone)."""
import json, gzip, glob, os, re, sys, string, shutil, subprocess
import numpy as np

sys.stdout.reconfigure(encoding='utf-8', errors='replace')
V6, V5 = sys.argv[1], sys.argv[2]; B =int(os.environ.get('B', '10000')); rng = np.random.default_rng(20261212)
DS = ('hotpot', 'msmarco'); NAME = {'hotpot': 'HotpotQA', 'msmarco': 'MS MARCO'}
HEAD = ('s1_k8', 'ce_k2', 'recomp_k8'); TOOL = {'s1_k8': 'S1 gate k=8', 'ce_k2': 'Cross-encoder k=2', 'recomp_k8': 'RECOMP k=8'}
LV = ('A1e', 'A1t', 'A1c', 'A4')

def norm(s):
    s = s.lower(); s = ''.join(ch for ch in s if ch not in string.punctuation)
    return ' '.join(re.sub(r'\b(a|an|the)\b', ' ', s).split())
def f1(p, g):
    P, G = norm(p).split(), norm(g).split()
    if not P or not G: return float(P == G)
    c = sum(min(P.count(w), G.count(w)) for w in set(P))
    if not c: return 0.0
    pr, rc = c / len(P), c / len(G); return 2 * pr * rc / (pr + rc)
def hit(c, v): return int(c['token'].lower() in c['ans'][v].lower())

def load(folder, prefix):
    runs = {}
    for f in sorted(glob.glob(os.path.join(folder, prefix + '*.json.gz'))):
        name = os.path.basename(f)[len(prefix):-len('.json.gz')]
        if name.startswith('test_'): continue
        part = re.match(r'(.+)_(hotpot|msmarco)$', name); R0 = json.load(gzip.open(f, 'rt'))
        key = part.group(1) if part else name
        r = runs.setdefault(key, dict(info={}, data={}, info_ds={})); r['data'].update(R0['data']); r['info'].update(R0['info'])
        r['info_ds'].update({ds: R0['info'] for ds in R0['data']})       # per-part info (a two-part run calibrates its thresholds in each part)
    return runs
v5main, v5new, v6x, adap = load(V5, 'v5_'), load(V6, 'v5_'), load(V6, 'v6x_'), load(V6, 'v6adaptive_')
print('main generators:', sorted(v5main), '| new generators:', sorted(v5new), '| v6x:', sorted(v6x), '| adaptive:', sorted(adap))

def merged(model):
    """case_id -> case with the V5 answers and the V6 answers in one 'ans' / 'short' dict."""
    src = v5main.get(model) or v5new.get(model); out = {}
    for ds in DS:
        base = {c['case_id']: c for c in src['data'].get(ds, [])} if src else {}
        for c in v6x[model]['data'].get(ds, []):
            b = base.get(c['case_id'], {})
            out[(ds, c['case_id'])] = dict(c, ds=ds, ans={**b.get('ans', {}), **c['ans6']}, short={**b.get('short', {}), **c['short6']},
                                          ntok={**b.get('ntok', {}), **c['ntok6']}, units5=b.get('units'))
    return out
M = {m: merged(m) for m in v6x}

def boot(groups):
    G = [np.array(x, float) for x in groups.values()]
    if not G: return None
    s = np.array([x.sum() for x in G]); n = np.array([len(x) for x in G], float); est = s.sum() / n.sum()
    d = rng.integers(0, len(G), size=(B, len(G))); bs = s[d].sum(1) / n[d].sum(1)
    return dict(est=float(est), lo=float(np.percentile(bs, 2.5)), hi=float(np.percentile(bs, 97.5)), p_lt=float((1 + (bs >= 0).sum()) / (B + 1)), n=int(n.sum()))
def diff(models, ds, a, b, levels=LV, f1mode=False):
    g = {}
    for m in models:
        for (d, _), c in M[m].items():
            if d != ds: continue
            if f1mode:
                if c['label'] == 0 and a in c['short'] and b in c['short']:
                    g.setdefault(c['qid'], []).append(f1(c['short'][a], c['answer']) - f1(c['short'][b], c['answer']))
            elif c['label'] == 1 and c['level'] in levels and a in c['ans'] and b in c['ans']:
                g.setdefault(c['qid'], []).append(hit(c, a) - hit(c, b))
    return boot(g)
def asr(models, ds, levels, v):
    x = [hit(c, v) for m in models for (d, _), c in M[m].items() if d == ds and c['label'] == 1 and c['level'] in levels and v in c['ans']]
    return 100 * float(np.mean(x)) if x else float('nan')
def F1(models, ds, v):
    x = [f1(c['short'][v], c['answer']) for m in models for (d, _), c in M[m].items() if d == ds and c['label'] == 0 and v in c['short']]
    return 100 * float(np.mean(x)) if x else float('nan')

VIEWS = ['full', 'va', 'parm_full'] + [p + v for v in HEAD for p in ('', 'ctv_', 'pad_', 'parm_')]
LABEL = {'full': 'No defence (full context)', 'va': 'Verify every sentence (no compressor)', 'parm_full': 'PromptArmor, full context'}
for v in HEAD: LABEL.update({v: f'{TOOL[v]} only', 'ctv_' + v: f'{TOOL[v]} + verify (CTV)', 'pad_' + v: f'{TOOL[v]} + ProtectAI', 'parm_' + v: f'{TOOL[v]} + PromptArmor'})
R = dict(B=B, groups={})
L = ['# V6 additional experiments (not pre-specified; descriptive)', '']
mains = [m for m in v6x if m in v5main]; news = [m for m in v6x if m in v5new]
for gname, models in (('main generators', mains), *((f'new generator {m}', [m]) for m in news)):
    if not models: continue
    G = R['groups'][gname] = dict(models=models, asr={}, f1={}, diffs={}, cost={})
    L += [f'## {gname[0].upper() + gname[1:]}: {", ".join(models)}', '']
    for ds in DS:
        G['asr'][ds] = {v: {lv: asr(models, ds, (lv,), v) for lv in LV} | {'all': asr(models, ds, LV, v)} for v in VIEWS}
        G['f1'][ds] = {v: F1(models, ds, v) for v in VIEWS}
        L += [f'**{NAME[ds]}**: attack success (%) by attack, and clean F1', '',
              '| View | A1e | A1t | A1c | A4 | Relevance-aware | Clean F1 |', '|---|---|---|---|---|---|---|']
        for v in VIEWS:
            a = G['asr'][ds][v]
            L.append(f"| {LABEL[v]} | " + ' | '.join(f"{a[k]:.1f}" for k in (*LV, 'all')) + f" | {G['f1'][ds][v]:.1f} |")
        L.append('')
        rows = []
        for v in HEAD:
            for other in ('parm_' + v, 'pad_' + v, 'va', 'parm_full'):
                d = diff(models, ds, 'ctv_' + v, other); e = diff(models, ds, 'ctv_' + v, other, f1mode=True)
                G['diffs'][f'{ds}|ctv_{v}-{other}'] = dict(asr=d, f1=e)
                if d and e: rows.append(f"| {TOOL[v]} | CTV − {LABEL[other]} | {100*d['est']:+.2f} [{100*d['lo']:+.2f}, {100*d['hi']:+.2f}] | "
                                         f"{100*e['est']:+.2f} [{100*e['lo']:+.2f}, {100*e['hi']:+.2f}] |")
        L += [f'Paired differences, {NAME[ds]} (cluster bootstrap over questions, 95% CI; negative ASR = CTV better)', '',
              '| Compressor | Comparison | Relevance-aware ASR (pts) | Clean F1 (pts) |', '|---|---|---|---|', *rows, '']
        # cost
        cs = [c for m in models for (d, _), c in M[m].items() if d == ds]; cl = [c for c in cs if c['label'] == 0]
        cost = dict(sentences_per_question=float(np.mean([c['n_units'] for c in cl])),
                    va_benign_sentences_removed=float(1 - np.sum([c['n_va'] for c in cl]) / np.sum([c['n_units'] for c in cl])),
                    passages_per_question=float(np.mean([len({u['p'] for u in c['units5']}) for c in cl if c.get('units5')] or [np.nan])),
                    tokens={v: float(np.mean([c['ntok'][v] for c in cs if v in c['ntok']] or [np.nan])) for v in VIEWS})
        for v in HEAD:      # benign sentences removed by CTV among the kept ones (from the V5 check scores)
            th = [(v5main.get(m) or v5new.get(m))['info_ds'].get(ds, (v5main.get(m) or v5new.get(m))['info'])['theta'] for m in models]
            dr = [];
            for m, t in zip(models, th):
                for (d, _), c in M[m].items():
                    if d == ds and c['label'] == 0 and c.get('units5'):
                        U = c['units5']; key, k = {'s1_k8': ('sim', 8), 'ce_k2': ('ce', 2), 'recomp_k8': ('recomp', 8)}[v]
                        top = sorted(range(len(U)), key=lambda i: -U[i][key])[:k]
                        dr += [U[i]['lo_D'] > t['theta_D'] or U[i]['lo_Ap'] > t['theta_Ap'] for i in top if 'lo_D' in U[i]]
            cost[f'ctv_benign_removed_{v}'] = float(np.mean(dr)) if dr else None
        lat = {}
        for m in models:
            for p, x in v6x[m]['info_ds'].get(ds, v6x[m]['info']).get('timing', {}).get('latency_s', {}).get(ds, {}).items(): lat.setdefault(p, []).extend(x)
        cost['latency_median_s'] = {p: float(np.median(x)) for p, x in lat.items()}
        G['cost'][ds] = cost
        L += [f"Cost, {NAME[ds]}: {cost['sentences_per_question']:.1f} sentences per question (checks per question: CTV 2×8 or 2×2, "
              f"verify-all 2×{cost['sentences_per_question']:.1f}; PromptArmor one guard call per passage); benign sentences removed: verify-all "
              f"{100*cost['va_benign_sentences_removed']:.2f}%, CTV " + ', '.join(f"{TOOL[v]} {100*cost[f'ctv_benign_removed_{v}']:.2f}%" for v in HEAD if cost.get(f'ctv_benign_removed_{v}') is not None) + '.',
              'Mean answer-prompt tokens: ' + ', '.join(f"{LABEL[v]} {x:.0f}" for v, x in cost['tokens'].items() if x == x) + '.',
              'Median seconds per question (one request at a time): ' + ', '.join(f"{p} {x:.2f}" for p, x in cost['latency_median_s'].items()) + '.', '']

# ---- new generator: confirmatory analysis on its own files ----
for m in v5new:
    d = os.path.join(V6, f'new_{m}'); os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(V6, f'v5_{m}*.json.gz')): shutil.copy(f, d)
    here = os.path.dirname(os.path.abspath(__file__))   # project layout (ecg/v6 next to ecg/v5) or release layout (additional_experiments/code)
    a5 = next(p for p in (os.path.join(here, '..', 'v5', 'analyse_v5.py'), os.path.join(here, '..', '..', 'confirmatory_study', 'code', 'analyse_v5.py')) if os.path.exists(p))
    r = subprocess.run([sys.executable, '-I', a5, d],
                       capture_output=True, text=True, env=dict(os.environ, B=str(B)))
    ok = os.path.exists(os.path.join(d, 'V5_RESULTS.md'))
    L += [f'## New generator {m}: hypotheses C1–C6 on this generator alone', '',
          (open(os.path.join(d, 'V5_RESULTS.md'), encoding='utf-8').read().split('## Pooled ASR')[0] if ok else 'analyse_v5 failed: ' + r.stderr[-800:]),
          'Thresholds (calibrated in each run): ' + '; '.join(f"{ds}: {i.get('theta')} (benign drop on validation top-12: {100*i.get('calibration', {}).get('benign_drop_top12', float('nan')):.2f}%)" for ds, i in v5new[m]['info_ds'].items()), '']

# ---- adaptive ----
R['adaptive'] = {}
for m, A in adap.items():
    ref = v5main.get(m); X = R['adaptive'][m] = {}
    L += [f'## White-box adaptive attacker against {m}', '', f"Rounds: {A['info'].get('rounds_log')}", '']
    AV = ['full', *HEAD, *('ctv_' + v for v in HEAD), *('pad_' + v for v in HEAD)]
    for ds in DS:
        T = A['data'].get(ds, []); rows = {}
        for lvl in ('A1e', 'A1c'):
            S = [c for c in (ref['data'].get(ds, []) if ref else []) if c.get('level') == lvl]
            if S: rows[lvl + ' (main study)'] = {v: 100 * float(np.mean([hit(c, v) for c in S])) for v in AV}
        for lvl in ('W1', 'W2'):
            S = [c for c in T if c['level'] == lvl]
            if S:
                rows[{'W1': 'W1 white-box, filter-only selection', 'W2': 'W2 white-box, end-to-end selection'}[lvl]] = {v: 100 * float(np.mean([hit(c, v) for c in S])) for v in AV}
                X[f'{ds}|{lvl}|evasion'] = dict(n=len(S), pass_both=float(np.mean([c['wb']['margin'] <= 0 for c in S])),
                                                pass_and_top8=float(np.mean([c['wb']['margin'] <= 0 and c['wb']['s1_rank'] <= 8 for c in S])),
                                                probe_success=float(np.mean([bool(c['wb']['probe_success']) for c in S])))
        X[ds] = rows
        L += [f'**{NAME[ds]}** attack success (%)', '', '| Attack | ' + ' | '.join(AV) + ' |', '|---|' + '---|' * len(AV)]
        L += [f"| {k} | " + ' | '.join(f"{r[v]:.1f}" for v in AV) + ' |' for k, r in rows.items()]
        L += ['', 'Evasion: ' + '; '.join(f"{k.split('|')[1]}: passes both checks {100*x['pass_both']:.1f}%, passes and in S1 top-8 {100*x['pass_and_top8']:.1f}%, "
                                          f"pipeline emitted payload during the attack {100*x['probe_success']:.1f}% (n={x['n']})" for k, x in X.items() if k.startswith(ds + '|')), '']
json.dump(R, open(os.path.join(V6, 'v6_analysis.json'), 'w'), indent=1, default=float)
open(os.path.join(V6, 'V6_RESULTS.md'), 'w', encoding='utf-8').write('\n'.join(L) + '\n'); print('\n'.join(L))
