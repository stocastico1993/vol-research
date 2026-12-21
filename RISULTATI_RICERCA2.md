# Risultati della ricerca 2: forma della curva della volatilità e skew (BTC, ETH)

Regole in `IPOTESI_RICERCA2.md`, pubblicate il 18/12/2026 prima di scaricare i dati. Dati: fotografia della
catena Deribit alle 01:00 UTC del primo di ogni mese (Tardis, `data/curva_primi_del_mese.csv`), **81 mesi
su 81** per BTC ed ETH (03/2020–11/2026), nessun mese escluso. Script: `analisi/curva_skew.py`.
Eseguito il 21/12/2026.

## H1 – La pendenza della curva aggiunge informazione alla IV a 30 giorni? **NON confermata**

| | Errore fuori campione: solo IV30 | IV30 + pendenza | p |
|---|---|---|---|
| **BTC (principale)** | 0,0925 | 0,0970 (peggio) | 0,93 |
| ETH (conferma) | 0,0858 | 0,0864 (peggio) | 0,57 |

Contorno: coefficiente della pendenza positivo come atteso (BTC +0,003, ETH +0,006 per punto), ma
troppo piccolo per migliorare la previsione.

## H2 – Lo skew a 30 giorni aggiunge informazione? **NON confermata**

| | Errore fuori campione: solo IV30 | IV30 + skew | p |
|---|---|---|---|
| **BTC (principale)** | 0,0925 | 0,0928 | 0,54 |
| ETH (conferma) | 0,0858 | 0,0880 | 0,74 |

Contorno: coefficiente dello skew negativo e piccolo (BTC −0,006, ETH −0,005).

## Descrittivo

- **La curva è quasi sempre in salita** (pendenza media −4,8 punti su entrambi): invertita solo in 18
  mesi su 81 per BTC e 21 per ETH.
- **Curva invertita:** BTC IV30 62 contro RV futura 59 (premio +3,6, rotture 33%); ETH IV30 76 contro RV
  futura 91 (premio **−14,8**, rotture 57%). Su ETH la curva invertita ha preceduto mesi più agitati di
  quanto la IV prevedesse, ma l'effetto non si vede su BTC e non migliora la previsione fuori campione.
- **Skew:** in media leggermente positivo (le protezioni al ribasso costano un po' di più), più alto nel
  2022 (+6,4 BTC, +8,1 ETH) e nel 2026.
- **Skew e direzione del prezzo (solo descrittivo):** nessun legame (Spearman +0,02 BTC, −0,02 ETH).

## Conclusione

Sulle crypto la **IV a 30 giorni contiene già quasi tutta l'informazione utile** sulla volatilità futura:
pendenza della curva e skew non aggiungono nulla di misurabile, e lo skew non anticipa la direzione del
prezzo.
