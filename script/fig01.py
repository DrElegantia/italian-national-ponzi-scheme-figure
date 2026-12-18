import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig01.csv")))
anni = [r["anno"] for r in rows][::-1]; val = [float(r["miliardi"]) for r in rows][::-1]
fig, ax = nuova_figura("Trasferimenti dal bilancio dello Stato\nall'INPS (GIAS), miliardi di euro")
ax.barh(anni, val, color=GRIGI[2], edgecolor=GRIGI[0], linewidth=0.4, height=0.7)
for y, v in zip(anni, val):
    ax.text(v + 2, y, it(v, 1), va="center", fontsize=7)
ax.set_xlim(0, 205); ax.margins(y=0.01); ax.grid(axis="y", visible=False)
ax.tick_params(axis="y", length=0)
salva(fig, "fig01", fonte="Itinerari Previdenziali, Rapporto n. 13 (2026), tab. 4.10;\nper il 2025 INPS, Rendiconto generale 2025.")
