import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig19.csv")))
etich = {"0-9": "0-9", "10-19": "10-19", "20-49": "20-49", "50-249": "50-249", "GE250": "250 e oltre"}
cl = [etich[r["classe_addetti"]] for r in rows][::-1]
val = [int(r["imprese_2024"]) for r in rows][::-1]
tot = sum(val)
fig, ax = nuova_figura("Imprese in Italia per classe di addetti,\n2024")
ax.barh(cl, val, color=GRIGI[2], edgecolor=GRIGI[0], linewidth=0.4, height=0.6)
for y, v in zip(cl, val):
    ax.text(v + 60000, y, f"{it(v)}\n({it(100*v/tot, 1)}%)", va="center", fontsize=7)
ax.set_xlim(0, 5.9e6)
ax.set_xticks([0, 1e6, 2e6, 3e6, 4e6, 5e6])
ax.set_xticklabels(["0", "1", "2", "3", "4", "5"])
ax.set_xlabel("Milioni di imprese")
ax.set_ylabel("Addetti per impresa")
ax.set_axisbelow(True); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
salva(fig, "fig19", fonte="Eurostat, sbs_sc_ovw (sezioni B-S esclusa O\ne S94), aggiornamento 30/09/2026.",
      nota="Tra parentesi la quota sul totale delle imprese.")
