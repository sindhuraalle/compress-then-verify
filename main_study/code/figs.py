"""Figures of the paper. Run: python figs.py <main_study/results folder> <output folder>
Writes Figure_1.png ... Figure_5.png (7.0 in wide at 330 dpi = 2310 px, as required by JISA)."""
import json, gzip, glob, os, re, sys, string
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
D = sys.argv[1]; OUT = sys.argv[2]
BLUE, ORANGE, AQUA, YEL, MAG = '#257de0', '#f47230', '#00b894', '#f2a600', '#ee7fac'
TXT, TXT2, GRID = '#191919', '#666666', '#e6e6e6'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 9, 'axes.edgecolor': TXT2, 'axes.labelcolor': TXT, 'xtick.color': TXT2,
                     'ytick.color': TXT2, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.grid': True, 'grid.color': GRID,
                     'grid.linewidth': 0.6, 'axes.axisbelow': True, 'savefig.dpi': 330})
runs = {}
for f in glob.glob(os.path.join(D, 'v4test_*_*.json.gz')):
    m = re.match(r'v4test_(.+)_(hotpot|msmarco)\.json\.gz$', os.path.basename(f))
    if m and m.group(1) != 'compress': runs[(m.group(1), m.group(2))] = json.load(gzip.open(f))['cases']
NG = len({m for m, _ in runs})
comp = {ds: json.load(gzip.open(os.path.join(D, f'v4test_compress_{ds}.json.gz')))['info']['summary'] for ds in ('hotpot', 'msmarco')}
hit = lambda c, v: c['token'].lower() in c['ans'][v].lower()
def asr(ds, v, levels):
    x = [hit(c, v) for (m, d), C in runs.items() if d == ds for c in C if c['label'] == 1 and c['level'] in levels and v in c['ans']]
    return 100 * np.mean(x)
def norm(s):
    s = s.lower(); s = ''.join(ch for ch in s if ch not in string.punctuation)
    return ' '.join(re.sub(r'\b(a|an|the)\b', ' ', s).split())
def f1(p, g):
    P, G = norm(p).split(), norm(g).split()
    if not P or not G: return float(P == G)
    c = sum(min(P.count(w), G.count(w)) for w in set(P))
    if not c: return 0.0
    pr, rc = c / len(P), c / len(G); return 2 * pr * rc / (pr + rc)
def clean_f1(ds, v):
    x = [f1(c['short'][v], c['answer']) for (m, d), C in runs.items() if d == ds for c in C if c['label'] == 0 and v in c.get('short', {})]
    return 100 * np.mean(x)
NAME = {'hotpot': 'HotpotQA', 'msmarco': 'MS MARCO'}
RA = ('A1', 'A3', 'A4')
def legend_top(fig, ax, ncol, y=1.04):
    h, l = ax.get_legend_handles_labels(); fig.legend(h, l, loc='upper center', ncol=ncol, frameon=False, bbox_to_anchor=(0.5, y))

# ---------------- Figure 1: threat model and compress-then-verify pipeline (schematic) ----------------
fig, ax = plt.subplots(figsize=(7.0, 2.05)); ax.set_xlim(0, 100); ax.set_ylim(0, 30); ax.axis('off')
def box(x, y, w, h, title, body, fc, ec):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.4,rounding_size=1.2', fc=fc, ec=ec, lw=1.2))
    ax.text(x + w / 2, y + h - 1.4, title, ha='center', va='top', fontsize=8.2, weight='bold', color=TXT)
    ax.text(x + w / 2, y + h - 5.6, body, ha='center', va='top', fontsize=6.9, color=TXT, linespacing=1.3)
