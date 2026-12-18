import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig04.csv")))
anni = [r["anno"] for r in rows]; val = [float(r["figli_per_donna"]) for r in rows]
fig, ax = nuova_figura("Numero medio di figli per donna\nin Italia (1999-2025)")
ax.barh(anni, val, color=GRIGI[2], edgecolor=GRIGI[0], linewidth=0.4, height=0.7)
for y, v in zip(anni, val):
    ax.text(v + 0.02, y, it(v, 2), va="center", fontsize=6.5)
ax.invert_yaxis(); ax.set_xlim(0, 1.65); ax.set_xticks([0, 0.5, 1, 1.5])
ax.set_xticklabels([it(x, 1) for x in [0, 0.5, 1, 1.5]])
ax.margins(y=0.01); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
salva(fig, "fig04", fonte="ISTAT, Indicatori di fecondità (21/10/2026).")
