"""
Ricerca 8: il trend (momentum) anticipa la direzione e riduce i crolli? Regole in IPOTESI_RICERCA8.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca8.py
"""
import numpy as np
import pandas as pd

import ricerca3

FINE = pd.Period("2026-11", "M")
PERMUTAZIONI = 20_000
ALFA = 0.025
MIN_GRUPPO = 6
MERCATI = {  # nome: (sorgente, costo per cambio)
    "Nasdaq 100": ("NASDAQ100", 0.001),
    "S&P 500": ("SP500", 0.001),
    "Petrolio WTI": ("DCOILWTICO", 0.001),
    "Bitcoin": ("data/btc_giornaliero.csv", 0.005),
    "Ethereum": ("data/eth_giornaliero.csv", 0.005),
}
CROLLI = {
    "Nasdaq 100": [("2000-03", "2002-10"), ("2007-10", "2009-03"), ("2020-01", "2020-04"), ("2021-11", "2022-12")],
    "S&P 500": [("2020-01", "2020-04"), ("2021-12", "2022-10")],
    "Petrolio WTI": [("2008-06", "2009-02"), ("2014-06", "2016-02"), ("2020-01", "2020-04")],
    "Bitcoin": [("2017-12", "2018-12"), ("2021-11", "2022-12")],
    "Ethereum": [("2018-01", "2018-12"), ("2021-11", "2022-12")],
}


def mensile(sorgente):
    if sorgente.endswith(".csv"):
        d = pd.read_csv(sorgente, parse_dates=["date"])
        s = d.set_index("date").close.astype(float)
    else:
        s = ricerca3.serie(sorgente)
    s = s[s > 0]
    m = s.groupby(s.index.to_period("M")).last()
    m = m[m.index <= FINE]
    return m


def tabella(prezzi, mesi_trend=12):
    d = pd.DataFrame({"p": prezzi})
    d["trend"] = d.p / d.p.shift(mesi_trend) - 1
    d["media10"] = d.p.rolling(10).mean()
    d["r_dopo"] = d.p.shift(-1) / d.p - 1
    return d


def perdita_massima(valori):
    v = np.asarray(valori)
    return (v / np.maximum.accumulate(v) - 1).min()


def regola(r_dopo, dentro, costo):
    """Valori di fine mese partendo da 1; costo a ogni cambio di posizione (anche l'entrata iniziale)."""
    dentro = np.asarray(dentro, dtype=bool)
    r = np.where(dentro, r_dopo, 0.0)
    cambi = np.abs(np.diff(np.concatenate([[False], dentro]).astype(int)))
    netto = (1 + r) * (1 - costo * cambi)
    return np.concatenate([[1.0], np.cumprod(netto)]), int(cambi.sum())


def misure(valori, mesi):
    anni = mesi / 12
    return valori[-1] ** (1 / anni) - 1, perdita_massima(valori)


def confronto(nome, d, dentro, costo, etichetta):
    r = d.r_dopo.values
    v_costi, cambi = regola(r, dentro, costo)
    v_zero, _ = regola(r, dentro, 0.0)
    v_mkt = np.concatenate([[1.0], np.cumprod(1 + r)])
    n = len(r)
    a_c, dd_c = misure(v_costi, n)
    a_z, dd_z = misure(v_zero, n)
    a_m, dd_m = misure(v_mkt, n)
    print(f"    {etichetta:<22} regola {100 * a_z:+6.1f}%/a (costi {100 * a_c:+6.1f}%)  perdita max {100 * dd_c:6.1f}%"
          f" | mercato {100 * a_m:+6.1f}%/a perdita max {100 * dd_m:6.1f}%"
          f" | investito {100 * np.mean(dentro):.0f}%  cambi {cambi}")
    return dd_c, dd_m, v_costi, v_mkt