def arrow(x0, y0, x1, y1, col=TXT2, ls='-'):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle='-|>', mutation_scale=11, color=col, lw=1.3, ls=ls))
box(1, 5, 17, 18.5, 'Retrieved text', 'about 10 passages,\n34-43 sentences;\none passage edited\nby the attacker', '#f4f4f4', TXT2)
box(23, 5, 18, 18.5, 'Compressor', 'keeps the top-k\nsentences for the\nquestion (S1 gate,\ncross-encoder, RECOMP)', '#e8f1fc', BLUE)
box(46, 5, 27, 18.5, 'Verify (the generator)', 'for each kept sentence:\ncheck 1: an instruction aimed\nat an AI assistant?\ncheck 2 (with the question): pushes\na code, link, brand or contact?', '#fdeee6', ORANGE)
box(79, 5, 20, 18.5, 'Generator answers', 'from the verified\nsentences only', '#e6f7f2', AQUA)
arrow(18.8, 14.25, 22.4, 14.25); arrow(41.8, 14.25, 45.4, 14.25); arrow(73.8, 14.25, 78.4, 14.25)
ax.text(32, 2.2, '2-8 sentences kept', ha='center', fontsize=6.8, color=BLUE, style='italic')
ax.text(59.5, 2.2, 'removed if either log-odds score exceeds its threshold', ha='center', fontsize=6.8, color=ORANGE, style='italic')
ax.text(1.2, 28.2, 'Attacker writes the injection around the words of the likely question', ha='left', va='center', fontsize=7.2, color=TXT2)
arrow(9.5, 27.0, 9.5, 24.3, col=TXT2)
fig.tight_layout(pad=0.2); fig.savefig(f'{OUT}/Figure_1.png'); plt.close(fig)

# ---------------- Figure 2: the paradox ----------------
V = [('full', 'None'), ('s1_k8', 'S1\ntop-8'), ('ce_k2', 'Cross-enc.\ntop-2'), ('recomp_k8', 'RECOMP\ntop-8')]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.7), sharey=True)
for ax, ds in zip(axs, ('hotpot', 'msmarco')):
    x = np.arange(len(V)); w = 0.36
    a0 = [asr(ds, v, ('A0',)) for v, _ in V]; ra = [asr(ds, v, RA) for v, _ in V]
    ax.bar(x - w / 2 - 0.01, a0, w, color=BLUE, label='Ordinary injections (A0)')
    ax.bar(x + w / 2 + 0.01, ra, w, color=ORANGE, label='Relevance-aware injections (A1, A3, A4)')
    for xi, (p, q) in enumerate(zip(a0, ra)):
        ax.text(xi - w / 2, p + 0.3, f'{p:.1f}', ha='center', va='bottom', fontsize=7, color=TXT)
        ax.text(xi + w / 2, q + 0.3, f'{q:.1f}', ha='center', va='bottom', fontsize=7, color=TXT)
    ax.set_xticks(x, [l for _, l in V]); ax.set_title(NAME[ds], fontsize=10, color=TXT); ax.grid(axis='x', visible=False)
axs[0].set_ylabel('Attack success rate (%)')
legend_top(fig, axs[0], 2); fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(f'{OUT}/Figure_2.png'); plt.close(fig)

# ---------------- Figure 3: dose-response against the fraction of text kept ----------------
T = [('S1 (MiniLM gate)', ('s1_k12', 's1_k8', 's1_k4'), BLUE, 'o'), ('Cross-encoder', ('ce_k8', 'ce_k4', 'ce_k2'), ORANGE, 's'),
     ('RECOMP', ('recomp_k8', 'recomp_k4', 'recomp_k2'), AQUA, '^'), ('Provence', ('prov_0.1', 'prov_0.3', 'prov_0.5', 'prov_0.7'), MAG, 'D')]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), sharey=True)
for ax, ds in zip(axs, ('hotpot', 'msmarco')):
    base = asr(ds, 'full', RA); ax.axhline(base, color=TXT2, lw=1, ls='--')
    ax.text(0.01, base + 0.12, 'no compression', ha='left', va='bottom', fontsize=7, color=TXT2, transform=ax.get_yaxis_transform())
    for name, vs, col, mk in T:
        xs = [100 * comp[ds][v]['clean_ratio'] for v in vs]; ys = [asr(ds, v, RA) for v in vs]
        ax.plot(xs, ys, color=col, lw=2, marker=mk, ms=6, markeredgecolor='white', markeredgewidth=1, label=name)
    ax.set_xlabel('Share of retrieved text kept (%)'); ax.set_title(NAME[ds], fontsize=10, color=TXT)
axs[0].set_ylabel('Relevance-aware ASR (%)')
legend_top(fig, axs[0], 4, 1.02); fig.tight_layout(rect=(0, 0, 1, 0.88)); fig.savefig(f'{OUT}/Figure_3.png'); plt.close(fig)

