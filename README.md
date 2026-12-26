# Figure del libro «Italian National Ponzi Scheme. L'inverno sta arrivando»

> **Il libro: [Italian National Ponzi Scheme. L'inverno sta arrivando](https://link.amazon/B0bCuPbQ5)**, di Umberto Bertonelli, su Amazon (link affiliato).
>
> **Sostieni questo lavoro:** [abbonati al canale YouTube EconomiaItalia](https://www.youtube.com/channel/UCq5fU1zDj0KcdWM6wjI0jhA/join) · [fai una donazione con PayPal](https://paypal.me/appuntiUAB) · [iscriviti alla newsletter](https://newsletter.umbertobertonelli.it)

In questo repository trovi le 43 figure del libro (45 immagini in tutto, perché le figure 35 e 36 hanno due pannelli), insieme agli script Python per generarle e ai dati di partenza. Ogni figura riporta la fonte in calce; nella maggior parte dei file in `dati/` è indicata anche la fonte dei singoli valori (documento e tabella, oppure codice del dataset e data di scarico).

## Struttura

- `figure/`: le immagini PNG esattamente come compaiono nel libro (300 dpi, formato verticale per pagina 5x8 pollici) ed `elenco_figure.csv`, che abbina numero di figura, file e script.
- `script/`: uno script per ogni figura o gruppo di figure; `stile.py` definisce formato, font e scala di grigi usati in tutti i grafici.
- `dati/`: le tabelle lette dagli script.

## Come rigenerare le figure

```
pip install -r requirements.txt
cd script
python fig01.py
```

Ogni script salva il PNG in `figure/`. Usando versioni diverse di matplotlib la resa dei caratteri può cambiare di qualche pixel, ma i valori restano identici.

## Simulazioni e dati ricostruiti

Le figure 10, 12, 13, 15-19, 42 e 43 sono simulazioni dell'autore: le ipotesi di partenza sono spiegate nel libro e commentate negli script. Le figure 40 e 41 riproducono in scala di grigi gli istogrammi pubblicati dall'INPS nel 2015 nella sezione «Inps a porte aperte», oggi recuperabili su Internet Archive; i valori in `dati/fig_porte_aperte.csv` sono quelli riportati sulle barre dei grafici originali. Le figure 20 e 35-38 riprendono invece risultati di studi (CeRP, INPS, ISTAT, OCPI) privi di tabelle complete: in questi casi i valori sono stati ricavati leggendoli direttamente dai grafici originali.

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
- Figura 15: Dipendenti privati, pensioni anticipate: pensione di legge e pensione pagata dai contributi ([png](figure/fig_cop_h.png), [script](script/fig_paper_libro.py))
- Figura 16: Pensioni ancora pagate nel 2026: quota non coperta dai contributi ([png](figure/fig_cop_d.png), [script](script/fig_copertura_v2.py))
- Figura 17: Quota della pensione non coperta dai contributi, per gestione e anno di liquidazione ([png](figure/fig_cop_g.png), [script](script/fig_paper_libro.py))
- Figura 18: Parte delle pensioni non coperta dai contributi, per periodo ([png](figure/fig_cop_e.png), [script](script/fig_copertura_v2.py))
- Figura 19: Parte delle pensioni non coperta dai contributi, per gestione ([png](figure/fig_cop_f.png), [script](script/fig_copertura_v2.py))
- Figura 20: PVR per età di pensionamento ([png](figure/fig_pvr.png), [script](script/fig_ridisegnate.py))
- Figura 21: Reddito medio over 65 rispetto alla popolazione (2023) ([png](figure/fig12.png), [script](script/fig12.py))
- Figura 22: Reddito medio 66-75enni rispetto alla popolazione (2023) ([png](figure/fig13.png), [script](script/fig13.py))
- Figura 23: Pressione fiscale e contributiva (2025) ([png](figure/fig14.png), [script](script/fig14.py))
- Figura 24: Famiglie che arrivano a fine mese con difficoltà (2024) ([png](figure/fig15.png), [script](script/fig15.py))
- Figura 25: Evoluzione del reddito mediano netto (2003-2024) ([png](figure/fig16.png), [script](script/fig16.py))
- Figura 26: Reddito mediano degli over 65 rispetto agli under 65 in Europa ([png](figure/fig_anziani_eu.png), [script](script/fig_anziani_eu.py))
- Figura 27: Iscritti e cancellati per trasferimento di residenza ([png](figure/fig17.png), [script](script/fig17.py))
- Figura 28: Speranza di vita a 61 e a 67 anni (1990-2025) ([png](figure/fig_speranza_vita.png), [script](script/fig_nuove5.py))
- Figura 29: TFP a parità di potere d'acquisto (1954-2023) ([png](figure/fig18.png), [script](script/fig18.py))
- Figura 30: Distribuzione imprese per classe dimensionale (2024) ([png](figure/fig19.png), [script](script/fig19.py))
- Figura 31: Fatturato per addetto per classe dimensionale (2024) ([png](figure/fig20.png), [script](script/fig20.py))
- Figura 32: Produttività e quota occupati (microimprese, 2024) ([png](figure/fig21.png), [script](script/fig21.py))
- Figura 33: Dirigenti e manager per età in Europa (2025) ([png](figure/fig_manager.png), [script](script/fig_nuove5.py))
- Figura 34: Occupazione femminile per macroregione (2025) ([png](figure/fig22.png), [script](script/fig22.py))
- Figura 35a: Impatto della nascita di un figlio sulle settimane retribuite ([png](figure/fig23a.png), [script](script/fig23_24_split.py))
- Figura 35b: Impatto della nascita di un figlio sulla retribuzione settimanale ([png](figure/fig23b.png), [script](script/fig23_24_split.py))
- Figura 36a: Gender pay gap: retribuzione annua ([png](figure/fig24a.png), [script](script/fig23_24_split.py))
- Figura 36b: Gender pay gap: retribuzione giornaliera ([png](figure/fig24b.png), [script](script/fig23_24_split.py))
- Figura 37: Espatri laureati e non laureati ([png](figure/fig_espatri.png), [script](script/fig_ridisegnate.py))
- Figura 38: Quanto guadagna di più un laureato nei paesi dove emigrano gli italiani ([png](figure/fig_premio_laurea.png), [script](script/fig_ridisegnate.py))
- Figura 39: Spesa per la difesa in rapporto al PIL: dati NATO e conti pubblici (2014-2025) ([png](figure/fig_difesa.png), [script](script/fig_nuove5.py))
- Figura 40: Dirigenti ex INPDAI: differenza tra pensione contributiva e pensione pagata (INPS, 2015) ([png](figure/fig_pa_inpdai.png), [script](script/fig_porte_aperte.py))
- Figura 41: Effetto del ricalcolo contributivo per fondo e categoria (INPS, 2015) ([png](figure/fig_pa_fondi.png), [script](script/fig_porte_aperte.py))
- Figura 42: Come funziona il ricalcolo con soglia ([png](figure/fig_ricalcolo_esempi.png), [script](script/fig_ricalcolo_soglia.py))
- Figura 43: Risparmio annuo a regime del ricalcolo per soglia di salvaguardia ([png](figure/fig_ricalcolo_risparmio.png), [script](script/fig_ricalcolo_soglia.py))

## Licenza

Codice: licenza MIT (`LICENSE`). Dati elaborati e immagini: CC BY 4.0 (`LICENSE-DATI.md`). I dati pubblicati da INPS, ISTAT, Eurostat, OCSE, NATO, Itinerari Previdenziali e dagli altri enti restano soggetti ai termini d'uso delle rispettive fonti.
