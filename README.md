# vol-research

Ricerche sulla volatilità di BTC ed ETH, con ipotesi e regole fissate prima dell'analisi.

- **Ricerca 1 – IV contro volatilità realizzata:** regole in `IPOTESI.md`, risultati in `RISULTATI.md`.
  - `python3 analisi/scarica_prezzi.py btc eth` aggiorna i prezzi giornalieri da Bitstamp.
  - `python3 analisi/iv_vs_rv.py` rifà l'analisi (serve pandas).
- Dati in `data/`: prezzi giornalieri Bitstamp e IV dei primi del mese da Tardis/Deribit
  (dal repository `gex-crypto`).
