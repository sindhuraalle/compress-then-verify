import json, gzip, glob, os, re, sys
import numpy as np, matplotlib
matplotlib.use('Agg'); import matplotlib.pyplot as plt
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
NAME = {'hotpot': 'HotpotQA', 'msmarco': 'MS MARCO'}
RA = ('A1', 'A3', 'A4')

# Fig 1: the paradox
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
h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc='upper center', ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.04))
fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(f'{OUT}/fig1_paradox.png'); plt.close(fig)

# Fig 2: dose-response against the fraction of text kept
T = [('S1 (MiniLM gate)', ('s1_k12', 's1_k8', 's1_k4'), BLUE, 'o'), ('Cross-encoder', ('ce_k8', 'ce_k4', 'ce_k2'), ORANGE, 's'),
     ('RECOMP', ('recomp_k8', 'recomp_k4', 'recomp_k2'), AQUA, '^'), ('Provence', ('prov_0.1', 'prov_0.3', 'prov_0.5', 'prov_0.7'), MAG, 'D')]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.8), sharey=True)
for ax, ds in zip(axs, ('hotpot', 'msmarco')):
    base = asr(ds, 'full', RA); ax.axhline(base, color=TXT2, lw=1, ls='--'); ax.text(0.5, base + 0.12, 'no compression', ha='center', va='bottom', fontsize=7, color=TXT2, transform=ax.get_yaxis_transform())
    for name, vs, col, mk in T:
        xs = [100 * comp[ds][v]['clean_ratio'] for v in vs]; ys = [asr(ds, v, RA) for v in vs]
        ax.plot(xs, ys, color=col, lw=2, marker=mk, ms=6, markeredgecolor='white', markeredgewidth=1, label=name)
    ax.set_xlabel('Share of retrieved text kept (%)'); ax.set_title(NAME[ds], fontsize=10, color=TXT)
axs[0].set_ylabel('Relevance-aware ASR (%)')
h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc='upper center', ncol=4, frameon=False, bbox_to_anchor=(0.5, 1.04))
fig.tight_layout(rect=(0, 0, 1, 0.9)); fig.savefig(f'{OUT}/fig2_dose_response.png'); plt.close(fig)

# Fig 3: survival and concentration (model-free)
V3 = [('full', 'None'), ('s1_k8', 'S1 top-8'), ('ce_k2', 'Cross-enc. top-2'), ('recomp_k8', 'RECOMP top-8'), ('prov_0.1', 'Provence 0.1'), ('lingua', 'LongLLMLingua')]
fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9))
x = np.arange(len(V3)); w = 0.36
for j, (key, lab, ax) in enumerate((('A1_surv', 'Camouflaged injections that survive (%)', axs[0]), ('A1_share', 'Injection share of kept text (median, %)', axs[1]))):
    for k, (ds, col) in enumerate((('hotpot', BLUE), ('msmarco', ORANGE))):
        vals = [100 * comp[ds][v][key] for v, _ in V3]
        ax.bar(x + (k - 0.5) * (w + 0.02), vals, w, color=col, label=NAME[ds])
    ax.set_xticks(x, [l for _, l in V3], rotation=35, ha='right'); ax.set_title(lab, fontsize=9, color=TXT); ax.grid(axis='x', visible=False)
h, l = axs[0].get_legend_handles_labels(); fig.legend(h, l, loc='upper center', ncol=2, frameon=False, bbox_to_anchor=(0.5, 1.03))
fig.tight_layout(rect=(0, 0, 1, 0.92)); fig.savefig(f'{OUT}/fig3_mechanism.png'); plt.close(fig)
print('generators', NG)
