# Figure del libro «Italian National Ponzi Scheme. L'inverno sta arrivando»

Questo repository raccoglie le 43 figure del libro, con il codice Python che le disegna e i dati da cui partono. La fonte di ogni figura è stampata in calce all'immagine; gran parte dei file in `dati/` riporta anche la fonte di ciascun valore (documento e tabella, oppure codice del dataset e data di scarico).

## Struttura

- `figure/`: le immagini PNG come compaiono nel libro (300 dpi, formato verticale per pagina 5x8 pollici) ed `elenco_figure.csv`, la corrispondenza tra numero di figura, file e script.
- `script/`: uno script per figura o per gruppo di figure; `stile.py` fissa formato, caratteri e scala di grigi comuni a tutte.
- `dati/`: le tabelle lette dagli script.

## Come rigenerare le figure

```
pip install -r requirements.txt
cd script
python fig01.py
```

Ogni script scrive il PNG in `figure/`. Con versioni diverse di matplotlib l'immagine può differire di qualche pixel nella resa dei caratteri, non nei valori.

## Simulazioni e dati ricostruiti

Le figure 10, 12, 13, 15-17, 40 e 41 sono simulazioni dell'autore: le ipotesi sono scritte nel testo del libro e nei commenti degli script. Le figure 38 e 39 ridisegnano in scala di grigi gli istogrammi pubblicati dall'INPS nel 2015 nella sezione «Inps a porte aperte» e oggi consultabili su Internet Archive; i valori in `dati/fig_porte_aperte.csv` sono quelli stampati sulle barre dei grafici originali. Le figure 18 e 33-36 riprendono risultati di studi (CeRP, INPS, ISTAT, OCPI) che non pubblicano tabelle complete: i valori sono stati letti sui grafici originali.

## Elenco delle figure

