"""Gráficos dos slides como PNG (pt-BR), com intervalos de confiança de 95% (t sobre os 10 cenários).

Rodar da raiz do repositório: .venv/bin/python apresentacao/charts.py
"""
import json
import sys
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import matplotlib.ticker as mticker  # noqa: E402

sys.path.insert(0, ".")
from run_first_fit_window import pasta as ff_pasta  # noqa: E402
from run_load_experiment import FIXAS, pastas  # noqa: E402

OUT = Path(__file__).parent / "img"
NAVY, TXT, GRID = "#1B2235", "#2E3A59", "#DDE2EA"
AMBAR, TEAL, CINZA, AZUL, VERMELHO = "#E09F3E", "#2A9D8F", "#8D99AE", "#3D5A80", "#C0392B"
T9 = 2.262  # quantil 0,975 da t com 9 graus de liberdade
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans"], "font.size": 13,
                     "axes.labelsize": 13, "xtick.labelsize": 12, "ytick.labelsize": 12, "legend.fontsize": 12,
                     "axes.edgecolor": TXT, "xtick.color": TXT, "ytick.color": TXT, "axes.labelcolor": TXT})
ERR = {"ecolor": NAVY, "elinewidth": 1.3, "capsize": 4, "capthick": 1.3}


def ic(v):
    """Meia-largura do IC de 95% sobre os cenários."""
    v = np.asarray(v, float)
    return T9 * v.std(ddof=1) / np.sqrt(len(v))


def virgula(v, casas=1):
    return f"{v:.{casas}f}".replace(".", ",").replace("-", "−")


def eixo(ax, ylabel=None, xlabel=None):
    ax.grid(axis="y", color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    if ylabel:
        ax.set_ylabel(ylabel)
    if xlabel:
        ax.set_xlabel(xlabel)
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: virgula(v, 0 if float(v).is_integer() else 1)))
    ax.yaxis.set_major_locator(mticker.MaxNLocator(nbins=6, steps=[1, 2, 5, 10]))


def rotular(ax, barras, valores, erros, dy):
    for b, v, e in zip(barras, valores, erros):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + e + dy, virgula(v), ha="center", va="bottom",
                color=NAVY, fontsize=12)


def nota_ic(ax, txt="barras: IC 95%"):
    ax.text(1.0, 1.02, txt, transform=ax.transAxes, ha="right", va="bottom", fontsize=10, color=CINZA)


def salvar(fig, nome):
    fig.tight_layout()
    fig.savefig(OUT / f"{nome}.png", dpi=220)
    plt.close(fig)


# ---------- dados ----------
r = pd.read_csv("output/cooperation_experiment_v3_dist/final_v3/resumo_v3.csv")
P = pastas(1.0)


def json_k5(mec):
    """summary por cenário da rodada com todos (ou K vazio, se a variante não depende de K)."""
    out = {}
    for f in P[mec].glob("*/metrics_*.json"):
        x = json.loads(f.read_text())
        if mec in ("sem reserva", "demanda individual") and x["K"] != "K_none":
            continue
        if mec == "demanda cooperativa" and len(x["cooperantes"]) != 5:
            continue
        out[x["base_index"]] = x["summary"]
    return pd.DataFrame(out).T.sort_index()


ref = json_k5("sem reserva")
ff = {}
for f in ff_pasta(1.0).glob("*/metrics_*.json"):
    x = json.loads(f.read_text())
    ff[x["base_index"]] = x["summary"]
ff = pd.DataFrame(ff).T.sort_index()

# 9: First-Fit x referência (média e IC da fração migrada)
fig, ax = plt.subplots(figsize=(5.0, 3.8))
a, bb = ff.eta_todos.astype(float) * 100, ref.eta_todos.astype(float) * 100
v, e = [a.mean(), bb.mean()], [ic(a), ic(bb)]
b = ax.bar(["First-Fit comum", "Ciente do desastre"], v, yerr=e, color=[CINZA, AZUL], width=0.55, error_kw=ERR)
rotular(ax, b, v, e, 0.8)
ax.set_ylim(0, 85)
eixo(ax, "fração migrada média (%)")
nota_ic(ax)
salvar(fig, "g_referencia")
print("referência", [round(x, 1) for x in v], [round(x, 1) for x in e], "dif pareada", round((bb - a).mean(), 1),
      round(ic(bb - a), 1))

