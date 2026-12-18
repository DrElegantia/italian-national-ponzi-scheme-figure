import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, TRATTI, MARKER, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig14.csv")))
livelli = [50, 67, 80, 100, 125, 167]
nomi = {"IT": "Italia", "DE": "Germania", "FR": "Francia", "EU27_2020": "UE27", "ES": "Spagna", "PL": "Polonia"}
stile = {"IT": (GRIGI[0], "-", "o", 1.8), "DE": (GRIGI[1], "--", "s", 1.0), "FR": (GRIGI[2], "-.", "^", 1.0),
         "EU27_2020": (GRIGI[1], ":", "D", 1.2), "ES": (GRIGI[2], (0, (5, 1)), "v", 1.0), "PL": (GRIGI[6], (0, (3, 1, 1, 1, 1, 1)), "x", 1.0)}
fig, ax = nuova_figura("Stipendio netto in % del costo del\nlavoro per livello di retribuzione, 2025")
x = list(range(len(livelli)))
for g in ["IT", "DE", "FR", "EU27_2020", "ES", "PL"]:
    v = [float(r["netto_su_costo_pct"]) for l in livelli for r in rows if r["geo"] == g and int(r["livello_pct_media"]) == l]
    c, ls, m, lw = stile[g]
    ax.plot(x, v, color=c, linestyle=ls, marker=m, markersize=3.5, linewidth=lw, label=nomi[g], zorder=3 if g == "IT" else 2)
ax.set_xticks(x); ax.set_xticklabels([f"{l}%" for l in livelli])
ax.set_xlabel("Retribuzione lorda in % della media")
ax.set_ylabel("Netto / costo totale (%)")
ax.set_ylim(40, 92)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: it(v)))
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=3, frameon=False, handlelength=2.6, columnspacing=1.0)
salva(fig, "fig14", fonte="Eurostat, earn_nt_net (aggiornamento 10/11/2026);\nlavoratore single senza figli.")
