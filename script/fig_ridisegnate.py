"""Ridisegna nello stile del libro le figure rimaste in formato originale (PVR, espatri, premio laurea).
I valori degli espatri sono misurati sul grafico della prima edizione (dati/fig_espatri.csv)."""
import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
D = Path(__file__).parent.parent / "dati"
rd = lambda n: list(csv.DictReader(open(D / n)))

# PVR
r = rd("fig_pvr.csv"); eta = [a["eta"] for a in r]; v = [int(a["pvr"]) for a in r]
fig, ax = nuova_figura("PVR medio per età di\npensionamento")
b = ax.bar(eta, v, color=GRIGI[2], edgecolor=GRIGI[0], linewidth=0.6, width=0.7)
for rect, val in zip(b, v): ax.text(rect.get_x() + rect.get_width() / 2, val + 3, str(val), ha="center", fontsize=7.5)
ax.axhline(100, color=GRIGI[0], lw=0.8, ls="--"); ax.text(5.45, 103, "Equilibrio", ha="right", fontsize=7)
ax.set_ylim(0, 200); ax.set_xlabel("Età di pensionamento"); ax.set_ylabel("PVR (100 = equilibrio)")
salva(fig, "fig_pvr", fonte="CeRP (2011), ripreso da lavoce.info,\n\"Il regalo del retributivo\".")

# Espatri
r = rd("fig_espatri.csv"); x = [int(a["anno"]) for a in r]; tot = [int(a["saldo_totale"]) / 1000 for a in r]; lau = [int(a["saldo_laureati"]) / 1000 for a in r]
fig, ax = nuova_figura("Espatri netti di cittadini\nitaliani, laureati e non\nlaureati (migliaia)")
ax.bar(x, lau, color=GRIGI[0], width=0.75, label="Laureati")
ax.bar(x, [t - l for t, l in zip(tot, lau)], bottom=lau, color=GRIGI[4], width=0.75, label="Non laureati")
for xi, t, l in zip(x, tot, lau): ax.text(xi, t + 1, f"{round(l / t * 100)}%", ha="center", fontsize=6.5)
ax.set_xticks([2013, 2015, 2017, 2019, 2021, 2023]); ax.set_ylim(0, 90); ax.set_ylabel("Migliaia di persone")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=2, frameon=False)
salva(fig, "fig_espatri", fonte="ISTAT, elaborazione OCPI (valori della prima edizione);\nsopra le barre la quota di laureati.")

# Premio laurea
r = rd("fig_premio_laurea.csv"); r = sorted(r, key=lambda a: (a["paese"] == "Italia", -int(a["premio_migliaia_usd_ppp"])))
p = [a["paese"] for a in r][::-1]; v = [int(a["premio_migliaia_usd_ppp"]) for a in r][::-1]
fig, ax = nuova_figura("Guadagno netto di una laurea\nlungo la carriera, migliaia di\ndollari a parità di potere\nd'acquisto")
cols = [GRIGI[0] if q == "Italia" else GRIGI[2] for q in p]
b = ax.barh(p, v, color=cols, height=0.65)
for rect, val in zip(b, v): ax.text(val + 4, rect.get_y() + rect.get_height() / 2, str(val), va="center", fontsize=7.5)
ax.axvline(198, color=GRIGI[0], lw=0.8, ls="--"); ax.set_xlim(0, 340); ax.grid(axis="y", visible=False)
salva(fig, "fig_premio_laurea", fonte="elaborazioni OCPI su dati OCSE (2018); Paesi di\ndestinazione degli italiani iscritti all'AIRE (2019).")