# 10: ganho x tamanho do grupo (média sobre subconjuntos em cada cenário, IC sobre cenários)
fig, ax = plt.subplots(figsize=(5.6, 3.95))
c = r[r.mecanismo == "demanda cooperativa"].groupby(["base_index", "k"]).d_eta_todos.mean().unstack() * 100
m, h = c.mean(), c.apply(ic)
ax.fill_between(m.index, m - h, m + h, color=TEAL, alpha=0.18, lw=0)
ax.plot(m.index, m.values, "-o", color=TEAL, lw=3, ms=7, label="Cooperativa")
# A reserva individual são os 5 provedores, cada um nos enlaces que usa sozinho: um único ponto, em 5
ind = r[(r.mecanismo == "demanda individual") & (r.k == 5)].set_index("base_index").d_eta_todos * 100
ax.errorbar(5, ind.mean(), yerr=ic(ind), fmt="D", color=AMBAR, ms=9, ecolor=AMBAR, elinewidth=1.6, capsize=4,
            label="Os 5, cada um sozinho", zorder=5)
ax.set_xticks(list(m.index))
ax.set_ylim(-0.5, 13)
eixo(ax, "ganho na fração migrada (pp)", "provedores no grupo")
ax.legend(frameon=False, loc="upper left")
nota_ic(ax, "faixa e barra: IC 95%")
salvar(fig, "g_ganho_k")
print("ganho k", m.round(1).tolist(), h.round(1).tolist(), "ind", round(ind.mean(), 1), round(ic(ind), 1))

# 11: enlaces reservados
fig, ax = plt.subplots(figsize=(5.4, 3.95))
lk = r[r.mecanismo == "demanda cooperativa"].groupby(["base_index", "k"]).prot_max_links.mean().unstack()
li = r[(r.mecanismo == "demanda individual") & (r.k == 5)].set_index("base_index").prot_max_links
xs = [0, 1, 2, 3, 4, 5.4]
v = [lk[k].mean() for k in range(1, 6)] + [li.mean()]
e = [ic(lk[k]) for k in range(1, 6)] + [ic(li)]
b = ax.bar(xs, v, yerr=e, color=[TEAL] * 5 + [AMBAR], width=0.6, error_kw=ERR)
rotular(ax, b, v, e, 0.12)
ax.set_xticks(xs, ["1", "2", "3", "4", "5\ngrupo", "5\nsozinhos"])
ax.axvline(4.7, color=GRID, lw=1, ls=":")
ax.set_ylim(0, 13)
eixo(ax, "enlaces reservados (média)", "provedores reservando")
nota_ic(ax)
salvar(fig, "g_enlaces")
print("enlaces", [round(x, 1) for x in v], [round(x, 1) for x in e])

# 12: entrar no grupo (média por cenário, IC sobre cenários)
eta, bn = {}, {}
for f in P["demanda cooperativa"].glob("K_*/metrics_*.json"):
    x = json.loads(f.read_text())
    g = frozenset(x["cooperantes"])
    for p in x["per_isp"]:
        eta[(x["base_index"], g, p["isp_id"])] = p["eta_i"]
        bn[(x["base_index"], g, p["isp_id"])] = p["B_n_i"]
casos = pd.DataFrame([(b_, len(g), (e_ - eta[(b_, g - {i}, i)]) * 100, (bn[(b_, g, i)] - bn[(b_, g - {i}, i)]) * 100)
                      for (b_, g, i), e_ in eta.items() if i in g], columns=pd.Index(["b", "k", "de", "dbn"]))
