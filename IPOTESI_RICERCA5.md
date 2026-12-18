# Ricerca 5: simulazione della vendita di volatilità (S&P 500, Nasdaq 100)

Scritto il 18/12/2026, **prima** di fare la simulazione. È una simulazione descrittiva, non un test:
le regole servono a non poter scegliere parametri, dimensioni o periodi dopo aver visto i risultati.

## Cosa si simula

Ogni fine mese si "vende" la volatilità del mese dopo, come in un **variance swap** (lo strumento su
cui è costruito il VIX):

- **Prezzo di vendita (strike)** = IV² del giorno (VIX² per l'S&P 500, VXN² per il Nasdaq 100).
- **Liquidazione** dopo 21 giorni di Borsa = RV², con la RV calcolata come nelle ricerche 3 e 4.
- **Risultato per unità di vega** = (IV² − RV²) / (2 × IV), in punti di volatilità. Per scostamenti
  piccoli è circa IV − RV (il premio); nei crolli la perdita cresce col quadrato della RV.
- **Costi:** scenario senza costi e scenario con 1 punto di volatilità di costo al mese (strike
  ridotto a (IV − 1)²), per rappresentare spread e commissioni.

## Dimensione delle posizioni (decisa ora, uguale per tutto il periodo)

Conto iniziale di 100.000 $, nessun prelievo, nessuna aggiunta. Ogni mese si vende una vega pari a
una quota fissa del conto **del momento**:

| scenario | vega per punto di volatilità |
|---|---|
| prudente | 0,25% del conto |
| aggressivo | 1% del conto |

Se il conto scende a zero o sotto, la simulazione si ferma (rovina).

## Dati e periodi

- **S&P 500:** VIX e indice S&P 500 da FRED, 01/2017 – 10/2026 (118 mesi, stessi dati delle ricerche
  3 e 4).
- **Nasdaq 100:** VXN e indice Nasdaq 100 da FRED, 02/2001 – 10/2026 (309 mesi), che comprende il 2008.

## Cosa si riporta

Per ogni mercato, scenario di dimensione e scenario di costo:
- rendimento medio mensile e annuo composto, quota di mesi in guadagno;
- mese peggiore e mese migliore;
- **perdita massima dal picco (max drawdown)**, quando è avvenuta e quanti mesi ci sono voluti per
  recuperarla;
- quanto del risultato totale dipende dai 3 mesi peggiori;
- confronto con il semplice possesso dell'indice nello stesso periodo (senza dividendi).

## Limiti noti

- Il variance swap è un'approssimazione: chi vende opzioni vere ha un profilo un po' diverso, margini,
  chiamate di margine e scadenze fisse.
- Nessun interesse sul conto, nessuna tassa.
- Un'osservazione al mese: nella realtà le perdite si vedono giorno per giorno e il broker può
  chiudere le posizioni prima della fine del mese.
- I risultati passati non dicono niente di certo sul futuro, soprattutto per una strategia il cui
  rischio sta in eventi rari.
