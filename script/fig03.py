import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig03.csv")))
anni = [r["anno_1gennaio"] for r in rows][::-1]; val = [float(r["indice_dipendenza_anziani"]) for r in rows][::-1]
fig, ax = nuova_figura("Indice di dipendenza degli anziani:\nover 65 ogni 100 persone di 15-64 anni")
ax.barh(anni, val, color=GRIGI[2], edgecolor=GRIGI[0], linewidth=0.4, height=0.7)
for y, v in zip(anni, val):
    ax.text(v + 0.5, y, it(v, 1), va="center", fontsize=6.5)
ax.set_xlim(0, 45); ax.margins(y=0.01); ax.grid(axis="y", visible=False)
ax.tick_params(axis="y", length=0)
salva(fig, "fig03", fonte="ISTAT, Indicatori demografici (31/03/2026).",
      nota="Dati al 1° gennaio; 2026 stima.")
