"""Tre fattori della spesa pensionistica: anziani e pensioni per anziano (1951 = 100), pensione media a parte."""
import sys, csv; sys.path.insert(0, sys.path[0])
from stile import GRIGI, it, LARG, ALT, OUT
from pathlib import Path
import matplotlib.pyplot as plt
D = Path(__file__).parent.parent / "dati"

def leggi(nome, col):
    rows = list(csv.DictReader(open(D / f"{nome}.csv")))
    return [int(r["anno"]) for r in rows], [float(r[col]) for r in rows]

xa, ya = leggi("fig_franco_a", "anziani_per_100")
xb, yb = leggi("fig_franco_b", "pensioni_per_100_anziani")
xc, yc = leggi("fig_franco_c", "pensione_media_su_pil_pc")
ia = dict(zip(xa, [v / ya[0] * 100 for v in ya]))
ib = dict(zip(xb, [v / yb[0] * 100 for v in yb]))
NERO, GRIGIO = GRIGI[0], "#8a8a8a"
FS = 6.5

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(LARG, ALT), sharex=True,
                               gridspec_kw={"height_ratios": [2, 1]})
fig.text(0.03, 0.975, "Anziani, pensioni per anziano e pensione media",
         fontsize=8, fontweight="bold", va="top")
fig.text(0.03, 0.950, "Italia, 1951-2014", fontsize=7, color="#555555", va="top")

# pannello superiore
ax1.axhline(100, color="#bbbbbb", lw=0.5, zorder=0)
ax1.plot(list(ib), list(ib.values()), color=NERO, lw=1.4, marker="o", ms=2.8, zorder=3)
ax1.plot(list(ia), list(ia.values()), color=GRIGIO, lw=1.4, marker="s", ms=2.8, zorder=2)
for x in (1971, 1991):
    ax1.annotate(it(ib[x]), (x, ib[x]), textcoords="offset points", xytext=(0, 6), ha="center", fontsize=FS)
    ax1.annotate(it(ia[x]), (x, ia[x]), textcoords="offset points", xytext=(0, -11), ha="center",
                 fontsize=FS, color=GRIGIO)
ax1.annotate(it(ib[2011]), (2011, ib[2011]), textcoords="offset points", xytext=(5, -2), ha="left",
             va="center", fontsize=FS)
ax1.annotate(it(ia[2011]), (2011, ia[2011]), textcoords="offset points", xytext=(5, 0), ha="left",
             va="center", fontsize=FS, color=GRIGIO)
ax1.annotate("100", (1951, 100), textcoords="offset points", xytext=(0, -11), ha="center", fontsize=FS)
ax1.text(1973, 268, "Pensioni ogni 100 anziani", fontsize=FS, fontweight="bold", color=NERO)
ax1.text(1994, 158, "Anziani ogni 100\npersone in età\nda lavoro", fontsize=FS, fontweight="bold",
         color=GRIGIO, va="top")
ax1.set_title("Variazione rispetto al 1951 (1951 = 100)", fontsize=7, loc="left", pad=3)
ax1.set_ylim(75, 285)

# pannello inferiore
ax2.plot(xc, yc, color=NERO, lw=1.4, marker="o", ms=2.8)
for x, v in zip(xc, yc):
    if x == 2011: continue
    off, ha = ((5, 0), "left") if x == 2014 else ((0, 6), "center")
    ax2.annotate(it(v) + "%", (x, v), textcoords="offset points", xytext=off, ha=ha, va="center" if x == 2014 else "baseline", fontsize=FS)
ax2.text(1961, 36, "dati non\ndisponibili", ha="center", va="center", fontsize=6, color="#888888")
ax2.set_title("Pensione media in % del PIL per abitante", fontsize=7, loc="left", pad=3)
ax2.set_ylim(24, 52)

for ax in (ax1, ax2):
    ax.set_yticks([]); ax.spines["left"].set_visible(False); ax.grid(False)
ax2.set_xticks([1951, 1961, 1971, 1981, 1991, 2001, 2011])
ax2.tick_params(axis="x", labelsize=6.5, length=2)
ax1.tick_params(axis="x", length=2)
ax2.set_xlim(1947, 2022)

fig.text(0.03, 0.012,
         "Anziani: persone con 65 anni e più (12,5 ogni 100 persone fra 15 e 64\n"
         "anni nel 1951). Pensioni: tutte quelle pagate (95 ogni 100 anziani\n"
         "nel 1951). Pensione media: ultimo dato 2014 (45%).\n"
         "Fonte: Istat, Serie storiche, tav. 2.2.1 (censimenti), 5.3 e 5.4.",
         fontsize=5.8, color="#555555", va="bottom", linespacing=1.3)
fig.subplots_adjust(left=0.04, right=0.97, top=0.885, bottom=0.15, hspace=0.25)
fig.savefig(OUT / "fig_franco_unico.png", dpi=300, facecolor="white")
