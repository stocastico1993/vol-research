# Risultati della ricerca 12: posizioni CFTC sul future E-mini S&P 500 e VIX

Regole in `IPOTESI_RICERCA12.md`, pubblicate prima di scaricare le posizioni. Dati: `data/cot_emini_sp500.csv`
(1.072 settimane, 13/06/2006–16/12/2026, scaricati con `analisi/scarica_cot.py`). Script:
`analisi/ricerca12.py`. Eseguito il 21/12/2026.

## Esito: nessun segnale

**Nessuno dei 6 segnali ha superato la fase di scoperta** (posizioni E-mini S&P 500 → Nasdaq 100,
2007–2016, soglia p < 0,0083 a due code). Per la regola fissata in anticipo la verifica sull'S&P 500 non è
stata fatta.

| Gruppo (z-score a 52 settimane) | 5 sedute: rho (p) | 20 sedute: rho (p) |
|---|---|---|
| Dealer | +0,083 (0,066) | +0,108 (0,23) |
| Asset manager | −0,075 (0,099) | −0,027 (0,76) |
| Leveraged funds ("speculatori") | −0,065 (0,15) | −0,059 (0,51) |

## Descrittivo

- **I pattern cambiano da un periodo all'altro.** Esempio: con gli speculatori più corti del solito
  (quintile più basso) il Nasdaq ha fatto in media +2,0% nelle 4 settimane successive nel 2007–2016,
  mentre l'S&P 500 ha fatto 0,0% nel 2016–2026; con gli speculatori più lunghi −0,2% e poi +0,9%.
- **Combinazione con il VIX:** speculatori molto corti con VIX ≥ 25 → +1,7% (4 settimane) nel primo
  periodo e −0,3% (9 settimane) nel secondo; speculatori molto lunghi con VIX ≤ 15 → +1,8% (14
  settimane) e +0,6% (20 settimane). Pochi casi e risultati incoerenti.
- **Gli speculatori non inseguono il trend sull'E-mini:** la loro posizione netta è legata **in senso
  opposto** al rendimento delle 4 settimane precedenti (−0,12 e −0,21). Probabilmente buona parte delle
  loro posizioni corte sono coperture o arbitraggi (per esempio contro gli asset manager) e non
  scommesse sulla direzione.

## Conclusione

Le posizioni settimanali dei grandi operatori sul future S&P 500, anche insieme al VIX, **non anticipano
la direzione** del mercato nelle 1–4 settimane successive.