pb = casos.groupby(["b", "k"])[["de", "dbn"]].mean()
fig, ax = plt.subplots(figsize=(5.9, 3.95))
ks = range(1, 6)
de = [pb.xs(k, level="k").de for k in ks]
db = [pb.xs(k, level="k").dbn for k in ks]
v1, e1 = [s.mean() for s in de], [ic(s) for s in de]
v2, e2 = [s.mean() for s in db], [ic(s) for s in db]
x = np.arange(5)
b1 = ax.bar(x - 0.19, v1, 0.36, yerr=e1, color=TEAL, label="ganho na própria migração", error_kw=ERR)
b2 = ax.bar(x + 0.19, v2, 0.36, yerr=e2, color=CINZA, label="aumento do bloqueio do próprio fundo", error_kw=ERR)
rotular(ax, b1, v1, e1, 0.12)
rotular(ax, b2, v2, e2, 0.12)
ax.set_xticks(x, [str(k) for k in ks])
ax.set_ylim(0, 16)
eixo(ax, "pp", "tamanho do grupo depois de entrar")
ax.legend(frameon=False, loc="upper left")
nota_ic(ax)
salvar(fig, "g_adesao")
print("adesao", [round(a_, 1) for a_ in v1], [round(a_, 1) for a_ in e1])

# 13: regras ao mesmo custo (médias com IC nos dois eixos)
fix = {p: json_k5(f"fixa {p}%") for p in FIXAS}
coop, indi = json_k5("demanda cooperativa"), json_k5("demanda individual")


def delta(df):
    dx = (df.B_n.astype(float) - ref.B_n.astype(float)) * 100
    dy = (df.eta_todos.astype(float) - ref.eta_todos.astype(float)) * 100
    return dx, dy


fig, ax = plt.subplots(figsize=(5.6, 3.95))
fx, fy = [0.0], [0.0]
for p in FIXAS:
    dx, dy = delta(fix[p])
    fx.append(dx.mean())
    fy.append(dy.mean())
    ax.errorbar(dx.mean(), dy.mean(), xerr=ic(dx), yerr=ic(dy), fmt="none", ecolor=CINZA, elinewidth=1, capsize=3,
                alpha=0.8)
ax.plot(fx, fy, "-s", color=CINZA, lw=2.2, ms=6, label="Fixa (ρ = 25 a 95%)")
for x_, y_, rr in zip(fx[1:], fy[1:], FIXAS):
    ax.annotate(f"{rr}%", (x_, y_), xytext=(6, -14), textcoords="offset points", fontsize=10, color=TXT)
for df, cor, mk, lab, ms in [(coop, TEAL, "o", "Por demanda, cooperativa", 11),
                              (indi, AMBAR, "D", "Por demanda, individual", 9)]:
    dx, dy = delta(df)
    ax.errorbar(dx.mean(), dy.mean(), xerr=ic(dx), yerr=ic(dy), fmt=mk, color=cor, ms=ms, ecolor=cor, elinewidth=1.6,
                capsize=4, label=lab, zorder=5)
ax.set_xlim(0, 9)
ax.set_ylim(0, 15)
eixo(ax, "ganho na fração migrada (pp)", "aumento do bloqueio de fundo (pp)")
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: virgula(v, 0)))
ax.legend(frameon=False, loc="lower right", fontsize=11)
nota_ic(ax)
salvar(fig, "g_regras")

# 13b: as mesmas regras, cenário a cenário (mostra de onde vem a largura do IC)
dfix = {p: delta(fix[p]) for p in FIXAS}
dco, din = delta(coop), delta(indi)
fig, axs = plt.subplots(2, 5, figsize=(9.0, 4.0), sharex=True, sharey=True)
for b, ax in zip(sorted(ref.index), axs.flat):
    pts = sorted([(0.0, 0.0)] + [(dfix[p][0][b], dfix[p][1][b]) for p in FIXAS])
    ax.plot(*zip(*pts), "-s", color=CINZA, lw=1.6, ms=3.5)
    ax.plot(dco[0][b], dco[1][b], "o", color=TEAL, ms=8, zorder=5)
    ax.plot(din[0][b], din[1][b], "D", color=AMBAR, ms=6, zorder=5)
    ax.set_title(f"cenário {b}", fontsize=10.5, color=TXT, pad=3)
    ax.grid(axis="y", color=GRID, lw=0.8)
    for lado in ("top", "right"):
        ax.spines[lado].set_visible(False)
    ax.tick_params(labelsize=9, colors=TXT)
