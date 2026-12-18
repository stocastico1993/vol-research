# Ricerca 3: volatilità implicita contro volatilità realizzata su azioni, oro, petrolio

Scritto il 18/12/2026, **prima** di scaricare i dati e di fare l'analisi. Le regole qui sotto vanno
applicate così come sono.

## Cosa sappiamo già (per trasparenza)

- **Letteratura:** sull'S&P 500 il premio di volatilità (VIX sopra la volatilità realizzata) è uno dei
  fenomeni più documentati, in media intorno a 3–4 punti. Per H1 sull'S&P 500 ci si aspetta quindi
  un esito positivo.
- **Ricerca 1 (BTC, ETH):** la IV prevede la volatilità realizzata (RV) meglio della RV passata; il
  premio medio non è significativo perché pochi crolli lo azzerano; il coefficiente di ln(IV) è
  sotto 1 (0,78 su BTC), e con IV bassa la RV supera la IV più spesso. Quest'ultima osservazione è
  nata guardando quei dati: **qui viene verificata su dati nuovi** (H3).

## Mercati e dati

| mercato | IV (indice CBOE, serie FRED) | prezzo sottostante |
|---|---|---|
| S&P 500 | VIX (`VIXCLS`) | indice S&P 500 |
| Nasdaq 100 | VXN (`VXNCLS`) | indice Nasdaq 100 |
| Russell 2000 | RVX (`RVXCLS`) | indice Russell 2000 |
| Oro | GVZ (`GVZCLS`) | ETF GLD |
| Petrolio | OVX (`OVXCLS`) | ETF USO |
| Mercati emergenti | VXEEM (`VXEEMCLS`) | ETF EEM |

- **IV:** chiusure giornaliere da FRED (Federal Reserve Bank of St. Louis), dall'inizio di ogni serie.
  Ogni indice misura la volatilità implicita a 30 giorni delle opzioni sul sottostante indicato.
- **Prezzi:** chiusure giornaliere da una fonte pubblica gratuita, scelta **prima di guardare i
  risultati** con questa regola: la prima fonte, nell'ordine FRED, Stooq, che dà lo storico
  completo del sottostante per tutto il periodo della IV. Per gli ETF si usano i prezzi rettificati
  per i dividendi, se disponibili. La fonte usata per ogni mercato viene scritta nei risultati.
- **Fine del periodo:** 30/11/2026 (le ultime osservazioni servono 21 giorni di Borsa dopo).

## Modifica del 18/12/2026, prima di scaricare i prezzi e prima dell'analisi

Decisa solo per la disponibilità dei dati: nessun risultato è stato calcolato o guardato.

- **Stooq** chiede di risolvere una verifica anti-bot in JavaScript: non la si aggira, quindi Stooq
  non si usa. Restano i prezzi di **FRED**.
- **Mercati analizzati (3):**

  | mercato | IV (FRED) | prezzo (FRED) | note |
  |---|---|---|---|
  | Nasdaq 100 | `VXNCLS` (dal 2001) | `NASDAQ100` (indice, dal 1986) | completo |
  | S&P 500 | `VIXCLS` | `SP500` (indice) | FRED ha l'indice solo dal 19/12/2016: si usano solo gli anni da allora |
  | Petrolio | `OVXCLS` (dal 2007) | `DCOILWTICO` (WTI spot) | approssimazione: OVX usa le opzioni dell'ETF USO, che segue i futures |

- **Esclusi** per mancanza di prezzi su FRED: Russell 2000 (RVX), oro (GVZ), mercati emergenti (VXEEM).
- **Soglia minima:** 100 osservazioni mensili invece di 120, perché con i prezzi dal 12/2016
  l'S&P 500 ne ha circa 118. La soglia di 120 era arbitraria; 100 lascia comunque circa 58
  previsioni fuori campione per H2.
- **Prezzi non positivi:** il 20/04/2020 il WTI spot ha chiuso a −37,63 $. Un mese la cui finestra di
  RV futura o passata contiene un prezzo ≤ 0 viene escluso.
- **Giorni mancanti:** FRED segna con "." i giorni senza dato; si usano solo i giorni con il prezzo.
  L'osservazione del mese è l'ultimo giorno del mese con sia la IV sia il prezzo.
- **Soglie con 3 mercati:** α = 0,05 / 3 per H1, H2 e H3a; H3 confermata se H3a è significativa in
  almeno 2 mercati su 3.

## Definizioni

- **Osservazioni:** una al mese, l'ultimo giorno di Borsa del mese t (finestre future non
  sovrapposte, come nella ricerca 1).
- **IV** = chiusura dell'indice di volatilità quel giorno.
- **RV futura** = `100 × sqrt(media(r²) × 252)` sui 21 giorni di Borsa successivi, con
  `r = ln(prezzo_d / prezzo_{d-1})`.
- **RV passata** = la stessa formula sui 21 giorni di Borsa fino a quel giorno compreso.
- **Premio** = IV − RV futura, in punti di volatilità.
- Mercati con meno di 120 osservazioni mensili complete vengono esclusi e indicati nei risultati.

## H1: in media la IV è sopra la RV futura

- Per ogni mercato: media del premio > 0, con p da 100.000 permutazioni di segno a una coda.
- **α = 0,05 / numero di mercati** (correzione di Bonferroni).
- Si riportano anche mediana, % di mesi con RV > IV e i 5 mesi peggiori.

## H2: la IV prevede la RV futura meglio della RV passata

- Come nella ricerca 1: modelli `ln(RV futura) = a + b × ln(X)` con X = IV oppure RV passata;
  previsione fuori campione dal **61° mese** in poi, stimando su tutti i mesi fino a t−2.
- Per ogni mercato: errore medio al quadrato in log più basso con la IV, p da 100.000 permutazioni di
  segno a una coda, **α = 0,05 / numero di mercati**.

## H3: la IV esagera gli scostamenti (verifica dell'osservazione della ricerca 1)

- **H3a:** nella regressione `ln(RV futura) = a + b × ln(IV)` su tutto il campione, **b < 1**.
  Test a una coda con p dalla distribuzione bootstrap di b (10.000 ricampionamenti dei mesi),
  α = 0,05 / numero di mercati.
- **H3b (non decisiva):** la quota di mesi con RV futura > IV è più alta nel terzile di IV bassa che
  nel terzile di IV alta.
- **H3 confermata** se H3a è significativa in almeno la metà dei mercati.

## Descrittivo (nessun test)

- **Confronto tra mercati, crypto comprese:** premio medio e mediano in punti e in rapporto alla IV,
  % di mesi con RV > IV, 5 mesi peggiori. BTC ed ETH dai risultati della ricerca 1 (attenzione:
  quelle osservazioni usano la RV su 30 giorni di calendario e sqrt(365)).
- Premio medio per decennio e nei periodi di crisi (2008, 2020, 2022).

## Limiti noti

- Gli indici di volatilità usano opzioni negoziate a orari un po' diversi dalla chiusura del
  sottostante: piccoli sfasamenti.
- GVZ, OVX e VXEEM sono calcolati sulle opzioni degli ETF, non sulla materia prima o sull'indice.
  USO ha cambiato più volte la composizione (in particolare nel 2020).
- Le finestre mensili non si sovrappongono, ma i mesi vicini non sono del tutto indipendenti
  (la volatilità ha memoria).
- Un premio positivo **non** è una strategia: venderlo significa vendere opzioni, con perdite grandi
  proprio nei mesi in cui il premio si rompe (2008, 2020).
