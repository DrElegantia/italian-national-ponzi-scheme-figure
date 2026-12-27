"""Cinque figure aggiunte il 17/11/2026: spesa/PIL, classi di importo, speranza di vita, difesa, manager."""
import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, TRATTI, MARKER, it
from pathlib import Path
from matplotlib.ticker import FuncFormatter
D = Path(__file__).parent.parent / "dati"
rd = lambda n: list(csv.DictReader(open(D / n)))
pct = FuncFormatter(lambda v, _: it(v, 0) + "%")

# 1. Spesa pensionistica / PIL
r = rd("fig_spesa_pil.csv")
st = [(int(x["anno"]), float(x["spesa_pct_pil"])) for x in r if x["tipo"] == "storico"]
pr = [(2025, 15.2)] + [(int(x["anno"]), float(x["spesa_pct_pil"])) for x in r if x["tipo"] == "previsione"]
fig, ax = nuova_figura("Spesa per pensioni in rapporto\nal PIL, 1960-2070 (%)")
ax.plot(*zip(*st), color=GRIGI[0], marker="o", markersize=2.8, linewidth=1.6, label="Dati osservati")
ax.plot(*zip(*pr), color=GRIGI[1], linestyle="--", marker="s", markersize=2.2, linewidth=1.1, label="Previsione RGS")
for a, v in st + [(2041, 17.1), (2070, 14.0)]:
    if a in (1960, 1970, 1980, 1992, 2025, 2041, 2070):
        dy = -1.4 if a == 2025 else 0.7
        ax.text(a + (2 if a == 2025 else 0), v + dy, it(v, 1), ha="center", fontsize=6.8)
ax.set_xlim(1955, 2075); ax.set_ylim(0, 20); ax.set_xticks(range(1960, 2071, 20)); ax.set_yticks(range(0, 21, 4))
ax.yaxis.set_major_formatter(pct)
ax.legend(loc="lower right", frameon=False, handlelength=2.6)
salva(fig, "fig_spesa_pil", fonte="1960-1992: D. Franco (2002), p. 216; 2015-2070: Ragioneria\ngenerale dello Stato, Rapporto n. 27 (2026), Tabella D e Sintesi.",
      nota="Tra il 1992 e il 2015 la linea unisce i due punti noti. Le due fonti\nusano definizioni di spesa non identiche.")

# 2. Pensioni e pensionati per classe
r = rd("fig_classi_importo.csv")
tot = r[-1]; body = r[:-1]
P = [int(x["pensioni"]) for x in body[:-1]]; Q = [int(x["pensionati"]) for x in body[:-1]]
P.append(int(tot["pensioni"]) - sum(P)); Q.append(int(tot["pensionati"]) - sum(Q))
lab = ["Fino a 1 volta\nil minimo", "Da 1 a 2", "Da 2 a 3", "Da 3 a 4", "Da 4 a 5", "Oltre 5 volte"]
fig, ax = nuova_figura("Pensioni per importo e pensionati per\nreddito pensionistico, 2024 (milioni)")
import numpy as np
y = np.arange(len(lab))[::-1]; h = 0.38
ax.barh(y + h / 2, [p / 1e6 for p in P], h, color=GRIGI[3], edgecolor=GRIGI[0], linewidth=0.4, label="Prestazioni (importo del singolo assegno)")
ax.barh(y - h / 2, [q / 1e6 for q in Q], h, color=GRIGI[0], label="Pensionati (somma dei loro assegni)")
for yy, p, q in zip(y, P, Q):
    ax.text(p / 1e6 + 0.1, yy + h / 2, it(p / 1e6, 2), va="center", fontsize=6.8)
    ax.text(q / 1e6 + 0.1, yy - h / 2, it(q / 1e6, 2), va="center", fontsize=6.8)
ax.set_yticks(y); ax.set_yticklabels(lab); ax.set_xlim(0, 9.2)
ax.set_xlabel("Classi in multipli del trattamento minimo\n(598,61 euro lordi al mese)", fontsize=7)
ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.legend(loc="lower center", bbox_to_anchor=(0.4, 1.0), frameon=False, fontsize=6.8)
salva(fig, "fig_classi_importo", fonte="Itinerari Previdenziali, Rapporto n. 13 (2026), tabelle 5.4\ne 5.5, su dati INPS, Casellario centrale dei pensionati 2024.",
      nota="Importi mensili lordi (importo annuo diviso 13).")

