import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig02.csv")))
anni = [int(r["anno"]) for r in rows]; val = [float(r["aliquota_fpld_pct"]) for r in rows]
fig, ax = nuova_figura("Aliquota contributiva IVS del Fondo\nlavoratori dipendenti (FPLD), %")
ax.barh(anni, val, color=GRIGI[2], edgecolor="none", height=0.8)
for a in (1960, 1980, 1996, 2007, 2026):
    v = val[anni.index(a)]
    ax.text(v + 0.4, a, f"{a}: {it(v, 2)}", va="center", fontsize=6.5)
ax.set_ylim(2026.8, 1959.2)
ax.set_yticks(range(1960, 2026, 5))
ax.set_xlim(0, 44); ax.set_xticks(range(0, 41, 10))
ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
salva(fig, "fig02", fonte="Itinerari Previdenziali, Rapporto n. 13 (2026),\ntab. A.6. Aliquote medie dell'anno.")
