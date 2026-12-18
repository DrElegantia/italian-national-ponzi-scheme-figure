import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig07.csv")))
anni = [r["anno"] for r in rows]
ass = [int(r["assistenziali"]) / 1000 for r in rows]; prev = [int(r["previdenziali"]) / 1000 for r in rows]
fig, ax = nuova_figura("Nuove prestazioni INPS liquidate\nper tipo, migliaia")
ax.barh(anni, ass, color=GRIGI[1], edgecolor=GRIGI[0], linewidth=0.3, height=0.72, label="Assistenziali")
ax.barh(anni, prev, left=ass, color=GRIGI[4], edgecolor=GRIGI[0], linewidth=0.3, height=0.72, label="Previdenziali")
for y, a, p, r in zip(anni, ass, prev, rows):
    ax.text(a + p + 15, y, it(float(r["quota_assistenziali_pct"]), 1) + "%", va="center", fontsize=6.5)
ax.invert_yaxis(); ax.set_xlim(0, 1700); ax.set_xticks([0, 500, 1000, 1500])
ax.set_xticklabels([it(x) for x in [0, 500, 1000, 1500]])
ax.margins(y=0.01); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.06), ncol=2, frameon=False, borderaxespad=0)
salva(fig, "fig07", fonte="Itinerari Previdenziali, Rapporto n. 13 (2026), tab. 2.1.",
      nota="Esclusa ex INPDAP. A destra: quota delle assistenziali sul totale.")
