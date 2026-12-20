# Risultati della ricerca 11: combinare trend, volatilità, inizio mese e VIX alto

Regole in `IPOTESI_RICERCA11.md`, pubblicate prima dell'analisi. Script: `analisi/ricerca11.py`.
Eseguito il 20/12/2026. Rendimenti senza dividendi, liquidità a rendimento 0, con costi.

## Test principali – Nasdaq 100, 2000–2026: **entrambi CONFERMATI**

| | Rendimento annuo | Volatilità | Sharpe | Perdita max | Esposizione media |
|---|---|---|---|---|---|
| Tenere sempre l'indice | +8,0% | 27,5% | 0,42 | −81% | 100% |
| **A – regola fissa** | **+10,5%** | 16,5% | **0,69** | −45% | 77% |
| **B – modello stimato fuori campione** | **+9,5%** | 16,4% | **0,64** | −41% | 76% |

- **H2 (A):** differenza di Sharpe +0,27, p 0,007 → confermata (soglia 0,025).
- **H1 (B):** differenza di Sharpe +0,22, p 0,020 → confermata.

### Da dove viene il miglioramento (descrittivo)

| Pezzo | Rendimento annuo | Sharpe | Perdita max |
|---|---|---|---|
| Solo trend | +7,1% | 0,45 | −43% |
| Trend × dimensione | +7,8% | 0,57 | −30% |
| Solo finestra inizio/fine mese | +3,3% | 0,32 | −36% |
| Indice × dimensione (solo volatilità) | +9,6% | 0,60 | −53% |
| A – tutto insieme | +10,5% | 0,69 | −45% |

**La parte più importante è la gestione della volatilità** (ridurre l'esposizione quando il mercato è
agitato): da sola porta lo Sharpe da 0,42 a 0,60. Trend, finestra e VIX alto aggiungono un po'.

Coefficienti del modello B (rendimento giornaliero previsto, in %): positivi e stabili nel tempo per
trend (+0,27 nel 2005 → +0,09 nel 2026), finestra (+0,17 → +0,08) e VIX alto (+0,33/+0,64, ma basato su
pochi episodi). Tutti si sono **ridotti nel tempo**.

## Conferme: **NON confermate** (segno giusto, non significative)

| Mercato | Tenere l'indice: Sharpe / perdita max | A: Sharpe / perdita max | B: Sharpe / perdita max | p (A, B) |
|---|---|---|---|---|
| S&P 500, 12/2017–2026 | 0,67 / −34% | 0,78 / −14% | 0,76 / −14% | 0,33 / 0,37 |
| Bitcoin, 12/2016–2026 | 0,94 / −83% | 0,99 / −58% | – | 0,42 |

Su S&P 500 e Bitcoin lo Sharpe migliora poco e la perdita massima si riduce molto, ma il **rendimento è
più basso** (S&P +8,0% contro +11,6%; Bitcoin +42% contro +50%) e il miglioramento non è distinguibile dal
caso con 9–10 anni di dati.

## Conclusione

- Combinare i segnali deboli **migliora il rapporto rendimento/rischio** sul Nasdaq 2000–2026: più
  rendimento con circa metà della volatilità e della perdita massima.
- Il risultato principale va preso con cautela: i segnali sono stati scelti **dopo averli visti sui dati
  del Nasdaq**, e sui mercati di conferma il vantaggio è molto più piccolo e non significativo.
- Il pezzo più solido è il più semplice: **ridurre l'esposizione quando la volatilità è alta**. È una
  gestione del rischio, non una previsione della direzione.