def main():
    rng = np.random.default_rng(8)
    dati = {}
    for nome, (sorgente, costo) in MERCATI.items():
        d = tabella(mensile(sorgente)).dropna(subset=["trend", "r_dopo"])
        dati[nome] = (d, costo)
        print(f"{nome}: {len(d)} mesi con segnale ({d.index.min()} .. {d.index.max()})")

    print("\n=== H1 – mese dopo trend positivo meno mese dopo trend negativo (in deviazioni standard)")
    gruppi = []
    for nome, (d, _) in dati.items():
        pos = (d.trend > 0).values
        r = d.r_dopo.values
        sd = r.std(ddof=1)
        npos, nneg = pos.sum(), (~pos).sum()
        if min(npos, nneg) < MIN_GRUPPO:
            print(f"  {nome}: escluso ({npos} mesi positivi, {nneg} negativi)")
            continue
        D = (r[pos].mean() - r[~pos].mean()) / sd
        print(f"  {nome:<13} trend+ {npos:3d} mesi media {100 * r[pos].mean():+5.2f}% ({100 * (r[pos] > 0).mean():.0f}% positivi)"
              f" | trend- {nneg:3d} mesi media {100 * r[~pos].mean():+5.2f}% ({100 * (r[~pos] > 0).mean():.0f}% positivi)"
              f" | D {D:+.3f}")
        gruppi.append((pos, r, sd))
    oss = np.mean([(r[p].mean() - r[~p].mean()) / sd for p, r, sd in gruppi])
    perm = np.empty(PERMUTAZIONI)
    for k in range(PERMUTAZIONI):
        vals = []
        for p, r, sd in gruppi:
            q = rng.permutation(p)
            vals.append((r[q].mean() - r[~q].mean()) / sd)
        perm[k] = np.mean(vals)
    p = np.mean(perm >= oss)
    print(f"  TEST PRINCIPALE: media D {oss:+.3f}, p (una coda) {p:.4f} -> "
          f"{'CONFERMATA' if p < ALFA else 'NON confermata'} (soglia {ALFA})")

    print("\n=== H2 – perdita massima della regola (trend 12 mesi, con costi) contro il mercato")
    migliori = 0
    serie_valori = {}
    for nome, (d, costo) in dati.items():
        print(f"  {nome}")
        dd_c, dd_m, v_c, v_m = confronto(nome, d, (d.trend > 0).values, costo, "trend 12 mesi")
        migliori += dd_c > dd_m
        serie_valori[nome] = (d, v_c, v_m)
    print(f"  Perdita massima più piccola in {migliori} mercati su {len(dati)} -> "
          f"{'CONFERMATA' if migliori >= 4 else 'NON confermata'} (criterio: almeno 4 su 5)")

    print("\n=== Descrittivo – altre varianti della regola")
    for nome, (sorgente, costo) in MERCATI.items():
        print(f"  {nome}")
        base = tabella(mensile(sorgente))
        inizio = base.dropna(subset=["trend", "r_dopo"]).index.min()  # stesso periodo della regola a 12 mesi
        for mesi in (3, 6):
            d = tabella(mensile(sorgente), mesi)
            d = d[d.index >= inizio].dropna(subset=["trend", "r_dopo"])
            confronto(nome, d, (d.trend > 0).values, costo, f"trend {mesi} mesi")
        d = base[base.index >= inizio].dropna(subset=["media10", "r_dopo"])
        confronto(nome, d, (d.p > d.media10).values, costo, "sopra media 10 mesi")

    print("\n=== Descrittivo – nei crolli (dal fine mese di inizio al fine mese di fine, regola 12 mesi con costi)")
    for nome, periodi in CROLLI.items():
        d, v_c, v_m = serie_valori[nome]
        idx = pd.period_range(d.index[0], periods=len(d) + 1, freq="M")  # v[i] = valore a fine mese idx[i]
        for a, b in periodi:
            a, b = pd.Period(a, "M"), pd.Period(b, "M")
            if a < idx[0] or b > idx[-1]:
                continue
            ia, ib = idx.get_loc(a), idx.get_loc(b)
            print(f"  {nome:<13} {a} .. {b}: regola {100 * (v_c[ib] / v_c[ia] - 1):+6.1f}%"
                  f" | mercato {100 * (v_m[ib] / v_m[ia] - 1):+6.1f}%")


if __name__ == "__main__":
    main()
