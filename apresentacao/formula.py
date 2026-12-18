"""Fórmula da reserva por demanda (slide 12), com a notação do artigo, em branco sobre fundo transparente."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

matplotlib.rcParams["mathtext.fontset"] = "stix"
NU = r"$\nu_o(t)=\left\lceil\dfrac{\left(D_o-M_o(t)\right)^{+}}{(t_d-t)\,\kappa_o\,C}\right\rceil$"
R = r"$R_e(t)=\min\left(F,\ \max_{o\,\in\,\mathrm{cl}(e)}\ \nu_o(t)\right)$"
LEG1 = (r"$D_o$: volume crítico do membro $o$   ·   $M_o(t)$: já migrado até $t$   ·   "
        r"$t_d$: instante da falha   ·   $(x)^{+}=\max(x,0)$")
LEG2 = (r"$\kappa_o\,C$: capacidade de um slot no caminho de $o$   ·   $F$: slots por enlace   ·   "
        r"$\mathrm{cl}(e)$: membros com corredor em $e$")

fig = plt.figure(figsize=(8.4, 1.5))
fig.text(0.27, 0.66, NU, color="white", fontsize=24, ha="center", va="center")
fig.text(0.76, 0.66, R, color="white", fontsize=24, ha="center", va="center")
for y, leg in ((0.2, LEG1), (0.05, LEG2)):
    fig.text(0.5, y, leg, color="#DDE2EA", fontsize=10, ha="center", va="center", family="DejaVu Sans")
saida = Path(__file__).parent / "img" / "formula_reserva.png"
fig.savefig(saida, dpi=250, transparent=True)
print(saida)
