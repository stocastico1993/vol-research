"""
Ricerca 4: la curva del VIX (VIX - VIX3M) anticipa le rotture del premio? Regole in IPOTESI_RICERCA4.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca4.py
"""
import numpy as np
import pandas as pd

import ricerca3

CAMPIONI = {"S&P 500 (principale)": ("VIXCLS", "SP500"), "Nasdaq 100 (conferma)": ("VXNCLS", "NASDAQ100")}
PERMUTAZIONI = 100_000
ALFA = 0.025
MIN_INVERTITE = 5


def con_pendenza(iv_nome, prezzo_nome):
    d, _ = ricerca3.tabella(iv_nome, prezzo_nome)
    pendenza = ricerca3.serie("VIXCLS") - ricerca3.serie("VXVCLS")
    d["pendenza"] = d.mese.map(pendenza)
    d["vix"] = d.mese.map(ricerca3.serie("VIXCLS"))
    return d.dropna(subset=["pendenza"]).reset_index(drop=True)


def spearman_neg(x, y, rng):
    rx, ry = pd.Series(x).rank().values, pd.Series(y).rank().values
    r = np.corrcoef(rx, ry)[0, 1]
    perm = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(PERMUTAZIONI)])
    return r, np.mean(perm <= r)


def differenza_rotture(invertita, rottura, rng):
    inv, rot = np.asarray(invertita), np.asarray(rottura, dtype=float)
    oss = rot[inv].mean() - rot[~inv].mean()
    perm = np.empty(PERMUTAZIONI)
    for k in range(PERMUTAZIONI):
        p = rng.permutation(inv)
        perm[k] = rot[p].mean() - rot[~p].mean()
    return oss, np.mean(perm >= oss)


def analizza(nome, d, rng):
    print(f"\n=== {nome}: {len(d)} mesi ({d.mese.min():%Y-%m} .. {d.mese.max():%Y-%m})")
    inv = (d.pendenza > 0).values
    rot = (d.premio < 0).values
    r, p1 = spearman_neg(d.pendenza, d.premio, rng)
    print(f"  H1  Spearman pendenza / premio {r:+.3f}, p = {p1:.5f} -> {'SIGNIFICATIVO' if p1 < ALFA else 'non significativo'}")
    X = np.c_[np.ones(len(d)), d.pendenza, d.vix]
    b = np.linalg.lstsq(X, d.premio.values, rcond=None)[0]
    print(f"      contorno: premio = {b[0]:+.2f} {b[1]:+.3f} x pendenza {b[2]:+.3f} x VIX")
    print(f"  mesi con curva invertita: {inv.sum()} su {len(d)}")
    if inv.sum() < MIN_INVERTITE:
        print(f"  H2  meno di {MIN_INVERTITE} mesi invertiti: non valutata")
        p2 = None
    else:
        diff, p2 = differenza_rotture(inv, rot, rng)
        print(f"  H2  rotture con curva invertita {rot[inv].mean():.0%} ({rot[inv].sum()}/{inv.sum()}), normale "
              f"{rot[~inv].mean():.0%} ({rot[~inv].sum()}/{(~inv).sum()}); differenza {diff:+.0%}, p = {p2:.5f} -> "
              f"{'SIGNIFICATIVO' if p2 < ALFA else 'non significativo'}")
    print("  Descrittivo: mesi con curva invertita")
    for x in d[inv].itertuples():
        print(f"    {x.mese:%Y-%m}  VIX {x.vix:5.1f}  pendenza {x.pendenza:+5.2f}  IV {x.iv:5.1f}  RV futura {x.rv_futura:5.1f}  premio {x.premio:+6.1f}")
    terzili = pd.qcut(d.pendenza.rank(method="first"), 3, labels=["bassa", "media", "alta"])
    t = d.groupby(terzili, observed=True).agg(pendenza=("pendenza", "mean"), premio=("premio", "mean"),
                                               rv=("rv_futura", "mean"), rotture=("premio", lambda x: (x < 0).mean()))
    print("  Descrittivo: per terzile di pendenza")
    print(t.round(2).to_string().replace("\n", "\n    ").join(["    ", ""]))
    dopo = d.premio.shift(-1)[inv]
    print(f"  Descrittivo: premio medio nel mese dopo una curva invertita {dopo.mean():+.2f} (tutti i mesi {d.premio.mean():+.2f})")
    print("  5 rotture peggiori e pendenza in quel momento:")
    for x in d.nsmallest(5, "premio").itertuples():
        print(f"    {x.mese:%Y-%m}  premio {x.premio:+6.1f}  pendenza {x.pendenza:+5.2f}")
    return p1, p2


def main():
    rng = np.random.default_rng(0)
    esiti = {nome: analizza(nome, con_pendenza(*serie), rng) for nome, serie in CAMPIONI.items()}
    print("\n=== Esito (alfa 0,025)")
    for nome, (p1, p2) in esiti.items():
        f = lambda p: "non valutata" if p is None else ("significativa" if p < ALFA else "non significativa")
        print(f"  {nome}: H1 {f(p1)}, H2 {f(p2)}")


if __name__ == "__main__":
    main()
