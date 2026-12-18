# Ricerca 2: forma della curva della volatilità (BTC, ETH)

Scritto il 18/12/2026, **prima** di scaricare i dati e di fare l'analisi. Le regole qui sotto vanno
applicate così come sono.

## Cosa sappiamo già (per trasparenza)

Dalla ricerca 1, sugli stessi 81 primi del mese:
- la IV ATM a 30 giorni prevede la volatilità realizzata (RV) dei 30 giorni dopo molto meglio della RV
  passata;
- il coefficiente di ln(IV) è sotto 1 (0,78 su BTC): con IV bassa la RV tende a superarla, con IV alta a
  restare sotto.

**Pendenza della curva e skew non sono mai stati calcolati né guardati** su questi dati. La domanda
della ricerca 2 è se aggiungono qualcosa alla IV a 30 giorni.

## Dati

- **Fotografia della catena Deribit** alle 01:00 UTC del primo di ogni mese, da 03/2020 a 11/2026,
  dai file gratuiti `options_chain` di Tardis.dev: gli stessi 81 istanti della ricerca 1.
- **Prezzi giornalieri** di Bitstamp già in `data/` (per la RV, con la stessa definizione della ricerca 1).

## Misure (calcolate per ogni primo del mese e per ogni asset)

- **IV ATM per scadenza:** per ogni scadenza, la media delle mark IV di call e put sullo strike più
  vicino al forward della scadenza.
- **IV a 7, 30 e 90 giorni:** interpolazione lineare della **varianza totale** (IV² × tempo) tra le due
  scadenze che comprendono la durata. Se la durata è fuori dalle scadenze disponibili, si usa la
  scadenza più vicina.
- **Pendenza della curva** = IV7 − IV90, in punti di volatilità. Positiva = curva invertita (la
  volatilità a breve costa più di quella a lungo, tipico dei momenti di paura).
- **Skew a 30 giorni** = IV della put con delta più vicino a −0,25 meno IV della call con delta più
  vicino a +0,25, sulla scadenza più vicina a 30 giorni (delta di Deribit). Positivo = le protezioni
  al ribasso costano più delle scommesse al rialzo.
- **RV futura:** come nella ricerca 1, sui 30 giorni che partono alle 00:00 UTC del primo del mese.

## H1: la pendenza della curva aggiunge informazione alla IV a 30 giorni

- **Modelli:** `ln(RV futura) = a + b × ln(IV30)` contro `ln(RV futura) = a + b × ln(IV30) + c × pendenza`.
- **Previsione fuori campione** come nella ricerca 1: dal 25° mese in poi, il mese t usa solo i mesi
  fino a t−2.
- **Test principale (BTC):** errore medio al quadrato in log più basso con la pendenza, con p da
  100.000 permutazioni di segno a una coda, **α = 0,025** (correzione di Bonferroni per i due test
  principali, H1 e H2).
- **Conferma:** stesso test su ETH.
- **Contorno (non decisivo):** segno di c su tutto il campione. Atteso positivo: con curva invertita
  la RV futura è più alta di quanto dice la sola IV30.

## H2: lo skew aggiunge informazione alla IV a 30 giorni

- Come H1, con `skew` al posto della pendenza.
- **Test principale (BTC)** con α = 0,025; **conferma** su ETH.
- **Contorno (non decisivo):** segno del coefficiente su tutto il campione.

## Descrittivo (nessun test)

- Andamento nel tempo di pendenza e skew; quante volte la curva è invertita.
- RV futura e premio (IV30 − RV) nei mesi con curva invertita e nei mesi con curva normale.
- Skew e rendimento dei 30 giorni successivi: **solo descrittivo**, la direzione del prezzo non è
  oggetto di test.

## Limiti noti

- 81 osservazioni, 57 previsioni fuori campione: si vede solo un effetto di dimensione media o grande.
- Un solo istante al mese; IV per scadenza da un solo strike, skew da una sola coppia di opzioni:
  rumore di misura.
- Nel 2020 le scadenze Deribit erano poche: IV7 e IV90 possono essere poco precise.
- Lo scaricamento gratuito di Tardis è limitato (circa 20 richieste, poi blocco per ore): servono
  diversi giorni. I mesi che non si riescono a scaricare vengono esclusi e indicati nei risultati.