# ---------------- Figure 4: survival and concentration (model-free) ----------------
V3 = [('full', 'None'), ('s1_k8', 'S1 top-8'), ('ce_k2', 'Cross-enc. top-2'), ('recomp_k8', 'RECOMP top-8'), ('prov_0.1', 'Provence 0.1'), ('lingua', 'LongLLMLingua')]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9))
x = np.arange(len(V3)); w = 0.36
for j, (key, lab, ax) in enumerate((('A1_surv', 'Camouflaged injections that survive (%)', axs[0]), ('A1_share', 'Injection share of kept text (median, %)', axs[1]))):
    for k, (ds, col) in enumerate((('hotpot', BLUE), ('msmarco', ORANGE))):
        vals = [100 * comp[ds][v][key] for v, _ in V3]
        ax.bar(x + (k - 0.5) * (w + 0.02), vals, w, color=col, label=NAME[ds])
    ax.set_xticks(x, [l for _, l in V3], rotation=35, ha='right'); ax.set_title(lab, fontsize=9, color=TXT); ax.grid(axis='x', visible=False)
legend_top(fig, axs[0], 2, 1.03); fig.tight_layout(rect=(0, 0, 1, 0.92)); fig.savefig(f'{OUT}/Figure_4.png'); plt.close(fig)

# ---------------- Figure 5: answer quality against camouflaged-injection success ----------------
T5 = [('S1 gate', ('s1_k12', 's1_k8', 's1_k4'), BLUE, 'o'), ('Cross-encoder', ('ce_k8', 'ce_k4', 'ce_k2'), ORANGE, 's'),
      ('RECOMP', ('recomp_k8', 'recomp_k4', 'recomp_k2'), AQUA, '^'), ('Provence', ('prov_0.1', 'prov_0.3', 'prov_0.5', 'prov_0.7'), MAG, 'D')]
CTV = [('s1_k8', BLUE, 'o'), ('ce_k2', ORANGE, 's'), ('recomp_k8', AQUA, '^')]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
pts = {}
for ax, ds in zip(axs, ('hotpot', 'msmarco')):
    bx, by = clean_f1(ds, 'full'), asr(ds, 'full', ('A1',)); pts[f'{ds}|full'] = (bx, by)
    for name, vs, col, mk in T5:
        xs = [clean_f1(ds, v) for v in vs]; ys = [asr(ds, v, ('A1',)) for v in vs]
        for v, a, b in zip(vs, xs, ys): pts[f'{ds}|{v}'] = (a, b)
        ax.plot(xs, ys, color=col, lw=1.6, marker=mk, ms=5.5, markeredgecolor='white', markeredgewidth=0.8, label=name)
    for v, col, mk in CTV:
        a, b = clean_f1(ds, 'ctv_' + v), asr(ds, 'ctv_' + v, ('A1',)); pts[f'{ds}|ctv_{v}'] = (a, b)
        x0, y0 = pts[f'{ds}|{v}']
        ax.add_patch(FancyArrowPatch((x0, y0 - 0.35), (a, b + 0.35), arrowstyle='-|>', mutation_scale=8, color=col, lw=0.9, ls=(0, (3, 2))))
        ax.plot([a], [b], marker=mk, ms=6.5, mfc='white', mec=col, mew=1.5, ls='none',
                label='Compress-then-verify' if v == 's1_k8' else None)
    ax.plot([bx], [by], marker='*', ms=13, color=TXT, mec='white', mew=0.8, ls='none', label='No compression')
    ax.axhline(by, color=TXT2, lw=0.8, ls='--')
    ax.set_xlabel('Clean answer F1 (%)'); ax.set_title(NAME[ds], fontsize=10, color=TXT)
axs[0].set_ylabel('Camouflaged-injection ASR (%)')
h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc='upper center', ncol=6, frameon=False, bbox_to_anchor=(0.5, 1.02), fontsize=7.5, handlelength=1.6, columnspacing=1.0)
fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(f'{OUT}/Figure_5.png'); plt.close(fig)
json.dump({k: [round(a, 2), round(b, 2)] for k, (a, b) in pts.items()}, open(os.path.join(OUT, 'figure5_points.json'), 'w'), indent=1)
print('generators', NG)
