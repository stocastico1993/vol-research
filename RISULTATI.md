# Ricerca 1: risultati (18/12/2026)

Regole in `IPOTESI.md`, pubblicate prima dell'analisi. Script: `python3 analisi/iv_vs_rv.py`.
81 primi del mese per asset (03/2020 – 11/2026). IV ATM a 30 giorni di Deribit alle 01:00 UTC,
confrontata con la volatilità realizzata (RV) dei 30 giorni successivi sulle chiusure di Bitstamp.

## H1 (in media la IV è sopra la RV futura): NON CONFERMATA

| | IV media | RV futura media | premio medio | premio mediano | p | mesi con RV > IV |
|---|---|---|---|---|---|---|
| **BTC** | 57,0 | 55,8 | +1,2 | +6,4 | 0,35 | 32 su 81 (40%) |
| ETH | 70,3 | 74,4 | −4,1 | +1,0 | 0,89 | 39 su 81 (48%) |

- **Nel mese tipico la IV è sopra la RV** (mediana BTC +6,4 punti), ma **pochi mesi di crollo
  cancellano tutto**: marzo 2020 −150 punti su BTC e −155 su ETH, maggio 2021 −51 e −116,
  poi giugno 2022, novembre 2022, febbraio 2026.
- È il profilo di "raccogliere spiccioli davanti a un rullo compressore": guadagni piccoli e
  frequenti, perdite rare ed enormi. In media, su questi 81 mesi, il premio non c'è.

## H2 (la IV prevede la RV futura meglio della RV passata): CONFERMATA

Previsione fuori campione su 57 mesi (03/2022 – 11/2026), errore medio al quadrato in log:

| modello | BTC | ETH |
|---|---|---|
| IV | **0,093** | **0,085** |
| RV passata | 0,142 | 0,134 |
| IV + RV passata | 0,090 | 0,085 |

- La IV riduce l'errore di circa il 35% rispetto alla RV passata (p = 0,0001 su entrambi).
- Aggiungere la RV passata alla IV non serve quasi a niente (BTC −3%, ETH 0%).
- Contorno: ln(RV) = 0,83 + 0,78 × ln(IV) su BTC (0,81 su ETH). Un coefficiente sotto 1 vuol dire che
  la IV esagera un po' gli scostamenti: quando è molto alta la RV tende a restare sotto, quando è
  molto bassa tende a superarla.

## Descrittivo

| terzile di IV | BTC: premio medio | BTC: mesi con RV > IV | ETH: premio medio | ETH: mesi con RV > IV |
|---|---|---|---|---|
| bassa | −1,9 | 59% | −3,4 | 56% |
| media | −3,1 | 37% | −5,4 | 52% |
| alta | +8,4 | 22% | −3,5 | 37% |

- Su BTC il premio c'è quasi solo quando la IV è alta; con IV bassa la RV la supera più spesso che no.
- Per anno (BTC): 2020 −7,8, 2021 +7,6, 2022 +3,2, 2023 +1,6, 2024 +1,8, 2025 +2,4, 2026 −2,4.

## In breve

La IV è **un buon termometro** della volatilità futura, molto meglio del passato recente. **Non è però
sistematicamente "cara"**: il premio esiste nel mese tipico ma i crolli lo azzerano.
