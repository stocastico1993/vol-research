# Risultati della ricerca 8: trend (momentum) su indici, petrolio e crypto

Regole in `IPOTESI_RICERCA8.md`, pubblicate prima dell'analisi. Script: `analisi/ricerca8.py`.
Eseguito il 20/12/2026; mesi con segnale fino a 10/2026 (rendimento del mese dopo fino a 11/2026).

## H1 – il trend prevede il mese dopo? **NON confermata**

| Mercato | Mesi | Mese dopo trend + | Mese dopo trend − | D (in dev. std) |
|---|---|---|---|---|
| Nasdaq 100 (1987–2026) | 478 | +1,45% | +0,60% | +0,13 |
| S&P 500 (2017–2026) | 107 | +0,90% | +1,95% (solo 16 mesi) | −0,22 |
| Petrolio WTI (1987–2026) | 478 | +0,79% | +0,95% | −0,02 |
| Bitcoin (2016–2026) | 119 | +7,53% | +1,22% | +0,29 |
| Ethereum (2018–2026) | 99 | +5,74% | +3,59% | +0,09 |

Test principale: media D +0,053, p 0,27 (soglia 0,025). Il segno è quello atteso in 3 mercati su 5, ma
l'effetto sul singolo mese è piccolo e non distinguibile dal caso.

## H2 – la regola del trend riduce la perdita massima? **CONFERMATA (5 mercati su 5)**

Regola: dentro se il trend a 12 mesi è positivo, altrimenti liquidità (rendimento 0); con costi.

| Mercato | Regola: rendimento annuo | Regola: perdita max | Mercato: rendimento annuo | Mercato: perdita max | Investito |
|---|---|---|---|---|---|
| Nasdaq 100 | +13,2% | −43% | +13,6% | −81% | 83% |
| S&P 500 | +8,5% | −20% | +12,0% | −25% | 85% |
| Petrolio WTI | +2,2% | −58% | +3,8% | −86% | 56% |
| Bitcoin | +54,7% | −66% | +51,5% | −75% | 70% |
| Ethereum | +20,4% | −55% | +24,0% | −77% | 52% |

## Nei crolli (fine mese di inizio → fine mese di fine)

| Crollo | Regola | Mercato |
|---|---|---|
| Nasdaq 2000–2002 | −43% | −78% |
| Nasdaq 2007–2009 | −20% | −45% |
| Nasdaq 2022 | −20% | −32% |
| S&P 500 2020 (Covid) | **−20%** | **−10%** |
| S&P 500 2022 | −13% | −19% |
| Petrolio 2014–2016 | −8% | −69% |
| Petrolio 2020 | 0% | −63% |
| Bitcoin 2018 | −55% | −73% |
| Bitcoin 2022 | −25% | −71% |
| Ethereum 2022 | −41% | −74% |

Nel crollo rapido del 2020 la regola è uscita a fine marzo, vicino al minimo, e ha perso il rimbalzo di
aprile: con i crolli lampo il trend arriva tardi e può fare peggio del mercato.

## Varianti (descrittivo)

Con trend a 3 o 6 mesi o con "prezzo sopra la media di 10 mesi" il quadro resta simile: perdite massime
quasi sempre più piccole, rendimento di solito un po' più basso del mercato. Eccezioni: S&P 500 con
trend a 6 mesi (perdita max −30% contro −25%) ed Ethereum con media di 10 mesi (−79% contro −77%).

## Conclusione

- Il trend **non prevede la direzione del mese successivo** in modo significativo.
- Come gestione del rischio funziona: nei crolli **lunghi** (2000–2002, 2008, 2022, petrolio 2014–2016)
  ha evitato gran parte delle perdite, con rendimento simile o un po' più basso del mercato. Nei crolli
  **rapidi** (2020) non aiuta e può peggiorare.
- Limiti: pochi mercati e correlati, liquidità a rendimento 0 (con gli interessi la regola andrebbe un
  po' meglio), niente dividendi (che favorirebbero chi resta investito), petrolio spot e non future.
