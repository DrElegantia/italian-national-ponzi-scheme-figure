import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig21.csv")))
nomi = {"DE": "Germania", "FR": "Francia", "IT": "Italia", "ES": "Spagna"}
p = [nomi[r["paese"]] for r in rows][::-1]
prod = [float(r["produttivita_migliaia_2024"]) for r in rows][::-1]
quota = [float(r["quota_occupati_pct_2024"]) for r in rows][::-1]
fig, (a1, a2) = nuova_figura("Microimprese (0-9 addetti),\n2024", nrows=2)
for ax, vals, tit, lim, fmt, c in [
        (a1, prod, "Valore aggiunto per occupato\n(migliaia di euro)", 70, lambda x: it(x, 1), GRIGI[3]),
        (a2, quota, "Quota degli occupati nelle\nmicroimprese sul totale (%)", 50, lambda x: it(x, 1) + "%", GRIGI[3])]:
    cols = [GRIGI[0] if n == "Italia" else c for n in p]
    ax.barh(p, vals, color=cols, edgecolor=GRIGI[0], linewidth=0.4, height=0.6)
    for y, x in zip(p, vals):
        ax.text(x + lim * 0.015, y, fmt(x), va="center", fontsize=7)
    ax.set_title(tit, fontsize=8, loc="left", fontweight="normal")
    ax.set_axisbelow(True); ax.set_xlim(0, lim); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
salva(fig, "fig21", fonte="Eurostat, sbs_sc_ovw (sezioni B-S esclusa O\ne S94), aggiornamento 30/09/2026.")
