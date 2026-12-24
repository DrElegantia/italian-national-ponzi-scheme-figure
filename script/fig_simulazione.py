"""Figure 10, 12 e 13: simulazione del lavoratore 1983-2022 (dati/fig_simulazione.csv, calcolo in fig_simulazione_risultati.json)."""
import sys, csv, json; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
import numpy as np
D = Path(__file__).parent.parent / "dati"
rows = list(csv.DictReader(open(D / "fig_simulazione.csv"))); res = json.load(open(D / "fig_simulazione_risultati.json"))
FONTE = "AMECO (HWCDW, HWCMW, UVGD); Itinerari\nPrevidenziali, Rapporto n. 13, tab. A.6; elaborazione dell'autore."

fig, ax = nuova_figura("Simulazione: andamento dello\nstipendio, indice 1983 = 100")
for serie, c, ls, lab in [("economia", GRIGI[0], "-", "Intera economia"), ("manifattura", GRIGI[2], "--", "Industria manifatturiera")]:
    x = [int(r["anno"]) for r in rows if r["serie"] == serie]; y = [float(r["stipendio"]) for r in rows if r["serie"] == serie]
    ax.plot(x, y, color=c, ls=ls, lw=1.8, label=lab)
    ax.annotate(it(y[-1]), (x[-1], y[-1]), textcoords="offset points", xytext=(-4, 5), ha="right", fontsize=7.5)
ax.set_xticks([1983, 1990, 2000, 2010, 2022]); ax.set_ylim(0, 560); ax.set_ylabel("Indice (1983 = 100)")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.08), ncol=1, frameon=False)
salva(fig, "fig_stipendio", fonte="AMECO, retribuzione nominale per dipendente\n(HWCDW, HWCMW); elaborazione dell'autore.")

eta = ["60", "64", "65", "70"]; spe = [25.771, 22.267, 21.411, 17.278]
fig, ax = nuova_figura("Simulazione: speranza di vita\ne anni coperti dal montante\n(pensione = 100% dell'ultimo\nstipendio)")
b = ax.bar(eta, spe, color=GRIGI[3], width=0.6, label="Speranza di vita residua (ISTAT 2025)")
for rect, v in zip(b, spe): ax.text(rect.get_x() + rect.get_width() / 2, v + 0.4, it(v, 1), ha="center", fontsize=7.5)
for serie, c, ls, lab in [("economia", GRIGI[0], "-", "Anni coperti, intera economia"), ("manifattura", GRIGI[0], "--", "Anni coperti, manifattura")]:
    a = res[serie]["anni"]; ax.axhline(a, color=c, ls=ls, lw=1.3, label=f"{lab}: {it(a, 1)}")
ax.set_ylim(0, 30); ax.set_xlabel("Età di pensionamento"); ax.set_ylabel("Anni")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1, frameon=False)
salva(fig, "fig_anni_coperti", fonte=FONTE + "\nSperanza di vita: ISTAT, tavole 2025 (stima).")

fig, ax = nuova_figura("Simulazione: tasso di\nsostituzione sostenibile dal\nmontante, per età di uscita")
x = np.arange(4); w = 0.38
for k, (serie, c, lab) in enumerate([("economia", GRIGI[0], "Intera economia"), ("manifattura", GRIGI[2], "Industria manifatturiera")]):
    v = [res[serie]["ts"][e] * 100 for e in eta]
    bb = ax.bar(x + (k - 0.5) * w, v, w, color=c, label=lab)
    for rect, val in zip(bb, v): ax.text(rect.get_x() + rect.get_width() / 2, val + 1, f"{round(val)}%", ha="center", fontsize=7)
ax.axhline(75.7, color=GRIGI[1], ls=":", lw=1.2); ax.text(-0.45, 77, "Ragioneria: 75,7%", ha="left", fontsize=7)
ax.set_xticks(x); ax.set_xticklabels(eta); ax.set_ylim(0, 100); ax.set_xlabel("Età di pensionamento"); ax.set_ylabel("% dell'ultimo stipendio")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=1, frameon=False)
salva(fig, "fig_tasso_sost", fonte=FONTE + "\nSperanza di vita: ISTAT, tavole 2025 (stima).")
