# Ricerca 3: risultati (18/12/2026)

Regole in `IPOTESI_RICERCA3.md`, compresa la modifica del 18/12 decisa prima dell'analisi.
Script: `python3 analisi/scarica_fred.py` e poi `PYTHONPATH=analisi python3 analisi/ricerca3.py`.
Un'osservazione al mese (ultimo giorno di Borsa), RV sui 21 giorni di Borsa successivi.
Soglia per ogni test: α = 0,05 / 3 = 0,0167.

| mercato | dati | mesi |
|---|---|---|
| Nasdaq 100 | VXN contro indice Nasdaq 100 (FRED) | 309 (02/2001 – 10/2026) |
| S&P 500 | VIX contro indice S&P 500 (FRED, solo dal 12/2016) | 118 (01/2017 – 10/2026) |
| Petrolio | OVX contro WTI spot (FRED) | 232 (05/2007 – 10/2026), 2 esclusi per prezzi ≤ 0 |

## H1 (in media la IV è sopra la RV futura): significativa in 2 mercati su 3

| mercato | premio medio | mediano | p | mesi con RV > IV |
|---|---|---|---|---|
| Nasdaq 100 | **+2,5** | +3,7 | < 0,0001 | 26% |
| S&P 500 | **+3,5** | +4,5 | < 0,0001 | 16% |
| Petrolio | +2,2 | +5,0 | 0,018 (sopra la soglia di 0,0167) | 31% |

Sulle azioni il premio è netto, come dice la letteratura. Sul petrolio c'è ma per poco non supera la
soglia: febbraio 2020 da solo vale −170 punti.

## H2 (la IV prevede la RV futura meglio della RV passata): significativa in 1 mercato su 3

| mercato | errore con IV | errore con RV passata | p |
|---|---|---|---|
| Nasdaq 100 | **0,108** | 0,141 | 0,0003 |
| S&P 500 | 0,090 | 0,112 | 0,036 |
| Petrolio | 0,107 | 0,129 | 0,037 |

La IV prevede meglio in tutti e tre i mercati (errore più basso del 17–24%), ma con la soglia corretta
il risultato è significativo solo sul Nasdaq, che ha più mesi. Aggiungere la RV passata alla IV non
migliora in nessun mercato.

## H3 (la IV esagera gli scostamenti): NON CONFERMATA

| mercato | b in ln(RV) = a + b × ln(IV) | IC 90% | p(b < 1) | mesi con RV > IV: IV bassa / IV alta |
|---|---|---|---|---|
| Nasdaq 100 | 1,09 | 1,01 – 1,16 | 0,98 | 25% / 26% |
| S&P 500 | 1,10 | 0,92 – 1,29 | 0,81 | 15% / 21% |
| Petrolio | 0,98 | 0,88 – 1,09 | 0,40 | 31% / 30% |

L'osservazione nata dalle crypto (b = 0,78 su BTC: con IV bassa la RV la supera più spesso) **non si
ritrova** su azioni e petrolio: lì b è circa 1 o poco sopra, e la quota di "rotture" è la stessa con
IV bassa e alta. Era con ogni probabilità una caratteristica delle crypto o del caso.

## Descrittivo: confronto tra mercati

| mercato | IV media | premio medio | premio mediano | premio / IV | mesi con RV > IV | mese peggiore |
|---|---|---|---|---|---|---|
| S&P 500 | 18,8 | +3,5 | +4,5 | +20% | 16% | −54 (02/2020) |
| Nasdaq 100 | 24,5 | +2,5 | +3,7 | +11% | 26% | −49 (02/2020) |
| Petrolio | 38,5 | +2,2 | +4,9 | +6% | 31% | −170 (02/2020) |
| BTC | 57,0 | +1,2 | +6,4 | 0% | 40% | −150 (03/2020) |
| ETH | 70,3 | −4,1 | +1,0 | −8% | 48% | −155 (03/2020) |

(BTC ed ETH dalla ricerca 1: osservazione il primo del mese, RV su 30 giorni di calendario.)

- Il premio, in rapporto alla IV, **scende man mano che il mercato è più volatile e più giovane**:
  S&P 500 > Nasdaq > petrolio > BTC > ETH.
- In tutti i mercati il premio mediano è positivo, ma le crisi lo rompono: nel trimestre feb–apr
  2020 il premio medio è stato −9 / −10 punti su Nasdaq e S&P 500 e −170 sul petrolio; nel 2008
  (set–dic) −9,7 sul Nasdaq e −15,3 sul petrolio.
- Il 2022, anno di forti ribassi, **non** ha rotto il premio sulle azioni (+2,2 S&P 500, −0,2 Nasdaq):
  un calo lento e prevedibile è già nella IV; sono i crolli improvvisi a romperlo.

## In breve

- La IV contiene davvero un premio sulle azioni americane, come da letteratura; più piccolo sul
  petrolio, assente in media sulle crypto.
- La IV è il miglior previsore della volatilità futura ovunque, ma con il campione ridotto la
  significatività regge solo sul Nasdaq.
- L'idea "con IV bassa la volatilità viene sottovalutata" vista sulle crypto non si generalizza.
- Nessun risultato è una strategia: il premio esiste perché chi vende volatilità si prende il rischio
  di perdite molto grandi nei crolli.
