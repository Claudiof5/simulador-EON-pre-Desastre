"""Figuras novas da apresentação: provedores do cenário 0 sobre a USNET e alocação de uma requisição."""
import pickle
import sys
from pathlib import Path

import matplotlib
import networkx as nx

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

sys.path.insert(0, ".")
from simulador.generators.datacenter_generator import DatacenterGenerator  # noqa: E402

OUT = Path(__file__).parent / "img"
NAVY, TXT, CINZA_CLARO = "#1B2235", "#2E3A59", "#D5DAE3"
VERMELHO, VERDE, TEAL, AMBAR = "#C0392B", "#2E8B57", "#2A9D8F", "#E09F3E"
CORES = ["#0072B2", "#E69F00", "#009E73", "#CC79A7", "#56B4E9"]  # Okabe-Ito, um por provedor
plt.rcParams.update({"font.family": "sans-serif", "font.sans-serif": ["DejaVu Sans"], "font.size": 11})

# Mesmo layout da figura de topologia do artigo
G = nx.read_weighted_edgelist("topology/usa", nodetype=int)
POS = nx.spring_layout(G, seed=7)
POS[5] = POS[5] + [-0.08, 0.06]
POS[3] = POS[3] + [-0.08, -0.04]
POS[4] = (POS[5] + POS[3]) / 2 + [0.10, 0.07]
POS[20] = POS[20] + [0.06, -0.04]
NO_D = 9

with open("output/cenario_disaster_aware0.pkl", "rb") as f:
    cen = pickle.load(f)
isps = sorted(cen.lista_de_isps, key=lambda i: i.isp_id)
destinos = {i.isp_id: DatacenterGenerator.destino_mais_distante(G, NO_D, i.nodes, "distancia") for i in isps}


def chave(e):
    return tuple(sorted(e))


uso = {}
for i in isps:
    for e in i.edges:
        uso[chave(e)] = uso.get(chave(e), 0) + 1

# --- provedores sobre a infraestrutura: 5 overlays + sigma(e) ---
fig, axes = plt.subplots(2, 3, figsize=(10, 5.6))
for ax, isp, cor in zip(axes.flat, isps, CORES):
    nx.draw_networkx_edges(G, POS, ax=ax, edge_color=CINZA_CLARO, width=1.0)
    nx.draw_networkx_edges(G, POS, edgelist=[chave(e) for e in isp.edges], ax=ax, edge_color=cor, width=2.6)
    fora = [n for n in G.nodes if n not in isp.nodes]
    nx.draw_networkx_nodes(G, POS, nodelist=fora, ax=ax, node_size=28, node_color="white", edgecolors=CINZA_CLARO)
    nx.draw_networkx_nodes(G, POS, nodelist=[n for n in isp.nodes if n != NO_D], ax=ax, node_size=34, node_color=cor)
    nx.draw_networkx_nodes(G, POS, nodelist=[NO_D], ax=ax, node_size=120, node_color=VERMELHO)
    d = destinos[isp.isp_id]
    nx.draw_networkx_nodes(G, POS, nodelist=[d], ax=ax, node_size=150, node_color="white", edgecolors=VERDE,
                           linewidths=2.4)
    ax.set_title(f"Provedor {isp.isp_id + 1}: {len(isp.nodes)} nós, {len(isp.edges)} enlaces", fontsize=11,
                 color=NAVY)
    ax.axis("off")
ax = axes.flat[5]
cmap = plt.get_cmap("YlOrRd")
nx.draw_networkx_edges(G, POS, ax=ax, edge_color=CINZA_CLARO, width=1.0)
for s in range(1, 6):
    es = [e for e, c in uso.items() if c == s]
    nx.draw_networkx_edges(G, POS, edgelist=es, ax=ax, edge_color=[cmap(0.15 + 0.85 * (s - 1) / 4)], width=1.2 + 0.7 * s,
                           label=f"{s}")
nx.draw_networkx_nodes(G, POS, ax=ax, node_size=20, node_color=TXT)
nx.draw_networkx_nodes(G, POS, nodelist=[NO_D], ax=ax, node_size=120, node_color=VERMELHO)
ax.legend(title="σ(e): provedores", loc="lower right", fontsize=9, title_fontsize=9, frameon=False, ncol=5,
          handlelength=1.2, columnspacing=0.6, bbox_to_anchor=(1.02, -0.12))
