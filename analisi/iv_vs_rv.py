"""
Ricerca 1: volatilita' implicita contro volatilita' realizzata, con le regole di IPOTESI.md.

Uso (dalla cartella principale del repo, serve pandas):
    python3 analisi/iv_vs_rv.py
"""
import numpy as np
import pandas as pd

IV = "data/tardis_primi_del_mese.csv"
PREZZI = "data/{asset}_giornaliero.csv"
GIORNI = 30
MESI_INIZIALI = 24
PERMUTAZIONI = 100_000
ALFA = 0.05


def rv(r):
    """Volatilita' realizzata annualizzata in punti percentuali (media zero)."""
    return 100 * np.sqrt((r ** 2).mean() * 365)


def tabella(asset):
    iv = pd.read_csv(IV, parse_dates=["data"])
    iv = iv[iv.asset == asset.upper()].set_index("data").iv_atm_30g
    c = pd.read_csv(PREZZI.format(asset=asset), parse_dates=["date"]).set_index("date").close
    r = np.log(c).diff()
    righe = []
    for t, v in iv.items():
        futuro = r[t:t + pd.Timedelta(days=GIORNI - 1)]
        passato = r[t - pd.Timedelta(days=GIORNI):t - pd.Timedelta(days=1)]
        if len(futuro) < GIORNI or len(passato) < GIORNI or futuro.isna().any() or passato.isna().any():
            continue
        righe.append({"mese": t, "iv": v, "rv_futura": rv(futuro), "rv_passata": rv(passato)})
    d = pd.DataFrame(righe)
    d["premio"] = d.iv - d.rv_futura
    return d


def segno(x, rng):
    """p a una coda (media > 0) con permutazioni di segno."""
    x = np.asarray(x)
    segni = rng.choice([-1, 1], size=(PERMUTAZIONI, len(x)))
    return np.mean((segni * x).mean(axis=1) >= x.mean())


def previsione(d):
    """Errori al quadrato in log fuori campione: il mese t usa solo i mesi fino a t-2."""
    y = np.log(d.rv_futura.values)
    modelli = {"IV": ["iv"], "RV passata": ["rv_passata"], "IV + RV passata": ["iv", "rv_passata"]}
    err = {k: [] for k in modelli}
    for i in range(MESI_INIZIALI, len(d)):
        prima = slice(0, i - 1)          # fino a t-2
        for k, cols in modelli.items():
            X = np.c_[np.ones(i - 1), np.log(d[cols].values[prima])]
            b = np.linalg.lstsq(X, y[prima], rcond=None)[0]
            err[k].append((y[i] - np.r_[1, np.log(d[cols].values[i])] @ b) ** 2)
    return {k: np.array(v) for k, v in err.items()}


def analizza(asset, rng):
    d = tabella(asset)
    print(f"\n=== {asset.upper()}: {len(d)} mesi ({d.mese.min().date()} .. {d.mese.max().date()})")
    print(f"  IV media {d.iv.mean():.1f}  RV futura media {d.rv_futura.mean():.1f}  RV passata media {d.rv_passata.mean():.1f}")

    p1 = segno(d.premio, rng)
    print(f"  H1  premio medio {d.premio.mean():+.1f} punti (mediana {d.premio.median():+.1f}), p = {p1:.4f}"
          f"  -> {'confermata' if p1 < ALFA else 'non confermata'}")
    print(f"      mesi con RV futura > IV: {(d.premio < 0).sum()} su {len(d)} ({(d.premio < 0).mean():.0%})")
    print("      5 mesi peggiori (il premio si rompe):")
    for r in d.nsmallest(5, "premio").itertuples():
        print(f"        {r.mese.date()}  IV {r.iv:5.1f}  RV futura {r.rv_futura:6.1f}  premio {r.premio:+6.1f}")

    e = previsione(d)
    diff = e["RV passata"] - e["IV"]
    p2 = segno(diff, rng)
    print(f"  H2  previsione fuori campione su {len(diff)} mesi (errore medio al quadrato in log):")
    for k, v in e.items():
        print(f"        {k:16s} {v.mean():.4f}")
    print(f"      IV meglio di RV passata: p = {p2:.4f}  -> {'confermata' if p2 < ALFA else 'non confermata'}")
    X = np.c_[np.ones(len(d)), np.log(d.iv)]
    b = np.linalg.lstsq(X, np.log(d.rv_futura), rcond=None)[0]
    print(f"      contorno: ln(RV futura) = {b[0]:+.2f} + {b[1]:.2f} x ln(IV) su tutto il campione")

    terzili = pd.qcut(d.iv.rank(method="first"), 3, labels=["bassa", "media", "alta"])
    t = d.groupby(terzili, observed=True).agg(iv=("iv", "mean"), rv=("rv_futura", "mean"),
                                               premio=("premio", "mean"),
                                               rotture=("premio", lambda x: (x < 0).mean()))
    print("  Descrittivo: per terzile di IV")
    print(t.round(2).to_string().replace("\n", "\n    ").join(["    ", ""]))
    anni = d.groupby(d.mese.dt.year).agg(n=("premio", "size"), premio=("premio", "mean"))
    print("  Descrittivo: premio medio per anno:", {k: round(v, 1) for k, v in anni.premio.items()})
    return d


def main():
    rng = np.random.default_rng(0)
    for asset in ["btc", "eth"]:
        analizza(asset, rng)


if __name__ == "__main__":
    main()
