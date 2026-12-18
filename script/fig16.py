import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, TRATTI, MARKER, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig16.csv")))
classi = ["65 anni e più", "55-64 anni", "35-44 anni", "Fino a 35 anni", "45-54 anni"]
col = [GRIGI[0], GRIGI[2], GRIGI[1], GRIGI[0], GRIGI[6]]
fig, ax = nuova_figura("Reddito familiare netto mediano per età\ndel principale percettore (2003 = 100)")
for i, c in enumerate(classi):
    s = [(int(r["anno_redditi"]), float(r["indice_2003_100"])) for r in rows if r["eta_principale_percettore"] == c]
    x, y = zip(*sorted(s))
    ax.plot(x, y, color=col[i], linestyle=TRATTI[i], marker=MARKER[i], markersize=2.4, linewidth=1.6 if i in (0, 3) else 1.0, label=c)
    ax.text(x[-1] + 0.5, y[-1], it(y[-1], 0), va="center", fontsize=7)
ax.set_xticks([2005, 2010, 2015, 2020]); ax.set_xlim(2002.5, 2026.5)
ax.set_ylim(90, 192)
ax.legend(loc="upper left", frameon=False, handlelength=2.6)
ax.set_xlabel("Anno di riferimento dei redditi")
salva(fig, "fig16", fonte="ISTAT, Condizioni di vita e reddito delle famiglie, dataflow\n32_292 (aggiornamento 21/04/2026); esclusi i fitti imputati.",
      nota="Valori nominali.")
