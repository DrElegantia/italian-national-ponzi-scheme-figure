import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig_anziani_eu.csv")))
nomi = {"IT": "Italia", "ES": "Spagna", "FR": "Francia", "PL": "Polonia", "DE": "Germania", "EU27_2020": "UE27"}
stile = {"IT": (GRIGI[0], "-", "o", 1.9), "ES": (GRIGI[1], "--", "s", 1.0), "FR": (GRIGI[2], "-.", "^", 1.0),
         "PL": (GRIGI[6], (0, (3, 1, 1, 1, 1, 1)), "x", 1.0), "DE": (GRIGI[1], (0, (5, 1)), "v", 1.0), "EU27_2020": (GRIGI[2], ":", "D", 1.3)}
fig, ax = nuova_figura("Reddito mediano degli over 65\nrispetto a quello degli under 65,\n2005-2025")
for g in ["IT", "ES", "FR", "DE", "EU27_2020"]:
    pts = sorted((int(r["time"]), float(r["ratio"]) * 100) for r in rows if r["geo"] == g and 2005 <= int(r["time"]) <= 2025)
    xs, ys = zip(*pts)
    c, ls, m, lw = stile[g]
    ax.plot(xs, ys, color=c, linestyle=ls, marker=m, markersize=2.8, markevery=4, linewidth=lw, label=nomi[g], zorder=3 if g == "IT" else 2)
ax.axhline(100, color="#333333", linewidth=0.6)
ax.set_ylim(70, 115)
ax.set_xticks([2005, 2010, 2015, 2020, 2025])
ax.set_ylabel("Under 65 = 100")
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: it(v)))
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.1), ncol=3, frameon=False, handlelength=2.6, columnspacing=1.0)
salva(fig, "fig_anziani_eu", fonte="Eurostat, ilc_pnp2 (aggiornamento 17/09/2026); reddito\ndisponibile equivalente mediano, anno dell'indagine EU-SILC.")
