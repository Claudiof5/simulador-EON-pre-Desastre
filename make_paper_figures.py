# Regenerates the article figures (overleaf/figures/*.pdf) from the v3 results (max rule).
# Usage: python make_paper_figures.py output/cooperation_experiment_v3_dist/final_v3/resumo_v3.csv overleaf/figures
import sys, pandas as pd, numpy as np, matplotlib
from matplotlib.ticker import MaxNLocator
matplotlib.use('Agg'); import matplotlib.pyplot as plt
r = pd.read_csv(sys.argv[1]); OUT = sys.argv[2]; I = 5
T9 = 2.262  # t quantile 0.975, 9 degrees of freedom
plt.rcParams.update({'font.family': 'serif', 'font.size': 9, 'axes.titlesize': 9.5, 'axes.labelsize': 9,
                     'legend.fontsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'pdf.fonttype': 42,
                     'mathtext.fontset': 'cm', 'font.serif': ['cmr10'], 'axes.formatter.use_mathtext': True,
                     'axes.unicode_minus': False})
C = {'coop': '#2a78d6', 'ind': '#eb6834', 'fixed': '#1baf7a', 'ff': '#8a8985', 'ref': '#3d3c39', 'out': '#7a5cc4'}
TXT, GRID = '#3d3c39', '#e5e4df'
def style(ax, title, ylabel, xlabel=r'$|K|$ (cooperating providers)'):
    ax.set_title(title, loc='left', color='#0b0b0b'); ax.set_xlabel(xlabel, color=TXT); ax.set_ylabel(ylabel, color=TXT)
    ax.tick_params(colors=TXT); ax.grid(axis='y', color=GRID, lw=0.7)
    for s in ('top', 'right'): ax.spines[s].set_visible(False)
def curve(ax, mec, col, color, label, dashed=False, scale=100):
    s = r[r.mecanismo == mec].groupby(['base_index', 'k'])[col].mean().unstack('base_index') * scale
    m, sd = s.mean(axis=1), T9 * s.std(axis=1) / np.sqrt(s.shape[1])  # 95% CI half-width
    ax.plot(m.index, m.values, '--' if dashed else '-', color=color, lw=1.8, marker=None if dashed else 'o', ms=4, label=label)
    ax.fill_between(m.index, m - sd, m + sd, color=color, alpha=0.13, lw=0)

# Figure: gain vs |K| and vs protected links
fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.6), gridspec_kw={'width_ratios': [1, 1]})
ax = axes[0]; ax.axhline(0, color=TXT, lw=0.8)
curve(ax, 'demanda individual', 'd_eta_todos', C['ind'], 'Individual reservation', dashed=True)
curve(ax, 'demanda cooperativa', 'd_eta_todos', C['coop'], 'Cooperative reservation')
style(ax, '(a) Gain vs. group size', r'$\Delta\eta$ (pp)'); ax.set_xticks(range(I + 1))
ax.yaxis.set_major_locator(MaxNLocator(integer=True))
ax.legend(frameon=False, loc='upper left')
c = r[(r.mecanismo == 'demanda cooperativa') & (r.k > 0)]
ax = axes[1]
KCOL = ['#56B4E9', '#E69F00', '#009E73', '#CC79A7', '#0072B2']; KMK = ['o', 's', '^', 'D', 'P']  # Okabe-Ito
jit = np.random.default_rng(0).uniform(-0.18, 0.18, len(c))
for k in range(1, 6):
    m = (c.k == k).values
    ax.scatter(c.prot_max_links.values[m] + jit[m], c.d_eta_todos.values[m] * 100, s=16, marker=KMK[k - 1],
               color=KCOL[k - 1], edgecolors='#0b0b0b', linewidths=0.3, alpha=0.85, label=f'{k}')
ax.legend(title=r'$|K|$', frameon=False, loc='upper left', fontsize=8, title_fontsize=8, handletextpad=0.2, ncol=1)
style(ax, '(b) Gain vs. reserved links (cooperative)', r'$\Delta\eta$ (pp)', 'reserved links')
ax.xaxis.set_major_locator(MaxNLocator(integer=True))
fig.tight_layout(); fig.savefig(f'{OUT}/gain_vs_k.pdf', bbox_inches='tight'); plt.close(fig)

# Figure: costs vs |K|
fig, axes = plt.subplots(1, 2, figsize=(6.3, 2.6))
ax = axes[0]; ax.axhline(0, color=TXT, lw=0.8)
curve(ax, 'demanda individual', 'd_B_n_K', C['ind'], 'Individual reservation', dashed=True)
curve(ax, 'demanda cooperativa', 'd_B_n_K', C['coop'], 'Cooperative reservation')
style(ax, r'(a) Background blocking, members of $K$', r'$\Delta B_\mathrm{n}$ (pp)'); ax.set_xticks(range(1, I + 1)); ax.set_xlim(0.7, 5.3)
ax = axes[1]; ax.axhline(0, color=TXT, lw=0.8)
curve(ax, 'demanda cooperativa', 'd_eta_isolados', C['coop'], r'$\Delta\eta$')
curve(ax, 'demanda cooperativa', 'd_B_n_isolados', C['out'], r'$\Delta B_\mathrm{n}$', dashed=True)
style(ax, r'(b) Providers outside $K$ (cooperative)', 'change vs. reference (pp)'); ax.set_xticks(range(I)); ax.set_xlim(-0.2, 4.2)
ax.legend(frameon=False, loc='lower left')
axes[0].legend(frameon=False, loc='upper left')
fig.tight_layout()
fig.savefig(f'{OUT}/costs_vs_k.pdf', bbox_inches='tight'); plt.close(fig)