ax.set_title("Quantos provedores usam cada enlace", fontsize=11, color=NAVY)
ax.axis("off")
fig.legend(handles=[
    Line2D([], [], marker="o", ls="", ms=9, color=VERMELHO, label="nó 9: datacenters, zona de desastre"),
    Line2D([], [], marker="o", ls="", ms=9, mfc="white", mec=VERDE, mew=2.2, label="destino da migração"),
    Line2D([], [], color=CINZA_CLARO, lw=2, label="enlace fora da overlay"),
], loc="lower center", ncol=3, frameon=False, fontsize=10, bbox_to_anchor=(0.5, -0.01))
fig.tight_layout(rect=(0, 0.05, 1, 1))
fig.savefig(OUT / "provedores.png", dpi=220)
plt.close(fig)
print("sigma:", {s: sum(1 for c in uso.values() if c == s) for s in range(1, 6)}, "destinos:", destinos)

# --- alocação de uma requisição num caminho de 3 enlaces ---
# O que o First-Fit escolheria em cada enlace sem cada regra: sem continuidade, o 1º bloco de 3 vizinhos livres
# (A–B 3-5, B–C 6-8, C–D 6-8); sem contiguidade, os 3 primeiros slots livres (A–B 3,4,5; B–C 2,6,7; C–D 1,3,6).
F = 14
ocupado = {"A–B": {0, 1, 5, 6, 7, 11}, "B–C": {0, 2, 3, 4, 11, 13}, "C–D": {1, 3, 4, 11, 13}}
sem_continuidade = {e: next(s for s in range(F - 2) if not ({s, s + 1, s + 2} & o)) for e, o in ocupado.items()}
sem_contiguidade = {e: [s for s in range(F) if s not in o][:3] for e, o in ocupado.items()}
livres = [s for s in range(F - 2) if all(not ({s, s + 1, s + 2} & o) for o in ocupado.values())]
nova = [livres[0], livres[0] + 1, livres[0] + 2]
AMB, VERM = "#E09F3E", "#C0392B"
fig, ax = plt.subplots(figsize=(7.2, 3.0))
for r, (enl, occ) in enumerate(ocupado.items()):
    y = 2 - r
    for s in range(F):
        cor = "#9AA5B8" if s in occ else ("white")
        if s in nova:
            cor = TEAL
        ax.add_patch(Rectangle((s, y), 0.92, 0.7, facecolor=cor, edgecolor="#7A8599", lw=0.8))
    ax.add_patch(Rectangle((sem_continuidade[enl] - 0.06, y - 0.06), 2.96, 0.82, fill=False, edgecolor=AMB, lw=2.2,
                           ls=(0, (3, 2)), zorder=4))
    for s in sem_contiguidade.get(enl, []):
        ax.add_patch(Rectangle((s + 0.07, y + 0.07), 0.78, 0.56, fill=False, edgecolor=VERM, lw=2.2, ls=":", zorder=5))
    ax.text(-0.4, y + 0.35, f"enlace {enl}", ha="right", va="center", fontsize=11, color=NAVY)
ax.add_patch(Rectangle((nova[0] - 0.12, -0.14), 3.08, 2.98, fill=False, edgecolor=TEAL, lw=2, ls="--"))
for s in range(F):
    ax.text(s + 0.46, -0.32, str(s + 1), ha="center", va="top", fontsize=9, color=TXT)
ax.text(F / 2, -0.85, "slot de frequência", ha="center", va="top", fontsize=10, color=TXT)
ax.set_xlim(-3.2, F + 0.2)
ax.set_ylim(-1.2, 2.9)
ax.axis("off")
fig.legend(handles=[Rectangle((0, 0), 1, 1, fc="#9AA5B8", ec="#7A8599", label="ocupado"),
                    Rectangle((0, 0), 1, 1, fc="white", ec="#7A8599", label="livre"),
                    Rectangle((0, 0), 1, 1, fc=TEAL, ec="#7A8599", label="nova requisição (3 slots)")],
           loc="upper center", ncol=3, frameon=False, fontsize=10, bbox_to_anchor=(0.55, 1.02))
fig.legend(handles=[Rectangle((0, 0), 1, 1, fc="none", ec=AMB, lw=2, ls=(0, (3, 2)),
                              label="sem continuidade: 1º bloco de 3 em cada enlace"),
                    Rectangle((0, 0), 1, 1, fc="none", ec=VERM, lw=2, ls=":",
                              label="sem contiguidade: 3 primeiros livres")],
           loc="upper center", ncol=2, frameon=False, fontsize=9, bbox_to_anchor=(0.55, 0.92),
           columnspacing=1.2, handlelength=1.6)
fig.tight_layout(rect=(0, 0, 1, 0.8))
fig.savefig(OUT / "alocacao.png", dpi=220)
plt.close(fig)
print("bloco escolhido (First-Fit):", [s + 1 for s in nova])
print("sem continuidade:", {e: s + 1 for e, s in sem_continuidade.items()}, "sem contiguidade:",
      {e: [s + 1 for s in v] for e, v in sem_contiguidade.items()})
