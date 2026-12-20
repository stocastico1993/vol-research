# Ricerca 7: VIX e S&P 500 giorno per giorno, ci sono pattern che anticipano la direzione?

Scritto il 20/12/2026, **prima** dell'analisi. Le regole qui sotto vanno applicate così come sono.

## Perché e cosa sappiamo già

- **Richiesta:** confrontare il VIX con l'S&P 500 per cercare pattern che anticipino la direzione.
- **Lavoro precedente:** con osservazioni **mensili** il livello del VIX non ha previsto il mese dopo
  (ricerca 6, H1); solo i trimestri dopo un VIX ≥ 30 sono andati meglio (ricerca 6, H2, circa 8 episodi).
  La curva VIX/VIX3M non ha previsto le rotture del premio (ricerca 4). **I dati giornalieri e i
  movimenti del VIX (non solo il livello) non sono mai stati guardati.**
- **Fatto noto:** VIX e S&P 500 si muovono in senso opposto **nello stesso giorno** (quando l'indice
  scende il VIX sale). Questo non è una previsione e verrà solo descritto.
- **Attesa onesta:** effetti deboli; il rischio principale è trovare pattern per caso. Per questo la
  ricerca è divisa in una fase di **scoperta** e una di **verifica** su dati diversi.

## Dati (FRED, già in `data/fred/`)

- VIX (`VIXCLS`) dal 1990; Nasdaq 100 (`NASDAQ100`) dal 1990; S&P 500 (`SP500`) dal 19/12/2016.
- Solo giorni con VIX e prezzo; rendimenti di prezzo, senza dividendi; fine: ultimo dato disponibile.

## Campioni (separati in anticipo)

1. **Scoperta:** Nasdaq 100 dal 02/01/1990 al 16/12/2016 (prima che inizino i dati S&P 500).
2. **Verifica principale:** S&P 500 dal 19/12/2016 all'ultimo dato.
3. **Verifica secondaria:** Nasdaq 100 nello stesso periodo della verifica principale (non indipendente
   dall'S&P 500: solo conferma).

## Segnali (tutti noti alla chiusura del giorno t, nessun dato futuro)

- **S1 – livello:** VIX alla chiusura di t.
- **S2 – picco:** VIX diviso la sua media delle ultime 20 sedute (t compreso), meno 1.
- **S3 – variazione:** variazione percentuale del VIX nelle ultime 5 sedute.
- **S4 – divergenza:** rendimento dell'indice nelle ultime 20 sedute **più** la variazione percentuale del
  VIX nelle ultime 20 sedute divisa per 5 (positivo = indice e paura salgono insieme, "salita nervosa";
  negativo = scendono insieme).

## Orizzonti e osservazioni

- **Rendimento futuro** dalla chiusura di t alla chiusura di t+5 sedute (H5) e t+21 sedute (H21).
- Osservazioni **non sovrapposte**: una ogni 5 sedute per H5, una ogni 21 per H21, partendo dalla
  ventunesima seduta di ogni campione (servono 20 sedute di storico per i segnali).
- Misura: Spearman tra segnale e rendimento futuro, p da 20.000 permutazioni.

## Fase 1 – Scoperta (Nasdaq 1990–2016)

- 4 segnali × 2 orizzonti = 8 test, **a due code**.
- Un segnale/orizzonte **passa** se p < 0,05 / 8 = 0,00625. Il segno trovato fissa la direzione attesa.

## Fase 2 – Verifica (S&P 500 dal 12/2016)

- Solo i segnali/orizzonti passati alla fase 1, **a una coda** nella direzione trovata.
- Soglia α = 0,05 / numero di segnali passati (Bonferroni).
- Un pattern è **confermato** solo se passa la verifica principale. Se nessun segnale passa la fase 1
  la ricerca finisce lì e lo si scrive.
- La verifica secondaria sul Nasdaq 2016–2026 viene riportata con la stessa soglia, senza decidere.

## Descrittivo (nessun test, su tutti i campioni)

- Correlazione **nello stesso giorno** tra rendimento dell'indice e variazione del VIX.
- Rendimento medio a 5 e 21 sedute e quota di periodi positivi per quintile di ciascun segnale.
- Oscillazione (deviazione standard) dei rendimenti futuri per quintile del livello del VIX.

## Limiti noti

- La scoperta usa il Nasdaq, la verifica l'S&P 500: i due indici si muovono quasi insieme ma non sono
  uguali. Il VIX è calcolato sull'S&P 500.
- L'S&P 500 ha solo 10 anni: con H21 sono circa 118 osservazioni, quindi solo effetti abbastanza grandi
  possono superare la verifica.
- Un pattern confermato statisticamente **non** è una strategia: servono costi, rischio e stabilità nel
  tempo, da valutare a parte.
