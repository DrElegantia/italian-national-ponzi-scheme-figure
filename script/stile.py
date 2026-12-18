"""Stile comune dei grafici del libro (pagina 5x8 pollici, area utile 3,37 x 5,75 in).

Uso:
    import sys; sys.path.insert(0, "<cartella script>")
    from stile import nuova_figura, salva, GRIGI
    fig, ax = nuova_figura("Titolo breve")
    ...
    salva(fig, "fig01", fonte="Itinerari Previdenziali, Rapporto n. 13 (2026)")

Regole: verticale, tutte le scritte orizzontali (niente etichette ruotate),
scala di grigi, 300 dpi, testo min 7,5 pt alla dimensione di stampa.
"""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

LARG, ALT = 3.37, 5.6          # pollici, dimensione finale in pagina
OUT = Path(__file__).resolve().parent.parent / "figure"
GRIGI = ["#1a1a1a", "#555555", "#8c8c8c", "#b8b8b8", "#d9d9d9", "#3a3a3a", "#707070"]
TRATTI = ["-", "--", "-.", ":", (0, (5, 1)), (0, (3, 1, 1, 1, 1, 1))]
MARKER = ["o", "s", "^", "D", "v", "x", "P"]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8,
    "axes.titlesize": 9,
    "axes.titleweight": "bold",
    "axes.labelsize": 8,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#dddddd",
    "grid.linewidth": 0.5,
    "axes.edgecolor": "#333333",
    "axes.linewidth": 0.6,
    "figure.dpi": 300,
    "savefig.dpi": 300,
    "axes.formatter.use_locale": False,
})


def it(x, dec=0):
    """Numero in formato italiano: 1.234,5"""
    s = f"{x:,.{dec}f}"
    return s.replace(",", "X").replace(".", ",").replace("X", ".")


def nuova_figura(titolo, nrows=1, ncols=1, **kw):
    fig, ax = plt.subplots(nrows, ncols, figsize=(LARG, ALT), **kw)
    fig.suptitle(titolo, fontsize=9, fontweight="bold", x=0.02, ha="left", y=0.985, wrap=True)
    return fig, ax


def salva(fig, nome, fonte, nota=None):
    testo = "Fonte: " + fonte + ("\n" + nota if nota else "")
    fig.text(0.02, 0.008, testo, fontsize=6.5, color="#444444", ha="left", va="bottom", wrap=True)
    fig.tight_layout(rect=(0, 0.045 + (0.025 if nota else 0), 1, 0.955))
    OUT.mkdir(exist_ok=True)
    p = OUT / f"{nome}.png"
    fig.savefig(p, dpi=300, facecolor="white")
    plt.close(fig)
    return p
