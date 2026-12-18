# Ricerca 5: risultati della simulazione (18/12/2026)

Regole in `IPOTESI_RICERCA5.md`, pubblicate prima della simulazione.
Script: `PYTHONPATH=analisi python3 analisi/ricerca5.py`.
Ogni fine mese si vende la volatilità del mese dopo (variance swap: strike IV², liquidazione RV²).
Conto iniziale 100.000 $, vega pari allo 0,25% (prudente) o all'1% (aggressivo) del conto del momento.

## S&P 500 (01/2017 – 10/2026, 118 mesi)

| scenario | conto finale | rendimento annuo | mese peggiore | perdita massima dal picco | recupero |
|---|---|---|---|---|---|
| prudente, senza costi | 166.683 $ | +5,3% | −22,8% (02/2020) | −25,8% | 17 mesi |
| prudente, costo 1 punto | 125.282 $ | +2,3% | −23,1% | −26,6% | 21 mesi |
| aggressivo, senza costi | 146.650 $ | +4,0% | −91,4% (02/2020) | −92,7% | mai |
| aggressivo, costo 1 punto | 42.526 $ | −8,3% | −92,3% | −94,0% | mai |
| **possesso dell'indice** (senza dividendi) | | **+12,6%** | | −24,8% | |

- Mesi in guadagno: 84%. Risultato medio per unità di vega +1,9 punti, mediano +3,8.
- I 3 mesi peggiori (02/2020 −91, 03/2025 −40, 01/2018 −18) si mangiano il 40% di tutto quello
  guadagnato negli altri 115 mesi.

## Nasdaq 100 (02/2001 – 10/2026, 309 mesi, compreso il 2008)

| scenario | conto finale | rendimento annuo | mese peggiore | perdita massima dal picco | recupero |
|---|---|---|---|---|---|
| prudente, senza costi | 250.699 $ | +3,6% | −19,3% | −28,2% (07–10/2008) | 24 mesi |
| prudente, costo 1 punto | 118.010 $ | +0,6% | −19,6% | −30,6% | 45 mesi |
| aggressivo, senza costi | 668.694 $ | +7,7% | −77,3% (02/2020) | −83,5% (09/2007 – 10/2008) | 46 mesi |
| aggressivo, costo 1 punto | 31.523 $ | −4,4% | −78,3% | −86,3% | 110 mesi |
| **possesso dell'indice** (senza dividendi) | | **+10,8%** | | −56,4% | |

- Mesi in guadagno: 74%. I 3 mesi peggiori sono 02/2020 (−77), 08/2008 (−58), 09/2008 (−56).

## Cosa dice la simulazione

1. **Il premio c'è, ma è piccolo rispetto al rischio.** Nella versione prudente si guadagna in circa
   8 mesi su 10, ma il rendimento annuo (+2–5%) è **molto sotto il semplice possesso dell'indice**
   (+11–13%), con perdite massime simili.
2. **Più si spinge, più ci si avvicina alla rovina.** Con vega all'1% del conto un solo mese
   (febbraio 2020) porta via il 77–91% del conto. Sull'S&P 500 il conto non torna più al massimo.
3. **I costi decidono tutto.** Un solo punto di volatilità al mese di spread e commissioni dimezza o
   azzera il guadagno; nella versione aggressiva lo trasforma in perdita.
4. **Il 2008 non è stato il caso peggiore**: è stato il febbraio 2020, un crollo rapidissimo. Proprio
   il tipo di evento che non si vede arrivare (ricerca 4).

## Limiti

Variance swap al posto delle opzioni vere, un'osservazione al mese (nella realtà margini e chiusure
forzate arrivano giorno per giorno), nessun interesse sulla liquidità (che nella realtà renderebbe
qualche punto in più all'anno) e nessuna tassa. Risultati passati, non una previsione.
