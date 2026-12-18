import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
import numpy as np
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig20.csv")))
paesi = [("FR", "Francia"), ("ES", "Spagna"), ("IT", "Italia"), ("DE", "Germania")]
cls = ["0-9", "10-19", "20-49", "50-249", "GE250"]
etich = ["0-9", "10-19", "20-49", "50-249", "250 e oltre"]
v = {(r["paese"], r["classe_addetti"]): float(r["fatturato_per_occupato_migliaia_2024"]) for r in rows}
col = [GRIGI[4], GRIGI[3], GRIGI[0], GRIGI[2]]
fig, ax = nuova_figura("Fatturato per occupato per classe\ndi addetti, 2024 (migliaia di euro)")
h = 0.2
base = np.arange(len(cls))[::-1].astype(float)
for i, (cod, nome) in enumerate(paesi):
    y = base + (1.5 - i) * h
    vals = [v[(cod, c)] for c in cls]
    ax.barh(y, vals, height=h, color=col[i], edgecolor=GRIGI[0], linewidth=0.4, label=nome)
    for yy, x in zip(y, vals):
        ax.text(x + 4, yy, it(x), va="center", fontsize=6.5)
ax.set_yticks(base); ax.set_yticklabels(etich)
ax.set_ylabel("Addetti per impresa")
ax.set_xlim(0, 420)
ax.set_axisbelow(True); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.legend(loc="upper center", bbox_to_anchor=(0.45, -0.07), ncol=4, frameon=False,
          handlelength=1, columnspacing=0.8, handletextpad=0.4)
salva(fig, "fig20", fonte="Eurostat, sbs_sc_ovw (sezioni B-S esclusa O\ne S94), aggiornamento 30/09/2026.")
