# Ricerca 11: combinare i segnali deboli (trend, volatilità, inizio mese) migliora il rapporto rendimento/rischio?

Scritto il 20/12/2026, **prima** dell'analisi. Le regole qui sotto vanno applicate così come sono.

## Perché

- Dalle fonti pubbliche su Renaissance Technologies: nessun segnale forte, ma **molti segnali deboli
  combinati**.
- Nelle ricerche precedenti tre effetti hanno mostrato qualcosa:
  1. **trend a 12 mesi** (ricerca 8): non prevede il mese dopo ma riduce le perdite nei crolli lunghi;
  2. **volatilità**: la volatilità recente e quella implicita prevedono l'ampiezza dei movimenti
     (ricerche 1, 3, 7), quindi si può ridurre l'esposizione quando il mercato è agitato;
  3. **inizio/fine mese** (ricerca 9): confermato sul Nasdaq 100.
  Inoltre un VIX ≥ 30 è stato seguito da trimestri migliori (ricerca 6, pochi episodi).
- **Attenzione:** questi segnali sono stati scelti **guardando gli stessi dati del Nasdaq**. Anche con la
  stima "fuori campione" qui sotto, un risultato positivo sul Nasdaq resta in parte ottimistico. Per
  questo conta molto la conferma su S&P 500 e Bitcoin.
- **Attesa onesta:** miglioramento modesto del rapporto rendimento/rischio, rendimento totale forse più
  basso di tenere sempre l'indice.

## Dati e periodo

- Chiusure giornaliere: Nasdaq 100 (FRED), VIX (FRED), S&P 500 (FRED, dal 12/2016), Bitcoin (Bitstamp).
- **Periodo valutato (principale):** Nasdaq 100 dal 03/01/2000 all'ultimo dato; i dati 1990–1999
  servono solo a stimare il modello B.
- Senza dividendi; liquidità a rendimento 0 (FRED non fornisce i tassi oggi).

## Segnali (noti alla chiusura del giorno t; si applicano al rendimento da t a t+1)

- **Trend:** 1 se il prezzo di t è sopra quello di 252 sedute prima, altrimenti 0.
- **Finestra inizio/fine mese:** 1 se la seduta t+1 è l'ultima del mese o una delle prime 3 del mese
  (calendario noto in anticipo), altrimenti 0. Per Bitcoin: giorni di calendario.
- **VIX alto:** 1 se il VIX a t è ≥ 30 (solo per Nasdaq e S&P 500).
- **Volatilità:** RV21 = volatilità realizzata delle ultime 21 sedute (annualizzata, ×252; per Bitcoin
  ×365). **Fattore di dimensione** = min(1, obiettivo / RV21), con obiettivo = mediana di RV21 di tutti
  i giorni fino a t (nessun dato futuro). Mai leva: esposizione tra 0 e 1.

## Strategie

- **A – regola fissa (nessuna stima):** esposizione = [trend = 1 **oppure** finestra = 1 **oppure**
  VIX alto = 1] × fattore di dimensione.
- **B – modello statistico stimato fuori campione:** a ogni fine mese si stima, con i soli dati
  disponibili fino a quel giorno (dal 1990), una regressione lineare del rendimento del giorno dopo su
  trend, finestra e VIX alto. Nel mese successivo: esposizione = [rendimento previsto > 0] × fattore di
  dimensione.
- **Costo:** 0,05% del valore scambiato a ogni variazione di esposizione (indici); 0,25% per Bitcoin.
- **Confronto:** tenere sempre l'indice.

## Test principali (Nasdaq 100, 2000–oggi)

- **H1:** il rapporto rendimento/rischio (Sharpe giornaliero annualizzato, con costi) della strategia B
  è più alto di quello di tenere sempre l'indice.
- **H2:** lo stesso per la strategia A.
- p da **bootstrap a blocchi** (blocchi di 21 sedute, 10.000 ricampionamenti, stessi giorni per
  strategia e indice): quota dei ricampionamenti in cui la differenza di Sharpe è ≤ 0. Una coda;
  α = 0,025 ciascuno (Bonferroni su 2 test).

## Conferme (stessa soglia, non decidono)

- **S&P 500 dal 12/2017** (dopo 252 sedute di storico): strategia A; strategia B con i coefficienti
  stimati sul Nasdaq fino a ogni fine mese.
- **Bitcoin dal 12/2016:** solo strategia A, senza il segnale VIX alto.

## Descrittivo (nessun test)

- Rendimento annuo composto, volatilità, Sharpe, perdita massima, esposizione media, costi pagati.
- Contributo dei singoli pezzi: solo trend, solo trend × dimensione, solo finestra, tenere l'indice ×
  dimensione.
- Coefficienti del modello B nel tempo.

## Limiti noti

- Segnali scelti dopo averli visti sugli stessi dati (vedi sopra).
- Niente dividendi né interessi: entrambi cambierebbero i numeri (i dividendi favoriscono chi resta
  investito, gli interessi chi sta spesso in liquidità).
- Operazioni alla chiusura dello stesso giorno del segnale: nella realtà serve un piccolo ritardo.
