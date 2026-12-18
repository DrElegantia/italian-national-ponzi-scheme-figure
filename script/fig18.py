import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig18.csv")))
x = [int(r["anno"]) for r in rows]; y = [float(r["ctfp_ita_usa1"]) for r in rows]
fig, ax = nuova_figura("Produttività totale dei fattori\ndell'Italia a PPA (Stati Uniti = 1)")
ax.plot(x, y, color=GRIGI[0], linewidth=1.4)
ax.axhline(1, color=GRIGI[2], linewidth=0.7, linestyle="--")
for a in (1980, 2023):
    v = y[x.index(a)]
    ax.plot([a], [v], marker="o", color=GRIGI[0], markersize=3)
    ax.annotate(f"{a}: {it(v, 2)}", (a, v), xytext=(-4 if a == 2023 else 4, 8 if a == 1980 else -12),
                textcoords="offset points", ha="right" if a == 2023 else "left", fontsize=7)
ax.set_xticks([1960, 1970, 1980, 1990, 2000, 2010, 2020]); ax.set_xlim(1952, 2025)
ax.set_xticklabels(["1960", "", "1980", "", "2000", "", "2020"])
ax.set_ylim(0.5, 1.3)
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, p: it(v, 1)))
ax.set_ylabel("Indice, Stati Uniti = 1")
salva(fig, "fig18", fonte="Penn World Table 11.0 (Groningen Growth and\nDevelopment Centre, 2025), variabile ctfp.")
