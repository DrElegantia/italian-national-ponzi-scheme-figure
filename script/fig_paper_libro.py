"""Figure 2 e 3 del paper sulla copertura contributiva nello stile del libro (grigi, verticali), con il rendimento
dell'1,5% dopo l'uscita dei coefficienti di legge (il paper usa il caso base a rendimento zero).
fig_cop_g: quota della pensione non coperta per anno di liquidazione, anticipate e vecchiaia.
fig_cop_h: dipendenti privati, pensioni anticipate: tasso di sostituzione di legge e coperto dai contributi.
Dati: con la variabile d'ambiente MODELLO_COPERTURA (cartella del repository del modello sulla copertura
contributiva) le serie si ricalcolano dal modello, come figure.py del paper; senza, si leggono da dati/fig_paper_libro.csv."""
import sys, os, csv
from collections import defaultdict
sys.path.insert(0, os.path.dirname(__file__))
from stile import nuova_figura, salva, GRIGI, it
DATI = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "dati", "fig_paper_libro.csv")
MOD = os.environ.get("MODELLO_COPERTURA")
if MOD:
    # codice in codice/ nel repository del modello, nella radice nella cartella di lavoro
    sys.path.insert(0, os.path.join(MOD, "codice") if os.path.isdir(os.path.join(MOD, "codice")) else MOD); os.chdir(MOD)
    import simulazione_coorti as S, simulazione_autonomi as SA, simulazione_fondi as SF, robustezza_fondi as RF
    import variante_rendimento_pensione as V
    R15 = 0.015   # rendimento dell'1,5% dei coefficienti di legge, come il testo del libro (variante_rendimento_pensione.q_var)

def serie(righe, campo="q"):
    acc = defaultdict(lambda: [0.0, 0.0])
    for r in righe:
        acc[r["decorrenza"]][0] += r[campo] * r["spesa_mld"]; acc[r["decorrenza"]][1] += r["spesa_mld"]
    return {k: v[0] / v[1] for k, v in sorted(acc.items())}

if MOD:
    def v15(righe, sx):
        out_ = []
        for r in righe:
            q = V.q_var(r["q"], r["decorrenza"], r["eta"], sx(r), R15)
            out_.append(dict(r, q=q, ts_coperto=r.get("ts_legge", 0) * (1 - q)))
        return out_
    fondi0 = SF.simula()
    fpld = v15(RF.senza_fondi(S.simula(), RF.quota_fondi_per_decorrenza(fondi0)), lambda r: r["sesso"])
    fondi = v15(fondi0, lambda r: "FONDO:" + r["fondo"])
    aut = v15(SA.simula(), lambda r: "AUT")
    ant = [r for r in fpld if r["canale"] == "Anticipate"]
    def dati_g(canale):
        d = {"Dipendenti privati": serie([r for r in fpld if r["canale"] == canale]),
             "Fondi speciali": serie([r for r in fondi if r["canale"] in (canale, "Anticipate+Vecchiaia")])}
        for g in ("Artigiani", "Commercianti"):
            d[g] = serie([r for r in aut if r["canale"] == canale and r["gestione"] == g])
        return d
    def dati_h():
        return {campo: serie(ant, campo) for campo in ("ts_legge", "ts_coperto")}
else:
    _R = list(csv.DictReader(open(DATI, encoding="utf-8")))
    def _s(fig, canale, nome):
        return {int(r["anno"]): float(r["valore"]) / 100 for r in _R if r["figura"] == fig and r["canale"] == canale and r["serie"] == nome}
    def dati_g(canale):
        return {n: _s("G", canale, n) for n in ("Dipendenti privati", "Fondi speciali", "Artigiani", "Commercianti")}
    def dati_h():
        return {"ts_legge": _s("H", "Anticipate", "Pensione di legge"), "ts_coperto": _s("H", "Anticipate", "Pensione pagata dai contributi")}
FONTE = "elaborazione su dati INPS, ISTAT, AMECO, Eurostat"
out = []

# G: due pannelli, anticipate sopra e vecchiaia sotto
fig, axs = nuova_figura("Quota della pensione non coperta\ndai contributi, per anno\ndi liquidazione", nrows=2, ncols=1, sharex=True)
STILI = {"Dipendenti privati": (GRIGI[2], "-", "o"), "Fondi speciali": (GRIGI[1], "-.", "D"),
         "Artigiani": (GRIGI[0], "-", "s"), "Commercianti": (GRIGI[0], "--", "^")}
for ax, canale, tit in zip(axs, ("Anticipate", "Vecchiaia"), ("Pensioni anticipate", "Pensioni di vecchiaia")):
    dati = dati_g(canale)
    for nome, s in dati.items():
        c, ls, m = STILI[nome]; xs = list(s)
        ax.plot(xs, [s[x] * 100 for x in xs], ls=ls, color=c, lw=1.4, marker=m, ms=2.8, markevery=5, label=nome)
        for x in xs: out.append(["G", canale, nome, x, round(s[x] * 100, 2)])
    ax.set_title(tit, fontsize=8, loc="left", fontweight="bold")
    ax.set_ylim(-20, 100); ax.set_ylabel("Quota non coperta (%)")
    ax.axhline(0, color="#333333", lw=0.6)
    ax.set_xticks([1995, 2005, 2015, 2025])
axs[1].set_xlabel("Anno di liquidazione")
axs[0].legend(loc="upper right", frameon=False, fontsize=6.5, ncol=2, columnspacing=0.8, handlelength=2.2, borderaxespad=0.2)
fig.subplots_adjust(top=0.86, bottom=0.17, hspace=0.25, left=0.17, right=0.97)
salva(fig, "fig_cop_g", FONTE, "Rendimento del montante dell'1,5% oltre l'inflazione; media pesata\nper la spesa 2026. Dipendenti privati: fondi speciali esclusi. Sotto zero:\ni contributi superano la pensione.")

# H: tasso di sostituzione di legge e coperto, dipendenti privati, anticipate
H = dati_h()
fig, ax = nuova_figura("Dipendenti privati, pensioni\nanticipate: pensione di legge\ne pensione pagata dai contributi")
for campo, nome, c, ls, m in (("ts_legge", "Pensione di legge", GRIGI[0], "-", "o"),
                              ("ts_coperto", "Pensione pagata dai contributi", GRIGI[2], "--", "s")):
    s = H[campo]; xs = list(s)
    ax.plot(xs, [s[x] * 100 for x in xs], ls=ls, color=c, lw=1.6, marker=m, ms=3, markevery=5, label=nome)
    ax.annotate(it(s[xs[-1]] * 100) + "%", (xs[-1], s[xs[-1]] * 100), xytext=(3, 0), textcoords="offset points", va="center", fontsize=7)
    for x in xs: out.append(["H", "Anticipate", nome, x, round(s[x] * 100, 2)])
ax.set_ylabel("Percentuale dell'ultima retribuzione"); ax.set_xlabel("Anno di liquidazione")
ax.set_ylim(0, 100); ax.set_xticks([1995, 2005, 2015, 2025])
ax.legend(loc="lower left", frameon=False)
salva(fig, "fig_cop_h", FONTE, "Fondo pensioni lavoratori dipendenti, fondi speciali esclusi;\nmedia pesata per la spesa 2026 di uomini e donne.")

if MOD:
    with open(DATI, "w", newline="") as fh:
        w = csv.writer(fh); w.writerow(["figura", "canale", "serie", "anno", "valore"]); w.writerows(out)
print("ok")
