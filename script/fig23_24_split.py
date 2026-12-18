"""Figure 23 e 24 sdoppiate: un pannello per pagina. Valori letti dai grafici INPS originali
(misura dei pixel dei marcatori, calibrata sulle etichette degli assi; precisione circa ±0,01 / ±0,1)."""
import sys, csv
sys.path.insert(0, __import__("os").path.dirname(__file__))
from stile import nuova_figura, salva, GRIGI, it
import matplotlib.ticker as mt

per = list(range(-3, 8))
sett = {"Donne": [0.1, 0.8, 0.0, -11.4, -7.5, -3.5, -3.8, -3.0, -1.9, -1.0, 0.1],
        "Uomini": [-1.5, -0.7, 0.0, 0.8, 1.6, 2.4, 3.2, 4.0, 4.8, 5.5, 6.4]}
retr = {"Donne": [-0.03, 0.00, 0.00, -0.27, -0.09, 0.00, 0.01, 0.03, 0.06, 0.09, 0.12],
        "Uomini": [-0.06, -0.03, 0.00, 0.02, 0.04, 0.07, 0.09, 0.11, 0.13, 0.15, 0.18]}
dec = list(range(1, 11))
annua = {"Non condizionato": [0.02, -0.35, -0.13, -0.22, -0.14, -0.20, -0.20, -0.08, 0.45, 0.97],
         "Condizionato": [0.05, -0.03, -0.03, -0.19, -0.13, -0.20, -0.20, -0.08, 0.34, 0.62]}
giorn = {"Non condizionato": [-0.07, -0.29, -0.19, -0.17, -0.13, -0.25, -0.16, -0.04, 0.49, 0.95],
         "Condizionato": [0.06, 0.02, -0.13, -0.13, -0.15, -0.23, -0.17, -0.06, 0.35, 0.61]}

FONTE = "INPS; valori letti dal grafico originale"
def figli(nome, titolo, ylab, dati, dec_y):
    fig, ax = nuova_figura(titolo)
    for (k, v), c, m, ls in zip(dati.items(), [GRIGI[1], GRIGI[0]], ["o", "D"], ["--", "-"]):
        ax.plot(per, v, ls, color=c, marker=m, ms=4, lw=1.4, label=k)
    ax.axvline(-1, color="#444444", ls=":", lw=0.9)
    ax.axhline(0, color="#999999", lw=0.6)
    ax.set_xlabel("Periodi rispetto alla nascita del figlio")
    ax.set_ylabel(ylab)
    ax.set_xticks(per)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: it(x, dec_y)))
    ax.legend(loc="lower right", frameon=False)
    salva(fig, nome, FONTE)

def decili(nome, titolo, dati):
    fig, ax = nuova_figura(titolo)
    for (k, v), c, m in zip(dati.items(), [GRIGI[3], GRIGI[0]], ["o", "o"]):
        ax.plot(dec, v, "-", color=c, marker=m, ms=4, lw=1.6, label=k,
                markerfacecolor="white" if k.startswith("Non") else c)
    ax.axhline(0, color="#999999", lw=0.6)
    ax.set_xlabel("Decile della distribuzione delle retribuzioni")
    ax.set_ylabel("Probabilità uomo meno probabilità donna")
    ax.set_xticks(dec)
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: it(x, 1)))
    ax.legend(loc="upper left", frameon=False)
    salva(fig, nome, FONTE)

figli("fig23a", "Nascita di un figlio:\nsettimane retribuite", "Variazione delle settimane retribuite", sett, 1)
figli("fig23b", "Nascita di un figlio:\nretribuzione settimanale", "Variazione della retribuzione settimanale", retr, 2)
decili("fig24a", "Uomini e donne per decile:\nretribuzione annua", annua)
decili("fig24b", "Uomini e donne per decile:\nretribuzione giornaliera", giorn)

with open(__import__("os").path.join(__import__("os").path.dirname(__file__), "..", "dati", "fig23_24_split.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["figura", "serie", "x", "valore"])
    for fig_, d, xs in [("23a", sett, per), ("23b", retr, per), ("24a", annua, dec), ("24b", giorn, dec)]:
        for k, v in d.items():
            for x, y in zip(xs, v): w.writerow([fig_, k, x, y])