# 3. Speranza di vita a 61 e 67 anni
r = rd("fig_speranza_vita.csv")
a = [int(x["anno"]) for x in r]
fig, ax = nuova_figura("Speranza di vita a 61 e a 67 anni,\nItalia, 1990-2025 (anni)")
for i, (k, l) in enumerate([("ev61", "A 61 anni"), ("ev67", "A 67 anni")]):
    v = [float(x[k]) for x in r]
    ax.plot(a, v, color=GRIGI[i], linestyle=TRATTI[i], marker=MARKER[i], markersize=2.2, linewidth=1.4, label=l)
    for yr in (1990, 2019, 2020, 2021, 2025):
        vv = v[a.index(yr)]
        off = {1990: (0, 0.45), 2019: (-1.2, 0.4), 2020: (0, -0.75), 2021: (1.4, -0.55), 2025: (0, 0.4)}[yr]
        ax.text(yr + off[0], vv + off[1], it(vv, 1), ha="center", fontsize=6.6)
ax.axvspan(2019.5, 2021.5, color="#eeeeee", zorder=0)
ax.text(2020.5, 26.6, "Pandemia", ha="center", fontsize=6.8, color="#444444")
ax.set_xlim(1988, 2027); ax.set_ylim(14, 27.2); ax.set_xticks(range(1990, 2026, 5))
ax.legend(loc="lower right", frameon=False)
salva(fig, "fig_speranza_vita", fonte="ISTAT, Tavole di mortalità, dataflow 26_295 (aggiornamento\n31/03/2026), maschi e femmine.", nota="Il dato 2025 è una stima.")

# 4. Difesa: NATO vs COFOG
r = rd("fig_difesa.csv")
a = [int(x["anno"]) for x in r]; nato = [float(x["nato_pct_pil"]) for x in r]
ac = [int(x["anno"]) for x in r if x["cofog_mio_eur"]]
cof = [100 * float(x["cofog_mio_eur"]) / float(x["pil_mio_eur"]) for x in r if x["cofog_mio_eur"]]
fig, ax = nuova_figura("Spesa per la difesa in rapporto al PIL:\ndati NATO e conti pubblici (COFOG), %")
ax.plot(a, nato, color=GRIGI[0], marker="o", markersize=2.6, linewidth=1.6, label="Cifre comunicate alla NATO")
ax.plot(ac, cof, color=GRIGI[2], linestyle="--", marker="s", markersize=2.4, linewidth=1.3, label="Conti pubblici, funzione Difesa")
for yr, v, dy in [(2014, nato[0], 0.07), (2019, nato[5], -0.1), (2020, nato[6], 0.06), (2024, nato[10], -0.1), (2025, nato[11], 0.06)]:
    ax.text(yr, v + dy, it(v, 2), ha="center", fontsize=6.6)
for yr in (2014, 2019, 2024):
    v = cof[ac.index(yr)]; ax.text(yr, v + 0.06, it(v, 2), ha="center", fontsize=6.6, color="#555555")
ax.set_xlim(2013.3, 2025.7); ax.set_ylim(0.8, 2.2); ax.set_xticks(range(2014, 2026, 2))
ax.yaxis.set_major_formatter(FuncFormatter(lambda v, _: it(v, 1) + "%"))
ax.legend(loc="upper left", frameon=False)
salva(fig, "fig_difesa", fonte="NATO, Defence Expenditure of NATO Countries (2014-2026),\nluglio 2026, tab. 3 (prezzi 2021); Eurostat, gov_10a_exp (GF02) e nama_10_gdp.",
      nota="Dato NATO 2025 stimato; COFOG 2025 non ancora pubblicato.")

# 5. Manager per età
r = rd("fig_manager.csv")
p = [x["paese"] for x in r][::-1]
u = [100 * float(x["under40_mila"]) / float(x["totale_mila"]) for x in r][::-1]
o = [100 * float(x["over50_mila"]) / float(x["totale_mila"]) for x in r][::-1]
fig, (a1, a2) = nuova_figura("Dirigenti e manager per età, 2025\n(% del totale)", nrows=2)
for ax, vals, tit in [(a1, o, "50 anni e più"), (a2, u, "Meno di 40 anni")]:
    cols = [GRIGI[0] if n == "Italia" else GRIGI[3] for n in p]
    ax.barh(p, vals, color=cols, edgecolor=GRIGI[0], linewidth=0.4, height=0.6)
    for yy, xx in enumerate(vals): ax.text(xx + 0.9, yy, it(xx, 1), va="center", fontsize=7)
    ax.set_title(tit, fontsize=8, loc="left", fontweight="normal")
    ax.set_xlim(0, 65); ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
salva(fig, "fig_manager", fonte="Eurostat, lfsa_egais, ISCO-08 OC1 (dirigenti e manager),\noccupati di 15 anni e più.")
print("ok")
