"""Rede de exemplo do slide 2: o caminho A-B-C-D usado na figura de alocação e um caminho alternativo."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

NAVY, TXT, CINZA, TEAL, AMBAR = "#1B2235", "#2E3A59", "#8D99AE", "#2A9D8F", "#E09F3E"
pos = {"A": (0, 1), "B": (1.2, 1.5), "C": (2.5, 1.3), "D": (3.6, 0.8), "E": (0.9, 0.1), "F": (2.4, 0.0)}
caminho = [("A", "B"), ("B", "C"), ("C", "D")]
alternativo = [("A", "E"), ("E", "F"), ("F", "D")]
outros = [("B", "E"), ("C", "F"), ("B", "F")]

fig, ax = plt.subplots(figsize=(3.8, 2.3))
for u, v in outros:
    ax.plot(*zip(pos[u], pos[v]), color=CINZA, lw=1.6, zorder=1)
for u, v in alternativo:
    ax.plot(*zip(pos[u], pos[v]), color=AMBAR, lw=2.2, ls=(0, (4, 3)), zorder=1)
for u, v in caminho:
    ax.plot(*zip(pos[u], pos[v]), color=TEAL, lw=4, zorder=2)
for n, (x, y) in pos.items():
    no_caminho = n in "ABCD"
    ax.scatter(x, y, s=520, color="white", edgecolor=TEAL if no_caminho else CINZA, linewidth=2.2, zorder=3)
    ax.text(x, y, n, ha="center", va="center", fontsize=13, color=NAVY, fontweight="bold", zorder=4)
ax.plot([], [], color=TEAL, lw=4, label="caminho escolhido")
ax.plot([], [], color=AMBAR, lw=2.2, ls=(0, (4, 3)), label="outro caminho candidato")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0.0), ncol=1, fontsize=10, handlelength=2.4)
ax.set_xlim(-0.35, 3.95)
ax.set_ylim(-0.35, 1.85)
ax.set_aspect("equal")
ax.axis("off")
saida = Path(__file__).parent / "img" / "rede_exemplo.png"
fig.savefig(saida, dpi=250, transparent=True, bbox_inches="tight", pad_inches=0.03)
print(saida)