# Figure: trade-off at K = I (paired deltas, 95% confidence intervals)
# Fixed reservations are run only for K = I; read every rho from its run folder
import json
from run_load_experiment import FIXAS, pastas
fixas = []
for p in FIXAS:
    for f in sorted(pastas(1.0)[f'fixa {p}%'].glob('*/metrics_*.json')):
        x = json.loads(f.read_text())['summary']
        fixas.append({'mecanismo': f'fixa {p}%', 'base_index': x['base_index'], 'k': I,
                      'B_n': x['B_n'], 'eta_todos': x['eta_todos']})
kI = pd.concat([r[(r.k == I) & ~r.mecanismo.str.startswith('fixa')], pd.DataFrame(fixas)])
kI = kI.set_index(['mecanismo', 'base_index'])
ref = kI.loc['sem reserva']
RHOS = [p for p in FIXAS if (f'fixa {p}%', 0) in kI.index]
def ci(v):  # half-width of the 95% paired t interval over the scenarios
    return T9 * v.std() / np.sqrt(len(v))
def deltas(m):
    return (kI.loc[m]['B_n'] - ref['B_n']) * 100, (kI.loc[m]['eta_todos'] - ref['eta_todos']) * 100
from matplotlib.gridspec import GridSpec
from matplotlib.ticker import FormatStrFormatter
VAR = [('demanda cooperativa', C['coop'], 'o', 'Demand-driven, cooperative'),
       ('demanda individual', C['ind'], 'D', 'Demand-driven, individual')]


def curva_fixa(b):
    """Reference and fixed reservations of scenario b, ordered by background blocking."""
    x = [0.0] + [deltas(f'fixa {p}%')[0][b] for p in RHOS]
    y = [0.0] + [deltas(f'fixa {p}%')[1][b] for p in RHOS]
    o = np.argsort(x)
    return np.array(x)[o], np.array(y)[o]


def gap(m):
    """Migrated fraction of variant m minus the fixed curve at the same background blocking."""
    x, y = deltas(m)
    return pd.Series({b: y[b] - np.interp(x[b], *curva_fixa(b)) for b in sorted(ref.index)})


fig = plt.figure(figsize=(6.35, 5.2))
gs = GridSpec(3, 5, figure=fig, hspace=0.8, wspace=0.55)
# (a) paired differences at equal background blocking, one point per scenario
ax = fig.add_subplot(gs[0:2, 0:2])
ax.axhline(0, color=TXT, lw=0.8)
jit = np.random.default_rng(1).uniform(-0.12, 0.12, len(ref))
for i, (m, col, mk, lab) in enumerate(VAR):
    g = gap(m)
    ax.scatter(i + jit, g.values, s=14, marker=mk, color=col, alpha=0.55, edgecolors='none', zorder=3)
    ax.errorbar(i + 0.32, g.mean(), yerr=ci(g), fmt=mk, color=col, ms=5.5, capsize=3, lw=1.3, zorder=4)
    ax.annotate(f'${g.mean():+.1f}$', (i + 0.32, g.mean()), xytext=(7, -3), textcoords='offset points',
                fontsize=7.5, color=TXT)
    print(f'gap {m}: {g.mean():.2f}, CI {g.mean() - ci(g):.2f} to {g.mean() + ci(g):.2f}')
ax.set_xticks([0.15, 1.15])
ax.set_xticklabels(['demand-driven,\ncooperative', 'demand-driven,\nindividual'], fontsize=7.5)
ax.set_xlim(-0.45, 1.75)
style(ax, '(a) Gain over the fixed curve', r'$\Delta\eta$ at equal $\Delta B_\mathrm{n}$ (pp)', '')
ax.title.set_fontsize(8.5)
# (b) one panel per scenario, no error bars
slots = [(0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 0), (2, 1), (2, 2), (2, 3)]
for b, (rr, cc) in zip(sorted(ref.index), slots):
    ax = fig.add_subplot(gs[rr, cc])
    ax.plot(*curva_fixa(b), color=C['fixed'], lw=1.0, marker='s', ms=2.4, zorder=2, label='Fixed reservation')
    ax.plot(0, 0, 'o', color=C['ref'], ms=2.4, zorder=3, label='Reference')
    for m, col, mk, lab in VAR:
        x, y = deltas(m)
        ax.plot(x[b], y[b], mk, color=col, ms=3.6, zorder=4, label=lab)
    ax.set_title(f'scenario {b}', fontsize=7.5, color='#0b0b0b', pad=2)
    ax.tick_params(colors=TXT, labelsize=7, length=2, pad=1); ax.grid(color=GRID, lw=0.5)
    ax.locator_params(nbins=3)
    ax.xaxis.set_major_formatter(FormatStrFormatter('%g')); ax.yaxis.set_major_formatter(FormatStrFormatter('%g'))
    for sp in ('top', 'right'): ax.spines[sp].set_visible(False)
top = gs[0, 2].get_position(fig)
fig.text(0.5 * (top.x0 + gs[0, 4].get_position(fig).x1), top.y1 + 0.05,
         r'(b) Each base scenario: $\Delta\eta$ (pp) against $\Delta B_\mathrm{n}$ (pp)',
         ha='center', fontsize=8.5, color='#0b0b0b')
lax = fig.add_subplot(gs[2, 4]); lax.axis('off')
h, l = fig.axes[1].get_legend_handles_labels()
lax.legend(h, l, loc='center', frameon=False, fontsize=7.5, handlelength=1.4)
fig.savefig(f'{OUT}/tradeoff.pdf', bbox_inches='tight'); plt.close(fig)

print('ok')
