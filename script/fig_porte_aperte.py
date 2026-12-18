"""Istogrammi INPS "Inps a porte aperte" (2015): differenza tra pensione contributiva e pensione in pagamento.

Dati: dati/fig_porte_aperte.csv (valori riportati sulle barre dei grafici INPS, schede archiviate su Internet Archive).
fig_pa_inpdai: dirigenti industriali ex INPDAI (il grafico INPS).
fig_pa_fondi: confronto tra fondi e categorie (riduzione oltre il 30%, fino al 30%, aumento).
"""
import csv
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from stile import nuova_figura, salva, GRIGI, it

D = Path(__file__).resolve().parent.parent / "dati" / "fig_porte_aperte.csv"
rows = list(csv.DictReader(open(D, encoding="utf-8")))
FONTE = "INPS, Inps a porte aperte (2015), schede archiviate\nsu Internet Archive"


def serie(nome):
    r = [x for x in rows if x["gruppo"] == nome]
    return [(int(x["da"]), int(x["a"]), float(x["quota"])) for x in r]


def etichetta(da, a, aperte):
    if (da, a) == aperte[0]:
        return f"oltre -{it(abs(a))}%" if a < 0 else f"oltre +{it(da)}%"
    if (da, a) == aperte[1]:
        return f"oltre +{it(da)}%"
    s = lambda v: f"{'+' if v > 0 else ''}{it(v)}"
    return f"da {s(da)} a {s(a)}%"


def barre(ax, nome, titolo=None, aperte=((None, None), (None, None)), fs=7, dec=0):
    dati = serie(nome)
    y = list(range(len(dati)))[::-1]
    cols = [GRIGI[0] if a <= 0 else GRIGI[3] for _, a, _ in dati]
    ax.barh(y, [q for _, _, q in dati], color=cols, edgecolor="#333333", linewidth=0.3, height=0.7)
    for yi, (_, _, q) in zip(y, dati):
        ax.text(q + 0.6, yi, f"{it(q, dec)}%", va="center", fontsize=fs - 0.5)
    ax.set_yticks(y, [etichetta(da, a, aperte) for da, a, _ in dati], fontsize=fs)
    ax.grid(axis="y", visible=False)
    ax.tick_params(axis="x", labelsize=fs)
    if titolo:
        ax.set_title(titolo, fontsize=8, loc="left")


# 1. INPDAI
fig, ax = nuova_figura("Dirigenti ex INPDAI: pensioni per differenza\ntra calcolo contributivo e pensione pagata\n(% delle pensioni)")
barre(ax, "INPDAI", fs=7.5)
ax.set_xlim(0, 26)
ax.set_xlabel("% delle pensioni")
salva(fig, "fig_pa_inpdai", fonte=FONTE,
      nota="Pensioni dirette liquidate dal 1985. Barre scure: la pensione\ncontributiva sarebbe più bassa di quella pagata.")

# 2. Confronto tra fondi: tre fasce
import numpy as np
gruppi = [("INPDAI", "Dirigenti ex INPDAI\n(dal 1985)"), ("FFSS", "Ferrovie dello Stato"), ("Telefonici", "Telefonici"),
          ("Trasporti", "Autoferrotranvieri"), ("Volo", "Personale di volo"), ("Commercianti", "Commercianti"),
          ("Docenti", "Docenti universitari\n(2005-2015)"), ("Magistrati", "Magistrati\n(2005-2015)"),
          ("Difesa", "Difesa e sicurezza\n(2010-2015)")]
fasce = []
for g, _ in gruppi:
    d = serie(g)
    oltre30 = sum(q for da, a, q in d if a <= -30)
    meno30 = sum(q for da, a, q in d if a <= 0 and a > -30)
    aum = sum(q for da, a, q in d if da >= 0)
    fasce.append((oltre30, meno30, aum))
fig, ax = nuova_figura("Quante pensioni scenderebbero con il\ncalcolo contributivo (% delle pensioni)")
y = np.arange(len(gruppi))[::-1]
left = np.zeros(len(gruppi))
for k, (nome, col) in enumerate([("riduzione oltre il 30%", GRIGI[0]), ("riduzione fino al 30%", GRIGI[2]), ("aumento", GRIGI[4])]):
    v = np.array([f[k] for f in fasce])
    ax.barh(y, v, left=left, color=col, edgecolor="#333333", linewidth=0.4, height=0.6, label=nome)
    for yi, l, vi in zip(y, left, v):
        if vi >= 6:
            ax.text(l + vi / 2, yi, it(vi), ha="center", va="center", fontsize=6.5, color="white" if k < 2 else "black")
    left += v
ax.set_yticks(y, [t for _, t in gruppi], fontsize=6.5)
ax.set_xlim(0, 100)
ax.grid(axis="y", visible=False)
ax.legend(loc="upper center", bbox_to_anchor=(0.4, -0.06), ncol=1, frameon=False)
salva(fig, "fig_pa_fondi", fonte=FONTE,
      nota="Decorrenze 2000-2014 salvo diversa indicazione (INPDAI dal 1985).\nSomme delle classi degli istogrammi INPS, arrotondate.")

print("ok")
