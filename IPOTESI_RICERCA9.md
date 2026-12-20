# Ricerca 9: due meccanismi noti di opzioni e flussi sugli indici anticipano la direzione?

Scritto il 20/12/2026, **prima** dell'analisi. Le regole qui sotto vanno applicate così come sono.

## Perché questi due

Tra i meccanismi che la letteratura collega alla direzione degli indici, questi due si possono testare
con i dati già nel repo:

1. **Premio di varianza (opzioni):** differenza tra varianza implicita (VIX²) e varianza realizzata
   recente. Studi accademici (es. Bollerslev, Tauchen e Zhou, 2009) trovano che un premio alto anticipa
   rendimenti azionari più alti nei mesi seguenti, soprattutto a 3 mesi: chi vende assicurazione chiede
   di più quando l'avversione al rischio è alta, e quell'avversione poi rientra.
2. **Inizio/fine mese (flussi):** gli indici azionari hanno storicamente reso di più nell'ultimo giorno
   del mese e nei primi 3 giorni del mese dopo (stipendi, versamenti nei fondi, ribilanciamenti).

**Lavoro precedente:** il livello del VIX (ricerche 6 e 7) e il trend (ricerca 8) non hanno previsto il
mese dopo. Il premio di varianza come **differenza** tra implicita e realizzata recente non è mai stato
usato come previsore di direzione; l'effetto di inizio mese non è mai stato guardato.
**Attesa onesta:** entrambi gli effetti sono pubblicati da anni e potrebbero essersi indeboliti.

## Dati (già in `data/`)

- Nasdaq 100 (`NASDAQ100`) dal 1986, VXN (`VXNCLS`, volatilità implicita del Nasdaq 100) dal 2001,
  S&P 500 (`SP500`) dal 12/2016, VIX (`VIXCLS`), Bitcoin (Bitstamp) dal 12/2015.
- Ultimo dato: quello disponibile (FRED fino al 17/12/2026). Rendimenti di prezzo senza dividendi.

## M1 – Premio di varianza → rendimenti futuri

- A ogni fine mese t: **VRP = IV² − RV²**, con IV = VXN (Nasdaq) o VIX (S&P 500) e RV = volatilità
  realizzata delle ultime 21 sedute fino a t compreso (radice di 252 × media dei quadrati dei rendimenti
  logaritmici, in punti percentuali).
- **M1a:** Spearman tra VRP a fine mese e rendimento del mese dopo (osservazioni mensili).
- **M1b:** Spearman tra VRP a fine trimestre e rendimento del trimestre dopo (osservazioni trimestrali,
  non sovrapposte).
- Atteso **positivo**; p da 20.000 permutazioni, una coda.
- **Test principale:** Nasdaq 100 con VXN, dal 2001 all'ultimo dato. **Conferma:** S&P 500 con VIX dal
  2017 (riportata con la stessa soglia, non decide).

## M2 – Effetto inizio/fine mese

- **Finestra:** ultima seduta del mese + prime 3 sedute del mese dopo (per Bitcoin: ultimo giorno di
  calendario + primi 3 giorni, perché si scambia ogni giorno).
- Per ogni mese m: d(m) = media dei rendimenti giornalieri nella finestra che inizia alla fine di m −
  media dei rendimenti giornalieri negli altri giorni del mese m+1 (escluse le sedute della finestra).
- Media di d(m) attesa **positiva**; p da 20.000 inversioni casuali del segno di d(m), una coda.
- **Test principale:** Nasdaq 100 dal 1986. **Conferma:** S&P 500 dal 2017 e Bitcoin dal 2016 (stessa
  soglia, non decidono).

## Soglia

Tre test principali (M1a, M1b, M2): α = 0,05 / 3 = **0,0167** ciascuno (Bonferroni).

## Descrittivo (nessun test)

- M1: rendimento medio del mese e del trimestre dopo per quintile di VRP; quota di periodi positivi.
- M2: rendimento medio giornaliero nella finestra e fuori, per decennio (per vedere se l'effetto si è
  indebolito); quota dei mesi con d(m) > 0.

## Limiti noti

- VRP usa la volatilità realizzata **passata**, non quella futura: è un segnale disponibile in tempo
  reale ma diverso dal premio "vero" misurato nelle ricerche 1, 3 e 4.
- M1 sull'S&P 500 ha solo 10 anni (circa 40 trimestri): la conferma può non bastare.
- M2: anche se confermato, l'effetto per seduta è piccolo e i costi di entrata e uscita ogni mese
  possono annullarlo.
