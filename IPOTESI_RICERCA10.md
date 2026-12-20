# Ricerca 10: i future perpetui crypto (funding e differenza future-spot) anticipano la direzione?

Scritto il 20/12/2026, **prima** di scaricare i dati. Le regole qui sotto vanno applicate così come sono.

## Perché

- Sui future perpetui crypto chi è "lungo" paga a chi è "corto" un **funding** quando il prezzo del
  future è sopra lo spot (e viceversa). Funding alto e future molto sopra lo spot indicano che molti
  operatori sono **sbilanciati al rialzo, spesso con leva**.
- **Ipotesi (affollamento):** quando tutti sono troppo ottimisti, il mese dopo va peggio (prese di profitto,
  liquidazioni a catena). Alcuni studi trovano questo effetto su orizzonti brevi, altri trovano il contrario
  (funding alto = trend forte che continua). **Non abbiamo mai guardato questi dati.**
- **Attesa onesta:** effetto debole; con circa 85 mesi solo un effetto grande può superare il test.

## Dati

- **Tardis**, file gratuiti del **primo giorno di ogni mese**, tipo `derivative_ticker` (funding, prezzo
  "mark" del future, prezzo indice spot), scaricati con GitHub Actions:
  - **Principale:** Binance Futures `BTCUSDT` (perpetuo, il mercato più grande).
  - **Conferma:** Binance Futures `ETHUSDT`; Deribit `BTC-PERPETUAL`.
- Mesi dal 01/04/2019 al 01/12/2026; i mesi in cui un contratto non esiste ancora vengono saltati.
- **Rendimenti:** chiusure giornaliere Bitstamp già nel repo (`data/btc_giornaliero.csv`,
  `data/eth_giornaliero.csv`).

## Definizioni (per ogni mese m e contratto)

- **B (differenza future-spot):** media sul primo giorno del mese di (prezzo mark / prezzo indice − 1), in %.
- **F (funding):** media sul primo giorno del mese del funding rate riportato da Tardis (su Binance è il
  tasso per 8 ore).
- **Rendimento del mese dopo:** chiusura Bitstamp del primo giorno del mese m → chiusura del primo giorno
  del mese m+1. I segnali usano solo dati fino alla fine del primo giorno: nessun dato futuro.

## Test principali (Binance BTCUSDT)

- **H1:** Spearman tra B e rendimento del mese dopo, atteso **negativo**.
- **H2:** Spearman tra F e rendimento del mese dopo, atteso **negativo**.
- p da 20.000 permutazioni, una coda; α = 0,025 ciascuno (Bonferroni su 2 test).
- **Conferme** (ETHUSDT con rendimenti ETH; Deribit BTC-PERPETUAL con rendimenti BTC): stessa soglia,
  riportate ma non decidono.
- Un contratto con meno di 36 mesi validi non viene valutato, e lo si scrive.
- Una correlazione **positiva** significativa non conferma H1/H2: viene riportata come risultato opposto
  all'ipotesi.

## Descrittivo (nessun test)

- Rendimento medio e quota di mesi positivi del mese dopo per quintile di B e di F.
- Mesi con B nel 10% più alto: elenco con rendimento del mese dopo.
- Correlazione tra B e il rendimento del mese **precedente** (per vedere se il funding segue i rialzi
  già avvenuti).

## Limiti noti

- Un solo giorno al mese: il funding cambia ogni 8 ore e la foto del primo giorno può non essere
  rappresentativa.
- Funding diversi tra Binance e Deribit (regole di calcolo diverse): per questo i test sono separati.
- BTC ed ETH sono molto correlati: la conferma su ETH non è indipendente.
