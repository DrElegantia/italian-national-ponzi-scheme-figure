import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig22.csv")))
reg = [r for r in rows if r["codice_nuts"] != "IT"][::-1]
ita = float([r for r in rows if r["codice_nuts"] == "IT"][0]["tasso_2025"])
n = [r["macroregione"] for r in reg]; v = [float(r["tasso_2025"]) for r in reg]
fig, ax = nuova_figura("Tasso di occupazione femminile\n(20-64 anni) per macroregione, 2025")
ax.barh(n, v, color=GRIGI[2], edgecolor=GRIGI[0], linewidth=0.4, height=0.6)
for y, x in zip(n, v):
    ax.text(x + 1, y, it(x, 1) + "%", va="center", fontsize=7.5)
ax.axvline(ita, color=GRIGI[0], ls="--", lw=0.9)
ax.text(ita, len(n) - 0.35, f"Italia\n{it(ita, 1)}%", ha="center", va="bottom", fontsize=7,
        bbox=dict(facecolor="white", edgecolor="none", pad=1))
ax.set_ylim(-0.6, len(n) + 0.3)
ax.set_xlim(0, 82); ax.set_xlabel("% delle donne di 20-64 anni")
ax.set_axisbelow(True); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
salva(fig, "fig22", fonte="Eurostat, lfst_r_lfe2emprt (macroregioni NUTS 1),\naggiornamento 30/10/2026.")
