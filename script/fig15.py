import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig15.csv")))[::-1]
eta = [r["eta_principale_percettore"] for r in rows]
gd = [float(r["grande_difficolta_2024"]) for r in rows]
d = [float(r["difficolta_2024"]) for r in rows]
fig, ax = nuova_figura("Famiglie con difficoltà a fine mese,\nper età del principale percettore, 2024 (%)")
ax.barh(eta, gd, color=GRIGI[0], edgecolor=GRIGI[0], linewidth=0.4, height=0.6, label="Con grande difficoltà")
ax.barh(eta, d, left=gd, color=GRIGI[3], edgecolor=GRIGI[0], linewidth=0.4, height=0.6, label="Con difficoltà")
for y, a, b in zip(eta, gd, d):
    ax.text(a / 2, y, it(a, 1), va="center", ha="center", fontsize=7, color="white")
    ax.text(a + b / 2, y, it(b, 1), va="center", ha="center", fontsize=7)
    ax.text(a + b + 0.4, y, it(a + b, 1), va="center", fontsize=7, fontweight="bold")
ax.set_xlim(0, 26); ax.grid(axis="y", visible=False); ax.set_axisbelow(True); ax.tick_params(axis="y", length=0)
ax.set_xlabel("% di famiglie")
ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.1), ncol=1, frameon=False)
salva(fig, "fig15", fonte="ISTAT, dataflow 34_226 \"Famiglie per capacità\ndi arrivare a fine mese\" (esploradati.istat.it).",
      nota="In grassetto il totale delle due modalità.")
