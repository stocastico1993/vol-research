# vol-research

Riepilogo di tutte le ricerche e di cosa abbiamo imparato: `RIEPILOGO.md`.

Ricerche sulla volatilità di BTC ed ETH, con ipotesi e regole fissate prima dell'analisi.

- **Ricerca 1 – IV contro volatilità realizzata:** regole in `IPOTESI.md`, risultati in `RISULTATI.md`.
  - `python3 analisi/scarica_prezzi.py btc eth` aggiorna i prezzi giornalieri da Bitstamp.
  - `python3 analisi/iv_vs_rv.py` rifà l'analisi (serve pandas).
- **Ricerca 2 – pendenza della curva e skew:** regole in `IPOTESI_RICERCA2.md`.
  - `python3 analisi/scarica_curva.py --mancanti 12` scarica da Tardis i prossimi mesi mancanti in
    `data/curva_primi_del_mese.csv`; il workflow `scarica_curva.yml` lo lancia (solo a mano: i dati sono completi).
  - Risultati in `RISULTATI_RICERCA2.md`, analisi `python3 analisi/curva_skew.py`.
- **Ricerca 3 – IV contro volatilità realizzata su Nasdaq 100, S&P 500 e petrolio:** regole in
  `IPOTESI_RICERCA3.md`, risultati in `RISULTATI_RICERCA3.md`.
  - `python3 analisi/scarica_fred.py` scarica le serie da FRED in `data/fred/`.
  - `PYTHONPATH=analisi python3 analisi/ricerca3.py` rifà l'analisi.
- **Ricerca 4 – curva VIX/VIX3M e rotture del premio sull'S&P 500:** regole in `IPOTESI_RICERCA4.md`,
  risultati in `RISULTATI_RICERCA4.md`; `PYTHONPATH=analisi python3 analisi/ricerca4.py`.
- **Ricerca 5 – simulazione della vendita di volatilità (S&P 500, Nasdaq 100):** regole in
  `IPOTESI_RICERCA5.md`, risultati in `RISULTATI_RICERCA5.md`; `PYTHONPATH=analisi python3 analisi/ricerca5.py`.
- **Ricerca 6 – VIX alto e rendimenti futuri delle azioni:** regole in `IPOTESI_RICERCA6.md`, risultati in
  `RISULTATI_RICERCA6.md`; `PYTHONPATH=analisi python3 analisi/ricerca6.py`.
- **Ricerca 7 – pattern giornalieri VIX e S&P 500:** regole in `IPOTESI_RICERCA7.md`, risultati in
  `RISULTATI_RICERCA7.md`, script `PYTHONPATH=analisi python3 analisi/ricerca7.py`.
- **Ricerca 8 – trend (momentum) su indici, petrolio e crypto:** regole in `IPOTESI_RICERCA8.md`,
  risultati in `RISULTATI_RICERCA8.md`, script `PYTHONPATH=analisi python3 analisi/ricerca8.py`.
- **Ricerca 9 – premio di varianza ed effetto inizio/fine mese:** regole in `IPOTESI_RICERCA9.md`,
  risultati in `RISULTATI_RICERCA9.md`, script `PYTHONPATH=analisi python3 analisi/ricerca9.py`.
- **Ricerca 10 – funding e differenza future-spot dei perpetui crypto:** regole in `IPOTESI_RICERCA10.md`,
  risultati in `RISULTATI_RICERCA10.md`, dati scaricati con `analisi/scarica_perpetui.py` (GitHub Actions),
  analisi `python3 analisi/ricerca10.py`.
- **Ricerca 11 – combinazione di trend, volatilità, inizio mese e VIX alto:** regole in
  `IPOTESI_RICERCA11.md`, risultati in `RISULTATI_RICERCA11.md`, script
  `PYTHONPATH=analisi python3 analisi/ricerca11.py`.
- **Ricerca 12 – posizioni CFTC sul future E-mini S&P 500 e VIX:** regole in `IPOTESI_RICERCA12.md`,
  risultati in `RISULTATI_RICERCA12.md`, dati con `python3 analisi/scarica_cot.py`, analisi
  `PYTHONPATH=analisi python3 analisi/ricerca12.py`.
- Dati in `data/`: prezzi giornalieri Bitstamp e IV dei primi del mese da Tardis/Deribit
  (dal repository `gex-crypto`).
