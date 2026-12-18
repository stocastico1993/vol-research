# Ricerca 1: volatilità implicita contro volatilità realizzata (BTC, ETH)

Scritto il 18/12/2026, **prima** di fare l'analisi. Le regole qui sotto vanno applicate così come sono.

## Cosa sappiamo già (per trasparenza)

Dal lavoro precedente (repository `gex-crypto`) sappiamo già che:
- su dati orari di ottobre–novembre 2026 il DVOL di BTC (circa 37%) era sopra la volatilità realizzata
  (circa 30%);
- negli 81 primi del mese Tardis la IV ATM a 30 giorni è correlata (+0,6) con il movimento orario
  delle 23 ore successive.

I risultati di H1 e H2 sono quindi in parte attesi. Il valore della ricerca sta nel misurare
**quanto** vale il premio, **quanto è stabile** e **quando si rompe**, con regole fissate prima.

## Dati

- **IV:** colonna `iv_atm_30g` di `data/tardis_primi_del_mese.csv`, copiata da
  `gex-crypto/studio/tardis_giornaliero.csv`. È la mark IV Deribit dell'opzione con scadenza più
  vicina a 30 giorni e strike più vicino al forward, alle 01:00 UTC del primo di ogni mese,
  da 03/2020 a 11/2026: 81 osservazioni per BTC ed ETH.
- **Prezzi:** chiusure giornaliere UTC di Bitstamp (API pubblica), in `data/btc_giornaliero.csv`
  e `data/eth_giornaliero.csv`.

## Definizioni

- Rendimento del giorno d: `r_d = ln(close_d / close_{d-1})`.
- **RV futura** al primo del mese t: `sqrt(media(r_d²) × 365)` per d da t a t+29 (30 giorni che
  partono alle 00:00 UTC di t). Annualizzata, in punti percentuali come la IV.
- **RV passata** al primo del mese t: la stessa formula per d da t−30 a t−1.
- **Premio** = IV − RV futura, in punti di volatilità.
- Si escludono le osservazioni senza i 30 giorni di RV futura completi.

## H1: in media la IV è sopra la volatilità realizzata dopo

- **Test principale (BTC):** media del premio > 0, con p da 100.000 permutazioni di segno a una
  coda, α = 0,05. Le finestre di 30 giorni sono quasi non sovrapposte: un'osservazione al mese.
- **Conferma:** stesso test su ETH.
- **Si riportano anche:** mediana del premio, % di mesi con RV futura > IV, i 5 mesi peggiori
  (quando il premio "si rompe").

## H2: la IV prevede la volatilità futura meglio di quella passata

- **Modelli:** `ln(RV futura) = a + b × ln(X)`, con X = IV oppure X = RV passata.
- **Previsione fuori campione:** dal 25° mese in poi, per ogni mese t il modello è stimato solo sui
  mesi fino a t−2, perché la RV futura del mese t−1 non è ancora completa al momento t. Si prevede
  il mese t e si registra l'errore al quadrato in log.
- **Test principale (BTC):** errore medio con IV < errore medio con RV passata, con p da 100.000
  permutazioni di segno sulle differenze a una coda, α = 0,05.
- **Conferma:** stesso test su ETH.
- **Contorno (non decisivo):** modello con IV e RV passata insieme; coefficiente b della IV su
  tutto il campione (b < 1 vuol dire che la IV esagera gli scostamenti).

## Descrittivo (nessun test)

- Premio medio per terzile di IV.
- Andamento del premio negli anni.

## Limiti noti

- Un solo istante al mese (01:00 UTC del primo), un'opzione sola per la IV: rumore di misura.
- La RV usa le chiusure giornaliere: non vede i movimenti dentro la giornata.
- Bitstamp (BTC/USD, ETH/USD) e Deribit (indice) non hanno esattamente lo stesso prezzo.
- Un premio positivo **non** è una strategia: venderlo significa vendere opzioni, con perdite
  grandi proprio nei mesi in cui il premio si rompe.