ax.xaxis.set_major_formatter(mticker.FuncFormatter(lambda v, _: virgula(v, 0)))
fig.supxlabel("aumento do bloqueio de fundo (pp)", fontsize=11, color=TXT, y=0.01)
fig.supylabel("ganho na fração migrada (pp)", fontsize=11, color=TXT, x=0.01)
fig.legend(handles=[plt.Line2D([], [], color=CINZA, marker="s", ms=4, lw=1.6, label="Fixa (ρ = 25 a 95%)"),
                    plt.Line2D([], [], color=TEAL, marker="o", ms=8, ls="none", label="Por demanda, cooperativa"),
                    plt.Line2D([], [], color=AMBAR, marker="D", ms=6, ls="none", label="Por demanda, individual")],
           loc="upper center", ncol=3, frameon=False, fontsize=10.5, bbox_to_anchor=(0.5, 1.02))
fig.tight_layout(rect=(0.02, 0.0, 1, 0.92), h_pad=1.2)
fig.savefig(OUT / "g_regras_cenarios.png", dpi=220)
plt.close(fig)
print("cenarios coop", [round(v, 1) for v in dco[1]], "ind", [round(v, 1) for v in din[1]])

# 14: carga (IC da tabela de cargas)
t = pd.read_csv("output/carga/load_summary.csv").sort_values("carga")
fig, ax = plt.subplots(figsize=(5.6, 3.95))
x = np.arange(3)
co, ind_ = (t.d_eta_coop * 100).tolist(), (t.d_eta_ind * 100).tolist()
eco, eind = ((t.d_eta_coop_hi - t.d_eta_coop) * 100).tolist(), ((t.d_eta_ind_hi - t.d_eta_ind) * 100).tolist()
b1 = ax.bar(x - 0.19, co, 0.36, yerr=eco, color=TEAL, label="Os 5 em grupo", error_kw=ERR)
b2 = ax.bar(x + 0.19, ind_, 0.36, yerr=eind, color=AMBAR, label="Os 5, cada um sozinho", error_kw=ERR)
rotular(ax, b1, co, eco, 0.12)
rotular(ax, b2, ind_, eind, 0.12)
ax.set_xticks(x, ["78 Erlangs", "117 Erlangs", "156 Erlangs"])
ax.set_ylim(0, 14)
eixo(ax, "ganho na fração migrada (pp)", "carga de fundo")
ax.legend(frameon=False, loc="upper left")
nota_ic(ax)
salvar(fig, "g_carga")

# 15: aviso compartilhado (IC da análise do aviso)
w = pd.read_csv("output/carga/warning_summary.csv")
w = w[w.carga == 1.0].set_index("efeito")
lin = ["warning alone (ref_aviso - ref)", "cooperation, own times (coop - ref)", "both (coop_aviso - ref)"]
v = [w.loc[n, "media_pp"] for n in lin]
e = [w.loc[n, "ic_hi"] - w.loc[n, "media_pp"] for n in lin]
fig, ax = plt.subplots(figsize=(5.4, 3.95))
b = ax.bar(["Só aviso", "Só cooperação", "Aviso +\ncooperação"], v, yerr=e, color=[AMBAR, TEAL, AZUL], width=0.55,
           error_kw=ERR)
rotular(ax, b, v, e, 0.2)
ax.set_ylim(0, 20)
eixo(ax, "ganho na fração migrada (pp)")
nota_ic(ax)
salvar(fig, "g_aviso")
print("aviso", [round(a_, 1) for a_ in v], [round(a_, 1) for a_ in e])

# Reserva adaptativa ao longo da janela (ilustrativo): nu(t) = ceil((D - M(t)) / ((t_d - t) * m * C)), teto F
F, D, T, CAP = 200, 4.4e5, 300.0, 25.0  # slots, Gb, janela (s), Gb/s por slot com fator de modulação 2
tt = np.linspace(0, T - 1, 600)
fig, ax = plt.subplots(figsize=(5.0, 3.6))
for ritmo, cor, rot in [(1.0, TEAL, "no ritmo"), (0.7, VERMELHO, "atrasado (70% do ritmo)"),
                        (1.3, AMBAR, "adiantado (130% do ritmo)")]:
    m = np.minimum(D, ritmo * D * tt / T)
    nu = np.where(m >= D, 0, np.ceil((D - m) / ((T - tt) * CAP)))
    ax.plot(tt, np.minimum(F, nu), color=cor, lw=2.6, label=rot)
