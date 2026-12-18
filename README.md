# vol-research

Ricerche sulla volatilità di BTC ed ETH, con ipotesi e regole fissate prima dell'analisi.

- **Ricerca 1 – IV contro volatilità realizzata:** regole in `IPOTESI.md`, risultati in `RISULTATI.md`.
  - `python3 analisi/scarica_prezzi.py btc eth` aggiorna i prezzi giornalieri da Bitstamp.
  - `python3 analisi/iv_vs_rv.py` rifà l'analisi (serve pandas).
- **Ricerca 2 – pendenza della curva e skew:** regole in `IPOTESI_RICERCA2.md`.
  - `python3 analisi/scarica_curva.py --mancanti 12` scarica da Tardis i prossimi mesi mancanti in
    `data/curva_primi_del_mese.csv`; il workflow `scarica_curva.yml` lo lancia ogni 6 ore.
- Dati in `data/`: prezzi giornalieri Bitstamp e IV dei primi del mese da Tardis/Deribit
  (dal repository `gex-crypto`).
