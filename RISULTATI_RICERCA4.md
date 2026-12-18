# Ricerca 4: risultati (18/12/2026)

Regole in `IPOTESI_RICERCA4.md`, pubblicate prima di scaricare il VIX3M.
Script: `python3 analisi/scarica_fred.py` e poi `PYTHONPATH=analisi python3 analisi/ricerca4.py`.
Pendenza = VIX − VIX3M a fine mese (positiva = curva invertita). Soglia α = 0,025.

| campione | mesi | mesi con curva invertita |
|---|---|---|
| S&P 500 (principale): premio VIX − RV S&P 500 | 118 (01/2017 – 10/2026) | 10 |
| Nasdaq 100 (conferma): premio VXN − RV Nasdaq 100 | 227 (12/2007 – 10/2026) | 26 |

## H1 (più la curva è invertita, più piccolo è il premio): NON CONFERMATA

| campione | Spearman pendenza / premio | p | contorno: coefficiente della pendenza a parità di VIX |
|---|---|---|---|
| S&P 500 | +0,01 | 0,52 | −2,6 |
| Nasdaq 100 | −0,04 | 0,27 | −2,3 |

## H2 (con la curva invertita le rotture sono più frequenti): NON CONFERMATA

| campione | rotture con curva invertita | rotture con curva normale | p |
|---|---|---|---|
| S&P 500 | 30% (3 su 10) | 15% (16 su 108) | 0,20 |
| Nasdaq 100 | 38% (10 su 26) | 20% (40 su 201) | 0,033 (sopra la soglia di 0,025) |

La direzione è quella attesa: con la curva invertita le rotture sono circa il doppio. Ma i mesi
invertiti sono pochi e la differenza non supera la soglia.

## Descrittivo

- Per terzile di pendenza (S&P 500): con la curva più vicina all'inversione la **RV futura è molto più
  alta** (21,0 contro 12,8), ma anche il VIX lo è già, e il premio scende poco (+2,5 contro +4,5).
  La curva segnala più volatilità in arrivo, ma **il prezzo delle opzioni la incorpora già** in buona
  parte.
- Nel mese dopo una curva invertita il premio medio è stato −2,2 sull'S&P 500 (tutti i mesi +3,5) e
  +0,2 sul Nasdaq 100 (tutti i mesi +2,8).
- Le rotture peggiori e la curva in quel momento (Nasdaq 100): 02/2020 −49 (invertita, +10,3),
  09/2008 −39 (invertita, +6,4), 08/2008 −34 (**normale**, −1,9), 03/2025 −31 (invertita, +0,3),
  07/2011 −23 (invertita, +2,3). 4 rotture grandi su 5 sono arrivate con la curva già invertita.
- Attenzione però: a fine febbraio 2020 e a fine settembre 2008 il crollo **era già cominciato**: la
  curva era invertita perché il mercato stava già scendendo. Più che un preavviso è una conferma.
- Molti mesi invertiti sono stati seguiti da premi alti (10/2020 +20, 09/2011 +17, 10/2009 +13): dopo
  il picco di paura la volatilità realizzata è spesso scesa sotto la IV.

## In breve

La curva invertita va insieme a più volatilità e a più rotture del premio, ma con questi dati
l'effetto non è abbastanza forte e frequente da superare il test. Le inversioni sono rare (circa 1
mese su 10) e spesso arrivano quando il crollo è già in corso.
