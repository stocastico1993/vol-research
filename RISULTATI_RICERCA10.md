# Risultati della ricerca 10: funding e differenza future-spot dei perpetui crypto

Regole in `IPOTESI_RICERCA10.md`, pubblicate prima di scaricare i dati. Script: `analisi/ricerca10.py`.
Dati: Tardis (primo giorno di ogni mese, 279 file scaricati con GitHub Actions) in
`data/perpetui_primi_del_mese.csv`; rendimenti Bitstamp. Eseguito il 20/12/2026.

Su Binance la differenza future-spot (B) è disponibile solo dal 09/2020: prima Tardis non riporta il
prezzo indice; il funding (F) c'è dal 12/2019.

## Test principali (Binance BTCUSDT): **NON confermati**

| Test | Mesi | rho | p (correlazione negativa) | Esito |
|---|---|---|---|---|
| H1 – differenza future-spot | 75 | −0,056 | 0,32 | ❌ |
| H2 – funding | 84 | −0,128 | 0,12 | ❌ |

## Conferme (non decidono)

| Contratto | H1 rho (p) | H2 rho (p) |
|---|---|---|
| Binance ETHUSDT | +0,148 (0,90) | +0,106 (0,83) |
| Deribit BTC-PERPETUAL (2019–2026) | −0,196 (0,032) | −0,152 (0,073) |

Il segno cambia da un contratto all'altro: negativo su BTC (più forte su Deribit, ma non sotto la soglia
0,025), positivo su ETH.

## Descrittivo

- **Il funding segue i rialzi già avvenuti:** correlazione con il rendimento del mese **precedente**
  tra +0,41 e +0,60 in tutti i contratti. Funding alto vuol dire soprattutto "il prezzo è appena salito".
- **Bitcoin, quintile con funding/differenza più alti:** mese dopo positivo solo nel 33–37% dei casi
  (contro il 60–74% del quintile più basso), ma il rendimento medio resta positivo per pochi mesi molto
  forti (es. 02/2021 +48%). Più mesi negativi, ma con code a destra.
- **Ethereum:** nessuna traccia dell'effetto; i mesi con differenza alta nel 2020–2021 sono stati seguiti
  da forti rialzi (01/2021 +88%, 04/2021 +50%).

## Conclusione

Con una foto al mese, funding e differenza future-spot **non anticipano in modo affidabile** il mese
dopo. Su Bitcoin c'è un'indicazione debole nel senso dell'"affollamento" (più mesi negativi dopo funding
alto), ma non supera il test ed è assente su Ethereum. Il funding descrive bene l'euforia **già avvenuta**,
non quella futura.
