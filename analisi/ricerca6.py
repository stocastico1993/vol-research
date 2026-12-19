"""
Ricerca 6: un VIX alto anticipa rendimenti piu' alti delle azioni? Regole in IPOTESI_RICERCA6.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca6.py
"""
import numpy as np
import pandas as pd

import ricerca3

CAMPIONI = {"Nasdaq 100 (principale)": "NASDAQ100", "S&P 500 (conferma)": "SP500"}
INIZIO = pd.Timestamp("1990-01-01")
SOGLIA_VIX = 30
PERMUTAZIONI = 100_000
ALFA = 0.025
MIN_ALTI = 5


def periodi(prezzo_nome, frequenza):
    """VIX e prezzo all'ultimo giorno comune di ogni periodo, rendimento fino al periodo dopo."""
    vix, p = ricerca3.serie("VIXCLS"), ricerca3.serie(prezzo_nome)
    comuni = vix.index.intersection(p.index)
    comuni = comuni[comuni >= INIZIO]
    fine = pd.Series(comuni, index=comuni).groupby(comuni.to_period(frequenza)).max()
    d = pd.DataFrame({"data": fine.values, "vix": vix[fine.values].values, "prezzo": p[fine.values].values})
    d["rendimento"] = d.prezzo.shift(-1) / d.prezzo - 1
    return d.dropna().reset_index(drop=True)


def spearman_pos(x, y, rng):
    rx, ry = pd.Series(x).rank().values, pd.Series(y).rank().values
    r = np.corrcoef(rx, ry)[0, 1]
    perm = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(PERMUTAZIONI)])
    return r, np.mean(perm >= r)


def differenza(gruppo, valori, rng):
    g, v = np.asarray(gruppo), np.asarray(valori)
    oss = v[g].mean() - v[~g].mean()
    perm = np.empty(PERMUTAZIONI)
    for k in range(PERMUTAZIONI):
        p = rng.permutation(g)
        perm[k] = v[p].mean() - v[~p].mean()
    return oss, np.mean(perm >= oss)


def analizza(nome, prezzo_nome, rng):
    m, q = periodi(prezzo_nome, "M"), periodi(prezzo_nome, "Q")
    print(f"\n=== {nome}: {len(m)} mesi ({m.data.min():%Y-%m} .. {m.data.max():%Y-%m}), {len(q)} trimestri")
    r, p1 = spearman_pos(m.vix, m.rendimento, rng)
    print(f"  H1  Spearman VIX / rendimento del mese dopo {r:+.3f}, p = {p1:.5f} -> "
          f"{'SIGNIFICATIVO' if p1 < ALFA else 'non significativo'}")
    t = pd.qcut(m.vix.rank(method="first"), 3, labels=["basso", "medio", "alto"])
    s = m.groupby(t, observed=True).agg(vix=("vix", "mean"), medio=("rendimento", "mean"),
                                        mediano=("rendimento", "median"), positivi=("rendimento", lambda x: (x > 0).mean()),
                                        dev_std=("rendimento", "std"))
    print("  Descrittivo: rendimento del mese dopo per terzile di VIX")
    print((s * [1, 100, 100, 100, 100]).round(2).to_string().replace("\n", "\n    ").join(["    ", ""]))

    alto = (q.vix >= SOGLIA_VIX).values
    print(f"  trimestri chiusi con VIX >= {SOGLIA_VIX}: {alto.sum()} su {len(q)}")
    p2 = None
    if alto.sum() < MIN_ALTI:
        print(f"  H2  meno di {MIN_ALTI} trimestri con VIX alto: non valutata")
    else:
        diff, p2 = differenza(alto, q.rendimento.values, rng)
        print(f"  H2  trimestre dopo VIX >= {SOGLIA_VIX}: medio {q.rendimento[alto].mean():+.1%} (mediano "
              f"{q.rendimento[alto].median():+.1%}, positivi {(q.rendimento[alto] > 0).mean():.0%}); altri trimestri: medio "
              f"{q.rendimento[~alto].mean():+.1%} (positivi {(q.rendimento[~alto] > 0).mean():.0%}); differenza {diff:+.1%}, "
              f"p = {p2:.5f} -> {'SIGNIFICATIVO' if p2 < ALFA else 'non significativo'}")
        print(f"      oscillazione (dev. std) del trimestre dopo: VIX alto {q.rendimento[alto].std():.1%}, "
              f"altri {q.rendimento[~alto].std():.1%}")
        for x in q[alto].itertuples():
            print(f"        {x.data:%Y-%m}  VIX {x.vix:5.1f}  trimestre dopo {x.rendimento:+6.1%}")
    return p1, p2


def main():
    rng = np.random.default_rng(0)
    esiti = {nome: analizza(nome, prezzo, rng) for nome, prezzo in CAMPIONI.items()}
    print("\n=== Esito (alfa 0,025)")
    f = lambda p: "non valutata" if p is None else ("significativa" if p < ALFA else "non significativa")
    for nome, (p1, p2) in esiti.items():
        print(f"  {nome}: H1 {f(p1)}, H2 {f(p2)}")


if __name__ == "__main__":
    main()
