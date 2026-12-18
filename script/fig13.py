import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig13.csv")))
rows = sorted(rows, key=lambda r: (float(r["eta66_75_pct"]), r["paese"]))
paesi = [r["paese"] for r in rows]; val = [float(r["eta66_75_pct"]) for r in rows]
fig, ax = nuova_figura("Reddito medio dei 66-75enni in %\ndel reddito medio della popolazione, 2023")
col = [GRIGI[0] if p == "Italia" else GRIGI[3] for p in paesi]
ax.barh(paesi, val, color=col, edgecolor=GRIGI[1], linewidth=0.3, height=0.72)
for y, v in zip(paesi, val):
    ax.text(v + 1, y, it(v, 1), va="center", fontsize=6.5,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
ax.set_xlim(0, 125); ax.set_xticks([0, 25, 50, 75, 100])
ax.margins(y=0.01); ax.grid(axis="y", visible=False); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0, labelsize=6.8)
salva(fig, "fig13", fonte="OCSE, Income Distribution Database (reddito disponibile\nequivalente medio), dati 2023, scaricati il 14/11/2026.",
      nota="Paesi OCSE con dato 2023; 100 = media della popolazione.")
