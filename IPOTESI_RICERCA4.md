# Ricerca 4: la curva del VIX anticipa le rotture del premio sull'S&P 500?

Scritto il 18/12/2026, **prima** di scaricare il VIX3M e di fare l'analisi. Le regole qui sotto vanno
applicate così come sono.

## Cosa sappiamo già (per trasparenza)

- **Ricerca 3:** sull'S&P 500 (01/2017 – 10/2026, 118 mesi) il premio medio VIX − RV futura è +3,5
  punti; la RV futura supera il VIX nel 16% dei mesi; i mesi peggiori sono 02/2020 (−54), 03/2025
  (−25), 01/2018 (−13). Con VIX basso le rotture sono il 15%, con VIX alto il 21%: il **livello** del
  VIX distingue poco. La **forma della curva** (VIX contro VIX3M) non è mai stata guardata.
- **Letteratura:** una curva del VIX invertita è nota come segnale di stress; ci si aspetta che vada
  insieme a volatilità realizzata più alta e a premio più basso.

## Dati (FRED)

- **VIX** (`VIXCLS`): volatilità implicita a 30 giorni dell'S&P 500.
- **VIX3M** (`VXVCLS`): volatilità implicita a 3 mesi dell'S&P 500, dal 04/12/2007.
- **S&P 500** (`SP500`): FRED ha l'indice solo dal 19/12/2016.
- **Conferma:** VXN (`VXNCLS`) e indice Nasdaq 100 (`NASDAQ100`), già in `data/fred/`, dal 2001.

## Definizioni

Come nella ricerca 3 (osservazione l'ultimo giorno del mese con tutti i dati, RV sui 21 giorni di
Borsa successivi, `sqrt(media(r²) × 252)`, fine del periodo 30/11/2026), più:

- **Pendenza** = VIX − VIX3M alla stessa data. Positiva = **curva invertita** (paura a breve).
- **Premio S&P 500** = VIX − RV futura dell'S&P 500.
- **Rottura** = mese con premio < 0 (la RV futura supera il VIX).

## Campioni

- **Principale, S&P 500:** mesi con VIX, VIX3M e prezzi S&P 500 (dal 01/2017, circa 118 mesi).
- **Conferma, Nasdaq 100:** stessa pendenza VIX − VIX3M come segnale, ma premio = VXN − RV futura del
  Nasdaq 100 (dal 12/2007, circa 230 mesi). Usa il fatto che i due mercati azionari si muovono quasi
  insieme, e permette di includere il 2008.

## H1: più la curva è invertita, più piccolo è il premio del mese dopo

- Spearman tra pendenza e premio, attesa **negativa**, p da 100.000 permutazioni a una coda.
- **Test principale sull'S&P 500**, α = 0,025 (correzione di Bonferroni per H1 e H2).
- **Conferma** sul Nasdaq 100 con la stessa soglia.
- **Contorno (non decisivo):** regressione `premio = a + c × pendenza + d × VIX`; si riporta c, che dice
  se la pendenza aggiunge qualcosa al livello del VIX (atteso negativo).

## H2: con la curva invertita le rotture sono più frequenti

- Quota di rotture nei mesi con pendenza > 0 meno quota nei mesi con pendenza ≤ 0, attesa
  **positiva**, p da 100.000 permutazioni delle etichette "invertita / normale" a una coda.
- **Test principale sull'S&P 500**, α = 0,025; **conferma** sul Nasdaq 100.
- Se i mesi con curva invertita sono meno di 5, H2 non viene valutata e lo si scrive.

## Descrittivo (nessun test)

- Numero di mesi con curva invertita e quali sono.
- Premio, RV futura e rotture per terzile di pendenza.
- Premio medio nei mesi successivi a una curva invertita.

## Limiti noti

- Le curve invertite sono rare: con circa 118 mesi sull'S&P 500 ci si aspettano pochi casi, quindi H2
  vede solo un effetto grande.
- Un'osservazione al mese: la curva può invertirsi e tornare normale dentro il mese senza essere vista.
- Il campione di conferma usa il premio del Nasdaq con la curva dell'S&P 500: è un'approssimazione.
- Anche un segnale che anticipa le rotture **non** rende sicura la vendita di volatilità: le rotture
  più grandi (02/2020) possono arrivare con la curva ancora normale.
