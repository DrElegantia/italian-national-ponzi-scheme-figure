import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig10.csv")))
rows = sorted(rows, key=lambda r: float(r["arr_2025"]))
paesi = [r["paese"] for r in rows]; val = [float(r["arr_2025"]) * 100 for r in rows]
fig, ax = nuova_figura("Tasso di sostituzione aggregato\ndelle pensioni, 2025 (%)")
col = [GRIGI[0] if p == "Italia" else GRIGI[2] for p in paesi]
ax.barh(paesi, val, color=col, edgecolor=GRIGI[0], linewidth=0.4, height=0.65)
for y, v in zip(paesi, val):
    ax.text(v + 1, y, it(v), va="center", fontsize=7.5)
ax.set_xlim(0, 92); ax.grid(axis="y", visible=False); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
ax.set_xlabel("%")
salva(fig, "fig10", fonte="Eurostat, ilc_pnp3 (aggiornamento 20/10/2026).",
      nota="Pensione lorda mediana dei 65-74enni in % del reddito\nda lavoro lordo mediano dei 50-59enni.")
