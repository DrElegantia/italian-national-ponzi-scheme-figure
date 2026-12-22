"""Due figure per il paragrafo sul ricalcolo contributivo con soglia di salvaguardia.

fig_ricalcolo_esempi: tre pensioni ipotetiche, prima e dopo la regola (soglia 2.500 euro).
fig_ricalcolo_risparmio: risparmio annuo a regime per soglia e gestione, valori della stima
  del ricalcolo con soglia nel modello sulla copertura contributiva delle pensioni (gli stessi del testo).
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from stile import nuova_figura, salva, GRIGI, it
import numpy as np

# --- Figura 1: esempi ipotetici ---------------------------------------------
S = 2500
casi = [  # (etichetta, pensione attuale, parte coperta dai contributi)
    ("Pensione\nsotto la soglia", 2200, 1700),
    ("Pensione\nsopra la soglia,\ncontributi\nsotto la soglia", 3000, 2300),
    ("Pensione\nsopra la soglia,\ncontributi\nsopra la soglia", 4500, 3600),
]
dopo = [a if a <= S else max(c, S) if c < a else a for _, a, c in casi]

fig, ax = nuova_figura("Come funziona il ricalcolo con soglia\n(esempi, euro lordi al mese, soglia 2.500)")
x = np.arange(len(casi)); w = 0.36
b1 = ax.bar(x - w/2, [a for _, a, _ in casi], w, color=GRIGI[3], edgecolor="#333333", linewidth=0.5, label="Pensione attuale")
b2 = ax.bar(x + w/2, dopo, w, color=GRIGI[0], label="Dopo il ricalcolo")
for xi, (_, a, c) in zip(x, casi):
    ax.plot([xi - w/2 - 0.05, xi - w/2 + w/2 + 0.02], [c, c], color="#000000", lw=1, ls=":")
for bars in (b1, b2):
    for r in bars:
        ax.text(r.get_x() + r.get_width()/2, r.get_height() + 60, it(r.get_height()), ha="center", va="bottom", fontsize=7)
ax.axhline(S, color="#555555", lw=0.8, ls="--")
ax.text(-0.55, S + 60, "soglia", fontsize=7, color="#555555", ha="left", va="bottom")
ax.set_xticks(x, [e for e, _, _ in casi], fontsize=7)
ax.set_ylim(0, 5200)
ax.set_xlim(-0.6, 2.6)
ax.yaxis.set_major_formatter(lambda v, p: it(v))
ax.grid(axis="x", visible=False)
ax.legend(loc="upper left", frameon=False)
salva(fig, "fig_ricalcolo_esempi", fonte="esempi costruiti per illustrare la regola",
      nota="Linea punteggiata: parte della pensione coperta dai contributi\n(rendimento dell'1,5% dei coefficienti di legge).")

# --- Figura 2: risparmio per soglia e gestione ------------------------------
soglie = ["1.530\n(mediana)", "2.500", "3.000", "4.000", "5.000"]
fpld = [10.5, 4.4, 2.4, 0.8, 0.4]
pubb = [11.0, 5.4, 2.8, 1.3, 0.9]
art = [3.1, 0.6, 0.3, 0.0, 0.0]
com = [2.1, 0.7, 0.4, 0.1, 0.0]
tot = [26.7, 11.1, 5.9, 2.3, 1.4]
fig, ax = nuova_figura("Risparmio annuo a regime del ricalcolo\nper soglia di salvaguardia (miliardi di euro)")
x = np.arange(len(soglie)); base = np.zeros(len(soglie))
for serie, nome, col in [(fpld, "Dipendenti privati (FPLD)", GRIGI[0]), (pubb, "Dipendenti pubblici", GRIGI[2]),
                         (art, "Artigiani", GRIGI[3]), (com, "Commercianti", GRIGI[4])]:
    ax.bar(x, serie, 0.6, bottom=base, color=col, edgecolor="#333333", linewidth=0.4, label=nome)
    base += np.array(serie)
for xi, t in zip(x, tot):
    ax.text(xi, t + 0.4, it(t, 1), ha="center", va="bottom", fontsize=7.5, fontweight="bold")
ax.set_xticks(x, soglie)
ax.set_xlabel("Soglia (euro lordi al mese)", labelpad=2)
ax.set_ylim(0, 32)
ax.grid(axis="x", visible=False)
ax.legend(loc="upper right", frameon=False)
salva(fig, "fig_ricalcolo_risparmio",
      fonte="elaborazione su dati INPS (osservatori statistici).",
      nota="Pensioni liquidate dal 1995 (spesa 223 miliardi), esclusi i fondi\nspeciali; soglia applicata alla singola pensione.")
print("ok")
