# Riepilogo delle ricerche

Aggiornato al 21/12/2026.

Tutte le ricerche seguono lo stesso metodo: **regole scritte e pubblicate prima di guardare i risultati**,
test statistici con soglie fissate in anticipo e verifica su dati diversi da quelli usati per trovare
l'idea. Ogni ricerca di questo repository ha il suo file `IPOTESI_RICERCAn.md` (regole) e
`RISULTATI_RICERCAn.md` (risultati); la ricerca 1 usa `IPOTESI.md` e `RISULTATI.md`.

## Prima fase: il GEX (progetti chiusi, in altri repository)

| Progetto | Domanda | Risultato |
|---|---|---|
| `spx-0dte-tracker` | Il GEX delle opzioni 0DTE sull'SPX anticipa il movimento della giornata? | ❌ No (19 giorni di verifica, p 0,46). Raccolta fermata quando CBOE ha bloccato i dati. |
| `gex-crypto`, raccolta | Il GEX di BTC ed ETH su Deribit anticipa il prezzo? | ❌ No (38 giorni, correlazione −0,04). |
| `gex-crypto`, studio storico | Il GEX aggiunge qualcosa alla volatilità implicita (81 mesi Tardis)? | ❌ No. |
| `gex-crypto`, cali di BTC | Ci sono pattern nei cali di Bitcoin degli ultimi 10 anni? | Analisi descrittiva in `ANALISI_CALI_BTC.md`. |

## Seconda fase: questo repository (vol-research)

| # | Domanda | Risultato |
|---|---|---|
| **1** | Crypto: la IV prevede la volatilità futura? Le opzioni sono "care"? | ✅ La IV prevede circa il 35% meglio della volatilità passata. ❌ Nessun premio medio: i crolli lo azzerano. |
| **2** | Crypto: forma della curva e skew aggiungono qualcosa alla IV? | ❌ No. La IV a 30 giorni contiene già tutto; lo skew non dice nulla sulla direzione. |
| **3** | Nasdaq, S&P 500, petrolio: c'è un premio di volatilità? | ✅ Sì sull'S&P 500 (+3,5 punti) e sul Nasdaq (+2,5). ❌ Non sul petrolio. |
| **4** | La curva VIX/VIX3M anticipa le "rotture" del premio? | ❌ No. Con la curva invertita le rotture raddoppiano, ma i casi sono troppo pochi e il crollo di solito è già iniziato. |
| **5** | Simulazione: vendere volatilità sull'S&P 500 conviene? | ❌ No. +2–5% all'anno contro il +12,6% dell'indice; a febbraio 2020 una versione aggressiva avrebbe perso il 91%. |
| **6** | Un VIX alto anticipa rendimenti migliori? | ❌ Non nel mese dopo. ✅ Il trimestre dopo un VIX sopra 30 è andato meglio (+13,7% contro +3,4%), ma con circa 8 episodi in 37 anni. |
| **7** | Pattern giornalieri tra VIX e S&P 500 (livello, picchi, divergenze)? | ❌ Nessuno. Il VIX dice quanto si muoverà il mercato, non dove. |
| **8** | Il trend a 12 mesi prevede la direzione? | ❌ Non sul mese dopo. ✅ Riduce la perdita massima in 5 mercati su 5 (Nasdaq −43% contro −81%). |
| **9** | Premio di varianza ed effetto di inizio/fine mese? | ❌ Premio di varianza no. ✅ Inizio/fine mese sì sul Nasdaq (+0,14% al giorno contro +0,04%), ma piccolo e in calo. |
| **10** | Future crypto: funding e differenza future-spot anticipano il mese dopo? | ❌ No. Il funding segue i rialzi già avvenuti. |
| **11** | Combinare i segnali deboli, "alla Renaissance"? | ✅ Sul Nasdaq: rapporto rendimento/rischio da 0,42 a 0,69 e perdita massima dimezzata. ❌ Non significativo su S&P 500 e Bitcoin. |
| **12** | Posizioni dei grandi operatori sui future S&P 500 (dati CFTC) con il VIX? | ❌ Nessun segnale. |

Tra le ricerche c'è stato anche uno studio delle fonti pubbliche su **Jim Simons e Renaissance
Technologies**: il loro vantaggio viene da migliaia di effetti minuscoli sfruttati su orizzonti di
secondi o giorni, con leva, costi quasi nulli e dati che noi non abbiamo.

## Cosa abbiamo imparato

1. **Nessun dato pubblico e gratuito che abbiamo provato prevede la direzione del mercato.** GEX, VIX,
   curva, skew, premio di varianza, funding e posizioni CFTC: tutti negativi.
2. **La volatilità si prevede bene.** La IV e la volatilità recente dicono quanto si muoverà il mercato.
3. **Quello che funziona riguarda il rischio, non la direzione:**
   - ridurre l'esposizione quando la volatilità è alta;
   - uscire quando il trend a 12 mesi è negativo, per evitare i crolli lunghi;
   - insieme, sul Nasdaq: rendimento simile o migliore con circa metà della perdita massima.
4. **Quasi tutti i segnali si sono indeboliti nel tempo**, e molti pattern cambiano segno da un periodo
   all'altro.
5. **Le opzioni sull'S&P 500 sono in media un po' care**, ma vendere volatilità non conviene per il
   rischio di crolli improvvisi.

## Stato attuale

- **Raccolte automatiche:** tutte ferme (`spx-0dte-tracker`, `gex-crypto` e i workflow di questo
  repository, che ora partono solo a mano).
- **Controlli programmati:** nessuno in sospeso.

Questa è ricerca su dati storici, non un consiglio di investimento.
