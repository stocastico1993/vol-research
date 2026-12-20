"""
Ricerca 9: premio di varianza ed effetto inizio/fine mese. Regole in IPOTESI_RICERCA9.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca9.py
"""
import numpy as np
import pandas as pd

import ricerca3

PERMUTAZIONI = 20_000
ALFA = 0.05 / 3


def btc():
    d = pd.read_csv("data/btc_giornaliero.csv", parse_dates=["date"])
    return d.set_index("date").close.astype(float)


def spearman_pos(x, y, rng):
    rx, ry = pd.Series(x).rank().values, pd.Series(y).rank().values
    r = np.corrcoef(rx, ry)[0, 1]
    perm = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(PERMUTAZIONI)])
    return r, np.mean(perm >= r)


def vrp_tabella(iv_nome, prezzo_nome, inizio, frequenza):
    iv, p = ricerca3.serie(iv_nome), ricerca3.serie(prezzo_nome)
    comuni = iv.index.intersection(p.index)
    comuni = comuni[comuni >= pd.Timestamp(inizio)]
    iv, p = iv[comuni], p[comuni]
    lr = np.log(p).diff()
    rv = 100 * np.sqrt((lr ** 2).rolling(21).mean() * 252)
    d = pd.DataFrame({"iv": iv, "rv": rv, "p": p}).dropna()
    fine = d.groupby(d.index.to_period(frequenza)).tail(1)
    fine = fine.copy()
    fine["vrp"] = fine.iv ** 2 - fine.rv ** 2
    fine["r_dopo"] = fine.p.shift(-1) / fine.p - 1
    return fine.dropna()


def m1(nome, iv_nome, prezzo_nome, inizio, rng, decide):
    print(f"\n  {nome}")
    esiti = {}
    for chiave, freq, etichetta in [("M1a", "M", "mese"), ("M1b", "Q", "trimestre")]:
        d = vrp_tabella(iv_nome, prezzo_nome, inizio, freq)
        r, p = spearman_pos(d.vrp, d.r_dopo, rng)
        esito = "CONFERMATA" if p < ALFA else "NON confermata"
        print(f"    {chiave} ({etichetta} dopo, {len(d)} oss. {d.index[0]:%Y-%m}..{d.index[-1]:%Y-%m}):"
              f" rho {r:+.3f}  p {p:.4f}  -> {esito}{'' if decide else ' (solo conferma)'}")
        q = pd.qcut(d.vrp, 5, labels=False)
        print("      per quintile VRP: " + " | ".join(
            f"Q{k + 1} [{d.vrp[q == k].min():.0f}..{d.vrp[q == k].max():.0f}] {100 * d.r_dopo[q == k].mean():+.2f}%"
            f" ({100 * (d.r_dopo[q == k] > 0).mean():.0f}%+)" for k in range(5)))
        esiti[chiave] = (r, p)
    return esiti


def finestre(prezzi, calendario):
    """d(m) per ogni mese m: media rendimenti nella finestra (fine m + primi 3 di m+1) meno altri giorni di m+1."""
    r = prezzi.pct_change().dropna()
    mesi = r.index.to_period("M")
    righe = []
    per_mese = {m: r[mesi == m] for m in mesi.unique()}
    chiavi = sorted(per_mese)
    for m, m1_ in zip(chiavi[:-1], chiavi[1:]):
        if m1_ != m + 1:
            continue
        a, b = per_mese[m], per_mese[m1_]
        if len(a) < 5 or len(b) < 10:
            continue
        if calendario:  # BTC: ultimo giorno di calendario del mese e primi 3 giorni del mese dopo
            if a.index[-1].day != a.index[-1].days_in_month or b.index[0].day != 1:
                continue
        finestra = pd.concat([a.iloc[-1:], b.iloc[:3]])
        altri = b.iloc[3:-1]  # l'ultimo giorno di m+1 appartiene alla finestra successiva
        righe.append({"mese": m, "finestra": finestra.mean(), "altri": altri.mean(),
                      "d": finestra.mean() - altri.mean()})
    return pd.DataFrame(righe)


def segno_pos(x, rng):
    x = np.asarray(x)
    oss = x.mean()
    perm = np.array([(x * rng.choice([-1, 1], len(x))).mean() for _ in range(PERMUTAZIONI)])
    return oss, np.mean(perm >= oss)


def m2(nome, prezzi, calendario, rng, decide):
    f = finestre(prezzi, calendario)
    oss, p = segno_pos(f.d, rng)
    esito = "CONFERMATA" if p < ALFA else "NON confermata"
    print(f"\n  {nome}: {len(f)} mesi ({f.mese.iloc[0]}..{f.mese.iloc[-1]})")
    print(f"    finestra {100 * f.finestra.mean():+.3f}%/giorno | altri giorni {100 * f.altri.mean():+.3f}%/giorno"
          f" | d medio {100 * oss:+.3f}  p {p:.4f}  -> {esito}{'' if decide else ' (solo conferma)'}"
          f" | mesi con d>0 {100 * (f.d > 0).mean():.0f}%")
    f["decennio"] = (f.mese.dt.year // 10) * 10
    g = f.groupby("decennio")
    print("    per decennio: " + " | ".join(
        f"{k}s finestra {100 * v.finestra.mean():+.3f} altri {100 * v.altri.mean():+.3f} ({len(v)} mesi)"
        for k, v in g))
    return oss, p


def main():
    rng = np.random.default_rng(9)
    print("=== M1 – premio di varianza (IV² − RV² passata 21 sedute) -> rendimento futuro")
    m1("Nasdaq 100 con VXN (principale)", "VXNCLS", "NASDAQ100", "2001-01-01", rng, True)
    m1("S&P 500 con VIX (conferma)", "VIXCLS", "SP500", "2016-12-01", rng, False)

    print("\n=== M2 – effetto inizio/fine mese")
    m2("Nasdaq 100 (principale)", ricerca3.serie("NASDAQ100"), False, rng, True)
    m2("S&P 500 (conferma)", ricerca3.serie("SP500"), False, rng, False)
    m2("Bitcoin (conferma)", btc(), True, rng, False)


if __name__ == "__main__":
    main()
