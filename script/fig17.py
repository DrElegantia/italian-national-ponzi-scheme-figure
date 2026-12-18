import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig17.csv")))[::-1]
anni = [r["anno"] + ("*" if r["stato"] == "provvisorio" else "") for r in rows]
isc = [int(r["iscritti_estero"]) / 1000 for r in rows]
can = [int(r["cancellati_estero"]) / 1000 for r in rows]
sal = [int(r["saldo"]) / 1000 for r in rows]
fig, ax = nuova_figura("Iscritti dall'estero e cancellati\nper l'estero, Italia (migliaia)")
ax.barh(anni, isc, color=GRIGI[3], edgecolor=GRIGI[1], linewidth=0.3, height=0.75, label="Iscritti dall'estero")
ax.barh(anni, [-c for c in can], color=GRIGI[1], edgecolor=GRIGI[0], linewidth=0.3, height=0.75, label="Cancellati per l'estero")
ax.plot(sal, anni, linestyle="none", marker="o", markersize=3, color=GRIGI[0], label="Saldo")
ax.axvline(0, color=GRIGI[0], linewidth=0.6)
ax.set_xlim(-250, 600); ax.set_xticks([-200, 0, 200, 400, 600])
ax.xaxis.set_major_formatter(FuncFormatter(lambda v, p: it(abs(v))))
ax.margins(y=0.01); ax.grid(axis="y", visible=False); ax.set_axisbelow(True)
ax.tick_params(axis="y", length=0, labelsize=6.8)
h, l = ax.get_legend_handles_labels()
ax.legend([h[1], h[2], h[0]], [l[1], l[2], l[0]], loc="upper center", bbox_to_anchor=(0.45, -0.05), ncol=3, frameon=False, columnspacing=0.8, handlelength=1.2, handletextpad=0.4, fontsize=6.8)
salva(fig, "fig17", fonte="ISTAT, iscrizioni e cancellazioni anagrafiche (via Eurostat\nmigr_imm1ctz, migr_emi1ctz); 2025: ISTAT, bilancio demografico.",
      nota="* 2025 dato provvisorio.")
