# Ricerca 12: le posizioni dei grandi operatori sui future S&P 500 (e il VIX) anticipano il mercato?

Scritto il 21/12/2026, **prima** di scaricare i dati delle posizioni. Le regole qui sotto vanno applicate
così come sono.

## Perché e cosa sappiamo già

- **Già testato sull'S&P 500:** livello, picchi e variazioni del VIX (ricerche 6 e 7), curva VIX/VIX3M
  (ricerca 4), premio di varianza dalle opzioni (ricerca 9): nessun segnale di direzione affidabile.
  Dati storici gratuiti su skew e put/call delle opzioni S&P 500 non sono disponibili (sito CBOE protetto
  da anti-bot), quindi le opzioni restano rappresentate dal VIX.
- **Nuovo: i future.** Ogni settimana la CFTC pubblica le posizioni sul future **E-mini S&P 500**
  (rapporto "Traders in Financial Futures", dal 2006) divise per tipo di operatore:
  - **dealer** (banche, market maker),
  - **asset manager** (fondi pensione, fondi comuni: investitori di lungo periodo),
  - **leveraged funds** (hedge fund, CTA: "speculatori").
- **Idee dalla letteratura:** posizioni estreme degli speculatori a volte anticipano inversioni
  (segnale contrario); altri studi trovano che seguono il trend. Il segno non è certo: per questo la
  fase di scoperta è **a due code**.
- **Attesa onesta:** effetto debole o assente.

## Dati

- **Posizioni:** CFTC, portale dati aperti `publicreporting.cftc.gov`, dataset `gpe5-46if` (future,
  Traders in Financial Futures), contratto E-mini S&P 500 (codice 13874A), dal 13/06/2006.
- **Prezzi:** S&P 500 da FRED solo dal 19/12/2016; prima si usa il **Nasdaq 100** (FRED) come
  approssimazione (i due indici si muovono quasi insieme). VIX da FRED.

## Segnali (uno per settimana)

- Per ogni gruppo g ∈ {dealer, asset manager, leveraged funds}: **posizione netta** = (lunghi − corti)
  / open interest totale.
- **Segnale = z-score** della posizione netta rispetto alle **52 settimane precedenti** (media e
  deviazione standard delle 52 settimane prima, settimana corrente esclusa): misura quanto la posizione
  è estrema rispetto all'ultimo anno, togliendo i cambiamenti lenti del mercato.
- **Nessun dato futuro:** il rapporto fotografa il martedì ma esce il venerdì. Il rendimento parte dalla
  chiusura della **prima seduta ≥ data del rapporto + 3 giorni**.

## Orizzonti e osservazioni

- **R1:** rendimento su 5 sedute; **R4:** rendimento su 20 sedute.
- Osservazioni non sovrapposte: tutte le settimane per R1, una ogni 4 per R4.
- Misura: Spearman tra segnale e rendimento, p da 20.000 permutazioni.

## Fase 1 – Scoperta: posizioni E-mini S&P 500 → rendimenti Nasdaq 100, dal 2007 al 16/12/2016

- 3 gruppi × 2 orizzonti = 6 test, **a due code**; passa chi ha p < 0,05 / 6 = 0,0083.
- Il segno trovato fissa la direzione attesa.

## Fase 2 – Verifica: posizioni E-mini S&P 500 → rendimenti **S&P 500**, dal 19/12/2016

- Solo i segnali passati, **a una coda**, α = 0,05 / numero di segnali passati.
- Se nessun segnale passa la fase 1, la ricerca finisce lì e lo si scrive.

## Descrittivo (nessun test)

- Rendimento medio a 4 settimane per quintile di ciascun segnale, nei due periodi.
- Combinazione con il VIX: rendimento a 4 settimane quando gli speculatori sono molto corti (z ≤ −1,5)
  con VIX ≥ 25, e quando sono molto lunghi (z ≥ 1,5) con VIX ≤ 15.
- Correlazione tra posizione netta degli speculatori e rendimento delle 4 settimane **precedenti**
  (seguono il trend?).

## Limiti noti

- Le posizioni sono settimanali e pubblicate con 3 giorni di ritardo.
- Nella scoperta i prezzi sono del Nasdaq 100, non dell'S&P 500.
- Sull'S&P 500 dal 2016 ci sono circa 120 osservazioni a 4 settimane: solo effetti abbastanza grandi
  possono superare la verifica.
