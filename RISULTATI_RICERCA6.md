# Ricerca 6: risultati (19/12/2026)

Regole in `IPOTESI_RICERCA6.md`, pubblicate prima dell'analisi.
Script: `PYTHONPATH=analisi python3 analisi/ricerca6.py`. Soglia α = 0,025. Rendimenti di prezzo,
senza dividendi.

## H1 (più alto il VIX, più alto il rendimento del mese dopo): NON CONFERMATA

| campione | mesi | Spearman VIX / rendimento del mese dopo | p |
|---|---|---|---|
| Nasdaq 100 (principale) | 443 (01/1990 – 11/2026) | +0,085 | 0,037 (sopra la soglia di 0,025) |
| S&P 500 (conferma) | 120 (12/2016 – 11/2026) | +0,113 | 0,11 |

Rendimento del mese dopo per terzile di VIX (Nasdaq 100):

| VIX | medio | mediano | mesi positivi | oscillazione (dev. std) |
|---|---|---|---|---|
| basso (13) | +1,1% | +1,9% | 62% | 3,8% |
| medio (18) | +1,0% | +1,6% | 59% | 5,9% |
| alto (28) | +2,0% | +2,2% | 61% | 9,3% |

Direzione positiva ma debole; quello che cambia davvero con il VIX alto è l'**ampiezza** dei movimenti
(oscillazione 2,5 volte più grande).

## H2 (dopo un trimestre chiuso con VIX ≥ 30 il trimestre dopo rende di più): CONFERMATA sul Nasdaq 100

| | trimestri | rendimento medio del trimestre dopo | mediano | positivi | oscillazione |
|---|---|---|---|---|---|
| dopo VIX ≥ 30 | 11 | **+13,7%** | +14,9% | 82% | 17,6% |
| dopo gli altri trimestri | 136 | +3,4% | — | 68% | 12,4% |

Differenza +10,3 punti, **p = 0,006** (soglia 0,025). Sull'S&P 500 i trimestri con VIX ≥ 30 sono solo
3 (meno di 5): conferma **non valutata**.

I trimestri con VIX ≥ 30 e il trimestre dopo (Nasdaq 100):
09/1998 +36,5% · 09/2001 +35,0% · 09/2002 +18,2% · **09/2008 −24,0%** · 12/2008 +2,1% ·
03/2009 +19,4% · 06/2010 +14,9% · 09/2011 +6,5% · 03/2020 +30,0% · 06/2020 +12,4% · 09/2022 −0,3%

## Cautele importanti

- **Gli episodi indipendenti sono meno di 11.** 2008–2009 conta 3 trimestri di fila e 2020 ne conta 2:
  il test tratta i trimestri come indipendenti e quindi è un po' troppo ottimista. Contando solo il
  primo trimestre di ogni episodio (8 episodi) il rendimento medio del trimestre dopo è +14,6%, con 6
  episodi positivi su 8 (descrittivo, non testato).
- **Nessuna conferma indipendente:** sull'S&P 500 i casi sono troppo pochi.
- **La dispersione è enorme:** dopo settembre 2008 il Nasdaq ha perso un altro 24% in un trimestre.
  "In media" non vuol dire "ogni volta".
- **Il segnale è rarissimo:** 11 volte in 37 anni, circa una volta ogni 3–4 anni.
- **Il Nasdaq 100 è salito moltissimo dal 1990:** in un mercato con una forte tendenza al rialzo,
  comprare dopo un forte calo ha spesso funzionato; non è detto che valga in ogni mercato o periodo.

## In breve

Il livello del VIX dice poco sul rendimento del mese dopo, ma **dopo i picchi di paura (VIX ≥ 30) il
trimestre successivo è stato in media nettamente positivo**, in linea con la letteratura. È però un
risultato basato su circa 8 episodi, senza conferma indipendente, con almeno un caso molto negativo
(fine 2008).
