# Risultati della ricerca 7: pattern giornalieri VIX e indice

Regole in `IPOTESI_RICERCA7.md`, pubblicate prima dell'analisi. Script: `analisi/ricerca7.py`.
Eseguito il 20/12/2026 sui dati FRED fino al 17/12/2026.

## Esito: nessun pattern trovato

**Nessuno degli 8 segnali/orizzonti ha superato la fase di scoperta** (Nasdaq 100, 1990–2016, soglia
p < 0,00625). Per la regola fissata in anticipo la verifica sull'S&P 500 non è stata fatta.

| Segnale | rho a 5 sedute (p) | rho a 21 sedute (p) |
|---|---|---|
| S1 livello VIX | +0,070 (0,010) | +0,100 (0,071) |
| S2 picco (VIX / media 20 − 1) | +0,035 (0,20) | −0,026 (0,64) |
| S3 variazione VIX 5 sedute | +0,056 (0,039) | +0,020 (0,72) |
| S4 divergenza indice + VIX | +0,007 (0,80) | +0,071 (0,21) |

Osservazioni non sovrapposte: 1.354 a 5 sedute, 322 a 21 sedute.

## Cosa si vede nel descrittivo

- **Nello stesso giorno il legame è fortissimo:** correlazione tra rendimento e variazione del VIX −0,58
  sul Nasdaq e **−0,72 sull'S&P 500**. Ma è contemporaneo: il VIX reagisce al mercato, non lo anticipa.
- **Il VIX prevede l'ampiezza, non la direzione:** l'oscillazione dei rendimenti a 5 sedute va da 2,1%
  (VIX più basso) a 5,4% (VIX più alto) sul Nasdaq e da 1,0% a 3,7% sull'S&P 500.
- **Leggera tendenza a rendimenti più alti con VIX alto** (quintile più alto: +0,52% a 5 sedute sul
  Nasdaq, +0,66% sull'S&P 500), coerente con la ricerca 6 ma non significativa con la soglia fissata, e
  accompagnata da oscillazioni 2–4 volte più ampie.
- **I pattern cambiano segno tra periodi:** per esempio un VIX in forte salita nelle ultime 5 sedute
  (S3, quintile più alto) è stato seguito da +1,6% a 21 sedute sul Nasdaq 1990–2016 e da −0,4% sull'S&P
  500 2016–2026. È il segno tipico di un pattern dovuto al caso.

## Conclusione

Con dati giornalieri, livello, picchi, variazioni e divergenze tra VIX e indice **non anticipano la
direzione** in modo affidabile. Il VIX resta utile per stimare **quanto** si muoverà il mercato.
