"""Uscite della PA 2025: sostituisce la tabella dell'Introduzione.
Fonte: DPFP 2026 (Doc. CCXLIV n. 2), Tabella 13, consuntivo 2025 ISTAT (dossier Camera-Senato DFP20, p. 51)."""
import sys, os
sys.path.insert(0, os.path.dirname(__file__))
from stile import nuova_figura, salva, GRIGI, it
voci = [("Pensioni", 343, "29,6%"), ("Redditi da lavoro\ndipendente", 203, "17,6%"), ("Consumi intermedi", 186, "16,0%"),
        ("Altre prestazioni\nsociali", 116, "10,0%"), ("Investimenti fissi lordi", 89, "7,7%"), ("Interessi passivi", 87, "7,5%"),
        ("Altre uscite correnti", 87, "7,5%"), ("Contributi agli\ninvestimenti", 39, "3,4%"), ("Altre uscite in\nconto capitale", 9, "0,8%")]
fig, ax = nuova_figura("Uscite delle amministrazioni pubbliche\nnel 2025: 1.158 miliardi di euro")
y = list(range(len(voci)))[::-1]
cols = [GRIGI[0]] + [GRIGI[3]] * (len(voci) - 1)
ax.barh(y, [v[1] for v in voci], color=cols, height=0.62)
for yy, (n, v, p) in zip(y, voci):
    ax.text(v + 6, yy, f"{v} ({p})", va="center", fontsize=7)
ax.set_yticks(y); ax.set_yticklabels([v[0] for v in voci], fontsize=7)
ax.set_xlim(0, 470); ax.set_axisbelow(True); ax.set_xlabel("Miliardi di euro")
ax.grid(axis="y", visible=False)
for s in ("top", "right"): ax.spines[s].set_visible(False)
salva(fig, "fig_spesa_pa", "Documento programmatico di finanza pubblica 2026, Tabella 13 (conto economico della PA, consuntivo 2025)")
