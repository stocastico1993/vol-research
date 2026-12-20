# Ricerca 8: il trend (momentum) anticipa la direzione e riduce i crolli?

Scritto il 20/12/2026, **prima** dell'analisi. Le regole qui sotto vanno applicate così come sono.

## Perché e cosa sappiamo già

- **Letteratura:** il "time-series momentum" è l'effetto sulla direzione più documentato (oltre 100 anni,
  decine di mercati): un mercato salito negli ultimi 12 mesi tende in media a salire ancora nel mese
  dopo. Il beneficio maggiore riportato è **evitare parte dei crolli lunghi** (2000–2002, 2008, 2022);
  nei mercati senza direzione la regola sbaglia spesso.
- **Lavoro precedente:** nelle ricerche 1–7 i dati di volatilità non hanno anticipato la direzione.
  **Il trend dei prezzi non è mai stato calcolato su questi dati.**
- **Attesa onesta:** effetto medio piccolo, forse non significativo con pochi mercati; meno perdite nei
  crolli lunghi, non necessariamente più guadagno.

## Dati (già nel repo)

| Mercato | Serie | Da |
|---|---|---|
| Nasdaq 100 | FRED `NASDAQ100` | 1986 |
| S&P 500 | FRED `SP500` | 12/2016 |
| Petrolio WTI (spot) | FRED `DCOILWTICO` | 1986 |
| Bitcoin | Bitstamp `data/btc_giornaliero.csv` | 12/2015 |
| Ethereum | Bitstamp `data/eth_giornaliero.csv` | 08/2017 |

- Prezzo all'ultimo giorno disponibile di ogni mese; ultimo mese: novembre 2026. Prezzi ≤ 0 esclusi.
- Rendimenti di prezzo senza dividendi. **Liquidità a rendimento 0** (FRED non raggiungibile oggi per i
  tassi): è un'ipotesi sfavorevole alla regola del trend.

## Definizioni

- **Trend a 12 mesi** al fine mese t: prezzo(t) / prezzo(t−12) − 1. **Positivo** se > 0.
- **Rendimento del mese dopo:** prezzo(t+1) / prezzo(t) − 1.

## H1: il mese dopo un trend positivo rende di più del mese dopo un trend negativo

- Per ogni mercato: D = media del mese dopo con trend positivo − media con trend negativo, divisa per la
  deviazione standard dei rendimenti mensili di quel mercato.
- **Test principale:** media di D sui 5 mercati, attesa **positiva**; p da 20.000 permutazioni delle
  etichette (trend positivo/negativo) **dentro ciascun mercato**, a una coda; α = 0,025.
- Riportato anche per singolo mercato (solo descrittivo, nessuna decisione).
- Un mercato con meno di 6 mesi in uno dei due gruppi è escluso dal test, e lo si scrive.

## H2: la regola del trend riduce la perdita massima

- **Regola:** a ogni fine mese, se il trend a 12 mesi è positivo si tiene il mercato nel mese dopo,
  altrimenti liquidità (rendimento 0). Si parte dal primo mese con 12 mesi di storico.
- **Costo:** a ogni cambio (entrata o uscita) 0,1% per indici e petrolio, 0,5% per le crypto.
- Confronto con **tenere sempre il mercato** nello stesso periodo.
- **H2 confermata** se la perdita massima (dal picco al minimo, su valori di fine mese) della regola è
  più piccola di quella del mercato **in almeno 4 mercati su 5**. Nessun p: è un criterio fissato.

## Descrittivo (nessun test)

- Per ciascun mercato: rendimento annuo composto, perdita massima, % di mesi investiti, numero di cambi,
  per la regola con e senza costi e per il mercato.
- Le stesse misure con trend a 3 e 6 mesi e con la regola "prezzo sopra la media degli ultimi 10 fine
  mese", per vedere se il risultato dipende dalla scelta dei 12 mesi.
- Comportamento nei crolli: 2000–2002 e 2008 (Nasdaq), 2020 e 2022 (tutti i mercati disponibili),
  2014–2016 e 2020 (petrolio), 2018 e 2022 (crypto).

## Limiti noti

- Pochi mercati e molto correlati tra loro (Nasdaq e S&P; BTC ed ETH): l'evidenza è meno forte di
  quanto dica il numero dei mesi.
- Il petrolio è il prezzo spot: con i future i rendimenti reali sono diversi (costo del rinnovo).
- I segnali sono solo mensili: dentro il mese una regola può subire perdite più grandi di quelle viste
  sui fine mese.
- Senza dividendi né interessi sulla liquidità: il confronto è approssimativo.