- Figura 1: Uscite delle amministrazioni pubbliche (2025) ([png](figure/fig_spesa_pa.png), [script](script/fig_spesa_pa.py))
- Figura 2: Spesa per pensioni in rapporto al PIL (1960-2070) ([png](figure/fig_spesa_pil.png), [script](script/fig_nuove5.py))
- Figura 3: Anziani, pensioni per anziano e pensione media (1951-2014) ([png](figure/fig_franco_unico.png), [script](script/fig_franco_unico.py))
- Figura 4: Totale trasferimenti dello Stato (2011-2025) ([png](figure/fig01.png), [script](script/fig01.py))
- Figura 5: Serie storica aliquote contributive (1960-2026) ([png](figure/fig02.png), [script](script/fig02.py))
- Figura 6: Indice di dipendenza degli anziani (2002-2026) ([png](figure/fig03.png), [script](script/fig03.py))
- Figura 7: Tasso di fecondità (1999-2025) ([png](figure/fig04.png), [script](script/fig04.py))
- Figura 8: Pensioni per classe di importo e pensionati per classe di reddito ([png](figure/fig_classi_importo.png), [script](script/fig_nuove5.py))
- Figura 9: Evoluzione dei trasferimenti dal Bilancio dello Stato per componente ([png](figure/fig05.png), [script](script/fig05.py))
- Figura 10: Simulazione: andamento dello stipendio ([png](figure/fig_stipendio.png), [script](script/fig_simulazione.py))
- Figura 11: Numero di prestazioni liquidate per anno (2003-2024) ([png](figure/fig07.png), [script](script/fig07.py))
- Figura 12: Simulazione: speranza di vita e anni coperti dal montante ([png](figure/fig_anni_coperti.png), [script](script/fig_simulazione.py))
- Figura 13: Simulazione: tasso di sostituzione ([png](figure/fig_tasso_sost.png), [script](script/fig_simulazione.py))
- Figura 14: Tasso di sostituzione in Europa (2025) ([png](figure/fig10.png), [script](script/fig10.py))
- Figura 15: Pensioni ancora pagate nel 2026: quota non coperta dai contributi ([png](figure/fig_cop_d.png), [script](script/fig_copertura_v2.py))
- Figura 16: Parte delle pensioni non coperta dai contributi, per periodo ([png](figure/fig_cop_e.png), [script](script/fig_copertura_v2.py))
- Figura 17: Parte delle pensioni non coperta dai contributi, per gestione ([png](figure/fig_cop_f.png), [script](script/fig_copertura_v2.py))
- Figura 18: PVR per età di pensionamento ([png](figure/fig_pvr.png), [script](script/fig_ridisegnate.py))
- Figura 19: Reddito medio over 65 rispetto alla popolazione (2023) ([png](figure/fig12.png), [script](script/fig12.py))
- Figura 20: Reddito medio 66-75enni rispetto alla popolazione (2023) ([png](figure/fig13.png), [script](script/fig13.py))
- Figura 21: Pressione fiscale e contributiva (2025) ([png](figure/fig14.png), [script](script/fig14.py))
- Figura 22: Famiglie che arrivano a fine mese con difficoltà (2024) ([png](figure/fig15.png), [script](script/fig15.py))
- Figura 23: Evoluzione del reddito mediano netto (2003-2024) ([png](figure/fig16.png), [script](script/fig16.py))
- Figura 24: Reddito mediano degli over 65 rispetto agli under 65 in Europa ([png](figure/fig_anziani_eu.png), [script](script/fig_anziani_eu.py))
- Figura 25: Iscritti e cancellati per trasferimento di residenza ([png](figure/fig17.png), [script](script/fig17.py))
- Figura 26: Speranza di vita a 61 e a 67 anni (1990-2025) ([png](figure/fig_speranza_vita.png), [script](script/fig_nuove5.py))
- Figura 27: TFP a parità di potere d'acquisto (1954-2023) ([png](figure/fig18.png), [script](script/fig18.py))
- Figura 28: Distribuzione imprese per classe dimensionale (2024) ([png](figure/fig19.png), [script](script/fig19.py))
- Figura 29: Fatturato per addetto per classe dimensionale (2024) ([png](figure/fig20.png), [script](script/fig20.py))
- Figura 30: Produttività e quota occupati (microimprese, 2024) ([png](figure/fig21.png), [script](script/fig21.py))
- Figura 31: Dirigenti e manager per età in Europa (2025) ([png](figure/fig_manager.png), [script](script/fig_nuove5.py))
- Figura 32: Occupazione femminile per macroregione (2025) ([png](figure/fig22.png), [script](script/fig22.py))
- Figura 33a: Impatto della nascita di un figlio sulle settimane retribuite ([png](figure/fig23a.png), [script](script/fig23_24_split.py))
- Figura 33b: Impatto della nascita di un figlio sulla retribuzione settimanale ([png](figure/fig23b.png), [script](script/fig23_24_split.py))
- Figura 34a: Gender pay gap: retribuzione annua ([png](figure/fig24a.png), [script](script/fig23_24_split.py))
- Figura 34b: Gender pay gap: retribuzione giornaliera ([png](figure/fig24b.png), [script](script/fig23_24_split.py))
- Figura 35: Espatri laureati e non laureati ([png](figure/fig_espatri.png), [script](script/fig_ridisegnate.py))
- Figura 36: Quanto guadagna di più un laureato nei paesi dove emigrano gli italiani ([png](figure/fig_premio_laurea.png), [script](script/fig_ridisegnate.py))
- Figura 37: Spesa per la difesa in rapporto al PIL: dati NATO e conti pubblici (2014-2025) ([png](figure/fig_difesa.png), [script](script/fig_nuove5.py))
- Figura 38: Dirigenti ex INPDAI: differenza tra pensione contributiva e pensione pagata (INPS, 2015) ([png](figure/fig_pa_inpdai.png), [script](script/fig_porte_aperte.py))
- Figura 39: Effetto del ricalcolo contributivo per fondo e categoria (INPS, 2015) ([png](figure/fig_pa_fondi.png), [script](script/fig_porte_aperte.py))
- Figura 40: Come funziona il ricalcolo con soglia ([png](figure/fig_ricalcolo_esempi.png), [script](script/fig_ricalcolo_soglia.py))
- Figura 41: Risparmio annuo a regime del ricalcolo per soglia di salvaguardia ([png](figure/fig_ricalcolo_risparmio.png), [script](script/fig_ricalcolo_soglia.py))

## Licenza

Codice: licenza MIT (`LICENSE`). Dati elaborati e immagini: CC BY 4.0 (`LICENSE-DATI.md`). I dati pubblicati da INPS, ISTAT, Eurostat, OCSE, NATO, Itinerari Previdenziali e dagli altri enti restano soggetti alle condizioni d'uso delle rispettive fonti.