ax.axhline(F, color=CINZA, ls="--", lw=1.2)
ax.text(5, F + 4, "enlace inteiro (F)", fontsize=10, color=CINZA, va="bottom")
ax.set_xlim(0, T)
ax.set_ylim(0, 235)
eixo(ax, "slots reservados", "tempo desde o aviso (s)")
ax.legend(frameon=False, loc="upper left", fontsize=11, bbox_to_anchor=(0.0, 0.84))
ax.text(1.0, 1.02, "ilustrativo: um membro, fator de modulação 2", transform=ax.transAxes, ha="right", va="bottom",
        fontsize=10, color=CINZA)
salvar(fig, "g_reserva")

# Aviso compartilhado: quem avisa x os outros (média por cenário, IC sobre os 10 cenários)
import pickle  # noqa: E402

from run_shared_warning import pasta as pasta_aviso  # noqa: E402


def por_isp(pasta, chave):
    out = {}
    for f in pasta.glob(f"{chave}/metrics_*.json"):
        x = json.loads(f.read_text())
        for p in x["per_isp"]:
            out[(x["base_index"], p["isp_id"])] = p["eta_i"] * 100
    return out


ref_i, ref_a = por_isp(P["sem reserva"], "K_none"), por_isp(pasta_aviso(None, 1.0), "K_none")
coop_i = por_isp(P["demanda cooperativa"], "K_0-1-2-3-4")
coop_a = por_isp(pasta_aviso("demanda_max", 1.0), "K_0-1-2-3-4")
primeiro = {}
for b in range(10):
    with open(f"output/cenario_disaster_aware{b}.pkl", "rb") as f:
        cen = pickle.load(f)
    tr = {i.isp_id: i.datacenter.tempo_de_reacao for i in cen.lista_de_isps}
    primeiro.update({(b, i): v - min(tr.values()) < 1e-9 for i, v in tr.items()})


def efeito(depois, antes, quem=None):
    """Ganho médio por cenário; quem = True (primeiro a descobrir), False (os outros) ou None (todos)."""
    return np.array([np.mean([depois[k] - antes[k] for k in antes
                              if k[0] == b and (quem is None or primeiro[k] == quem)]) for b in range(10)])


# tudo contra a mesma referência: sem aviso e sem cooperação
cenarios = [ref_a, coop_i, coop_a]
fig, ax = plt.subplots(figsize=(5.6, 3.95))
x = np.arange(3)
ax.axhline(0, color=TXT, lw=0.9)
res = {}
for dx, quem, cor, rot in ((-0.27, None, NAVY, "rede inteira"), (0.0, True, VERMELHO, "primeiro a descobrir"),
                           (0.27, False, TEAL, "os outros")):
    vs = [efeito(d, ref_i, quem) for d in cenarios]
    ms, es = [v.mean() for v in vs], [ic(v) for v in vs]
    res[rot] = ms
    bars = ax.bar(x + dx, ms, 0.26, yerr=es, color=cor, label=rot, error_kw=ERR)
    for b_, m_, e_ in zip(bars, ms, es):
        y = m_ + e_ + 0.4 if m_ >= 0 else m_ - e_ - 0.4
        ax.text(b_.get_x() + b_.get_width() / 2, y, virgula(m_), ha="center", va="bottom" if m_ >= 0 else "top",
                color=NAVY, fontsize=10.5, fontweight="bold" if quem is None else "normal")
ax.set_xticks(x, ["só o\naviso", "só a\ncooperação", "aviso +\ncooperação"], fontsize=11.5)
ax.set_ylim(-9, 24)
eixo(ax, "ganho na fração migrada (pp)")
ax.legend(frameon=False, loc="upper left", fontsize=11)
ax.text(1.0, 1.02, "contra: sem aviso e sem cooperação · barras: IC 95%", transform=ax.transAxes, ha="right",
        va="bottom", fontsize=9.5, color=CINZA)
salvar(fig, "g_aviso_quem")
print("aviso quem", {k: [round(v, 1) for v in ms] for k, ms in res.items()})
