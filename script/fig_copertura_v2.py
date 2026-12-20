"""Figure del capitolo sulla copertura, versione 18/12/2026.
d: quota non coperta per gestione e periodo di liquidazione, rendimento 1,5% (valori del modello sulla copertura contributiva delle pensioni).
e, f: scoperto annuo 1995-2025 con la crescita reale del PIL, prezzi 2025 (dati/scoperto_annuo_crescita_effettiva.csv)."""
import sys, os, csv
sys.path.insert(0, os.path.dirname(__file__))
from stile import nuova_figura, salva, GRIGI, it
import matplotlib.ticker as mt
FONTE = "elaborazione su dati INPS, ISTAT, AMECO, Eurostat"
out = []

# d
per = ["1981-1994", "1995-2001", "2002-2011", "2012-2018", "2019-2025"]
ges = [("Dipendenti\nprivati", [39.5, 21.8, 12.9, 12.7, 4.6]), ("Dipendenti\npubblici", [50.9, 26.1, 18.8, 22.2, 17.4]),
       ("Artigiani", [81.6, 74.6, 62.1, 49.3, 28.5]), ("Commercianti", [77.4, 33.9, 35.4, 32.1, 31.0])]
fig, ax = nuova_figura("Pensioni ancora pagate nel 2026:\nquota non coperta dai contributi,\nper periodo di liquidazione")
w = 0.16; col = [GRIGI[0], GRIGI[5], GRIGI[1], GRIGI[2], GRIGI[3]]
for j, p in enumerate(per):
    xs = [i + (j - 2) * w for i in range(len(ges))]
    ax.bar(xs, [g[1][j] for g in ges], w, color=col[j], label=p, edgecolor="white", linewidth=0.3)
    for (n, v) in ges: out.append(["d", n.replace("\n", " "), p, v[j]])
ax.set_xticks(range(len(ges))); ax.set_xticklabels([g[0] for g in ges])
ax.set_ylabel("Quota della pensione non coperta (%)"); ax.set_ylim(0, 100)
ax.legend(title="Liquidate nel", loc="upper left", frameon=False)
salva(fig, "fig_cop_d", FONTE, "Rendimento del montante dell'1,5% oltre l'inflazione, come nei coefficienti di trasformazione.")

R = [r for r in csv.DictReader(open(os.path.join(os.path.dirname(__file__), "..", "dati", "scoperto_annuo_crescita_effettiva.csv")))]
anni = [int(r["anno"]) for r in R]; fl = [float(r["deflatore a euro 2025"]) for r in R]
def barre(ax, serie):
    base = [0.0] * len(anni)
    for (nome, v), c in serie:
        ax.bar(anni, v, bottom=base, color=c, width=0.75, label=nome, edgecolor="white", linewidth=0.3)
        for a, x in zip(anni, v): out.append([fig_n, nome, a, round(x, 2)])
        base = [b + x for b, x in zip(base, v)]
    ax.set_ylabel("Miliardi di euro all'anno, prezzi 2025"); ax.set_xlabel("Anno"); ax.set_ylim(0, 130); ax.set_yticks(range(0, 101, 20))
    ax.set_xticks([1995, 2000, 2005, 2010, 2015, 2020, 2025])
    ax.yaxis.set_major_formatter(mt.FuncFormatter(lambda x, _: it(x, 0)))
    h, l = ax.get_legend_handles_labels(); ax.legend(h[::-1], l[::-1], loc="upper left", frameon=False)

# e
fig_n = "e"
fig, ax = nuova_figura("Parte delle pensioni non coperta\ndai contributi, per periodo\ndi liquidazione")
v = lambda c: [float(r[c]) * f for r, f in zip(R, fl)]
barre(ax, [(("Liquidate tra il 1981 e il 1994", v("totale decorrenze 1981-1994")), GRIGI[0]),
           (("Liquidate dal 1995", v("totale decorrenze dal 1995")), GRIGI[2]),
           (("Casse dei professionisti e Fondo clero", v("casse e clero (decorrenze non ripartite)")), GRIGI[4])])
salva(fig, "fig_cop_e", FONTE, "Rendimento del montante pari alla crescita reale del PIL; pensioni liquidate dal 1981.")

# f
fig_n = "f"
fig, ax = nuova_figura("Parte delle pensioni non coperta\ndai contributi, per gestione")
g = lambda c: [float(r[c + " euro 2025"]) for r in R]
cinque = ["Dipendenti privati (FPLD e fondi speciali)", "Dipendenti pubblici", "Artigiani", "Commercianti", "Coltivatori diretti"]
altre = [float(r["totale euro 2025"]) - sum(float(r[c + " euro 2025"]) for c in cinque) for r in R]
# Gestione separata e Fondo clero (dentro «Altre gestioni INPS») vanno con le casse; ex IPOST, ex ENPALS e minatori con i dipendenti privati
DET = list(csv.DictReader(open(os.path.join(os.path.dirname(__file__), "..", "dati", "scoperto_annuo_dettaglio_crescita_effettiva.csv"))))
gc = {a: sum(float(x["scoperto_mld_euro_2025"]) for x in DET if int(x["anno"]) == a and x["gestione"] in ("Gestione separata", "Fondo clero")) for a in anni}
priv = [a + b - gc[y] for a, b, y in zip(g("Dipendenti privati (FPLD e fondi speciali)"), g("Altre gestioni INPS"), anni)]  # gruppo dei dipendenti privati
altre = [float(r["totale euro 2025"]) - p_ - sum(float(r[c + " euro 2025"]) for c in cinque[1:]) for r, p_ in zip(R, priv)]
barre(ax, [(("Dipendenti privati", priv), GRIGI[0]),
           (("Dipendenti pubblici", g("Dipendenti pubblici")), GRIGI[5]),
           (("Artigiani", g("Artigiani")), GRIGI[1]), (("Commercianti", g("Commercianti")), GRIGI[2]),
           (("Coltivatori diretti", g("Coltivatori diretti")), GRIGI[3]), (("Gestione separata, Fondo clero e casse", altre), GRIGI[4])])
salva(fig, "fig_cop_f", FONTE, "Dipendenti privati: FPLD, fondi speciali, ex IPOST, ex ENPALS e minatori. Rendimento del montante pari alla crescita reale del PIL; pensioni liquidate dal 1981.")

with open(os.path.join(os.path.dirname(__file__), "..", "dati", "fig_copertura_v2.csv"), "w", newline="") as fh:
    w_ = csv.writer(fh); w_.writerow(["figura", "serie", "x", "valore"]); w_.writerows(out)
tot = {}
for f_, s, a, x in out:
    if f_ in "ef": tot[(f_, a)] = tot.get((f_, a), 0) + x
print({k: round(x, 1) for k, x in tot.items() if k[1] in (1995, 2010, 2025)})
print([round(x, 1) for x, a in zip(altre, anni) if a in (2000, 2025)])
