import sys, csv; sys.path.insert(0, sys.path[0])
from stile import nuova_figura, salva, GRIGI, it
from pathlib import Path
rows = list(csv.DictReader(open(Path(__file__).parent.parent / "dati/fig05.csv")))
comp = [("oneri_pensionistici", "Oneri pensionistici", "#3a3a3a", ""),
        ("mantenimento_salario", "Mantenimento del salario", "#ffffff", "////"),
        ("famiglia", "Sostegno della famiglia", "#9a9a9a", ""),
        ("riduzione_oneri_prev", "Riduzione di oneri previdenziali", "#1a1a1a", ""),
        ("sgravi_agevolazioni", "Sgravi e agevolazioni", "#d0d0d0", ""),
        ("interventi_diversi", "Interventi diversi", "#ffffff", "...."),
        ("rdc_pdc_adi_sfl", "RdC, PdC, AdI e SFL", "#6a6a6a", "")]
anni = [r["anno"] for r in rows]
fig, ax = nuova_figura("Trasferimenti dello Stato alla GIAS\nper componente, miliardi di euro")
left = [0.0] * len(rows)
for key, lab, col, hatch in comp:
    v = [float(r[key]) / 1000 for r in rows]
    ax.barh(anni, v, left=left, color=col, hatch=hatch, edgecolor="#1a1a1a", linewidth=0.3, height=0.72, label=lab)
    left = [a + b for a, b in zip(left, v)]
for y, r in zip(anni, rows):
    ax.text(float(r["totale"]) / 1000 + 2, y, it(float(r["totale"]) / 1000, 1), va="center", fontsize=6.5)
ax.invert_yaxis(); ax.set_xlim(0, 205); ax.margins(y=0.01)
ax.grid(axis="y", visible=False); ax.tick_params(axis="y", length=0)
ax.legend(loc="upper center", bbox_to_anchor=(0.42, -0.06), ncol=1, frameon=False, fontsize=6.8,
          handlelength=1.6, borderaxespad=0)
salva(fig, "fig05", fonte="Itinerari Previdenziali, Rapporto n. 13 (2026), tab. 4.10.",
      nota="Totale a destra della barra.")
