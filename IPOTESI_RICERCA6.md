# Ricerca 6: un VIX alto anticipa rendimenti più alti delle azioni?

Scritto il 19/12/2026, **prima** dell'analisi. Le regole qui sotto vanno applicate così come sono.

## Cosa sappiamo già (per trasparenza)

- **Letteratura:** ci sono indicazioni che dopo picchi di paura (VIX molto alto) i rendimenti dei mesi
  successivi siano stati in media più alti, perché i picchi arrivano spesso vicino ai minimi; è un
  effetto rumoroso e basato su pochi episodi.
- **Lavoro precedente:** in nessuna analisi i dati di volatilità hanno previsto la direzione del prezzo
  (GEX 0DTE e crypto: correlazione circa 0). Nella ricerca 4, dopo alcune curve VIX invertite il premio
  di volatilità è tornato alto (osservazione non testata). **Il legame tra livello del VIX e
  rendimenti futuri non è mai stato calcolato.**
- **Attesa onesta:** effetto debole o assente.

## Dati (FRED, già in `data/fred/`)

- **Segnale:** VIX (`VIXCLS`), dal 1990.
- **Campione principale:** rendimenti dell'indice **Nasdaq 100** (`NASDAQ100`), dal 1990: è l'unico
  indice azionario con lo storico lungo su FRED e comprende 2000–2002, 2008, 2020, 2022.
- **Conferma:** rendimenti dell'indice **S&P 500** (`SP500`), disponibile su FRED solo dal 12/2016.
- Rendimenti di prezzo, senza dividendi. Fine del periodo: ultimo dato disponibile.

## Definizioni

- Osservazione = ultimo giorno di Borsa del periodo con VIX e prezzo.
- **Rendimento a 1 mese:** dal fine mese t al fine mese t+1 (osservazioni mensili, non sovrapposte).
- **Rendimento a 3 mesi:** dal fine trimestre t al fine trimestre t+1 (osservazioni **trimestrali**,
  non sovrapposte).
- **VIX alto** = VIX ≥ 30 alla data dell'osservazione.

## H1: più alto il VIX, più alto il rendimento del mese dopo

- Spearman tra VIX a fine mese e rendimento del mese dopo, atteso **positivo**, p da 100.000
  permutazioni a una coda.
- **Test principale sul Nasdaq 100**, α = 0,025 (correzione di Bonferroni per H1 e H2).
- **Conferma** sull'S&P 500 con la stessa soglia.

## H2: dopo un trimestre chiuso con VIX ≥ 30 il trimestre successivo rende di più

- Rendimento medio del trimestre dopo una chiusura con VIX ≥ 30 meno quello dopo le altre chiusure,
  atteso **positivo**, p da 100.000 permutazioni delle etichette a una coda.
- **Test principale sul Nasdaq 100**, α = 0,025; **conferma** sull'S&P 500.
- Se i trimestri con VIX ≥ 30 sono meno di 5, H2 non viene valutata e lo si scrive.

## Descrittivo (nessun test)

- Rendimento medio, mediano e quota di periodi positivi per terzile di VIX (1 mese) e per VIX ≥ 30
  (3 mesi).
- Elenco dei trimestri con VIX ≥ 30 e rendimento del trimestre dopo.
- Oscillazione dei rendimenti futuri (deviazione standard) con VIX alto e basso: atteso molto più ampia
  con VIX alto.

## Limiti noti

- I periodi con VIX alto sono pochi e **raggruppati** (2000–2002, 2008–2009, 2020, 2022): gli episodi
  davvero indipendenti sono meno dei trimestri contati.
- Il VIX misura la paura sull'S&P 500, i rendimenti principali sono del Nasdaq 100: i due indici si
  muovono quasi insieme, ma il Nasdaq è più volatile.
- Anche un effetto medio positivo **non** è una strategia: dopo un VIX alto la dispersione dei
  rendimenti è enorme (nel 2008 il mercato ha continuato a scendere per mesi).
