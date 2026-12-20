# Risultati della ricerca 9: premio di varianza ed effetto inizio/fine mese

Regole in `IPOTESI_RICERCA9.md`, pubblicate prima dell'analisi. Script: `analisi/ricerca9.py`.
Eseguito il 20/12/2026 sui dati FRED fino al 17/12/2026 e Bitstamp fino al 18/12/2026.
Soglia per ciascun test principale: 0,0167.

## M1 – Il premio di varianza anticipa i rendimenti? **NON confermata**

| Campione | Mese dopo: rho (p) | Trimestre dopo: rho (p) |
|---|---|---|
| Nasdaq 100 con VXN, 2001–2026 (principale) | +0,073 (0,097) | +0,045 (0,33) |
| S&P 500 con VIX, 2017–2026 (conferma) | −0,005 (0,52) | +0,122 (0,23) |

Segno quasi sempre positivo, come nella letteratura, ma troppo debole per essere distinto dal caso. Per
quintili non c'è una progressione regolare (per esempio sul Nasdaq il quintile centrale rende più del
più alto).

## M2 – Inizio/fine mese rende di più? **CONFERMATA sul Nasdaq 100**

| Campione | Finestra (4 sedute) | Altri giorni | Differenza | p | Mesi con d > 0 |
|---|---|---|---|---|---|
| Nasdaq 100, 1986–2026 (principale) | +0,141%/giorno | +0,044%/giorno | +0,097 | **0,0097** | 57% |
| S&P 500, 2017–2026 (conferma) | +0,078% | +0,043% | +0,035 | 0,26 | 59% |
| Bitcoin, 2016–2026 (conferma) | +0,367% | +0,145% | +0,222 | 0,068 | 55% |

- Sul Nasdaq la finestra rende di più **in tutti i decenni**, ma la differenza si è ridotta: +0,29 negli
  anni '80, circa +0,02–0,14 dal 2000.
- Sull'S&P 500 e su Bitcoin il segno è lo stesso ma la conferma non è significativa; su Bitcoin
  l'effetto viene tutto dal 2015–2019 e dal 2020 è sparito (finestra +0,05% contro +0,12%).

### Quanto vale in pratica (calcolo aggiunto dopo, non previsto dalle regole)

Nasdaq 100, 1986–2026, senza dividendi né interessi:

| | Rendimento annuo | Tempo investito |
|---|---|---|
| Sempre investito | +13,9% | 100% |
| Solo nelle 4 sedute della finestra, senza costi | +6,4% | 19% |
| Solo nella finestra, con 0,1% per operazione | +3,9% | 19% |
| Solo fuori dalla finestra | +7,1% | 81% |

Circa metà del rendimento del Nasdaq è arrivata nel 19% delle sedute, ma i costi di due operazioni al mese
ne mangiano buona parte. Non è un modo per battere il mercato: è un'indicazione su **quando** i flussi
spingono l'indice.

## Conclusione

- Il premio di varianza delle opzioni, con i nostri dati, **non anticipa la direzione**.
- **L'effetto di inizio/fine mese è il primo meccanismo di direzione confermato** in queste ricerche, ma è
  piccolo (circa +0,1% al giorno per 4 giorni al mese), si è indebolito nel tempo e non è stato confermato
  in modo significativo né sull'S&P 500 negli ultimi 10 anni né su Bitcoin.
