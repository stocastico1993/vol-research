"""
Ricerca 2: la pendenza della curva e lo skew aggiungono informazione alla IV a 30 giorni?
Regole in IPOTESI_RICERCA2.md (RV futura e previsione fuori campione come nella ricerca 1).

Uso (dalla cartella principale del repo, serve pandas):
    python3 analisi/curva_skew.py
"""
import numpy as np
import pandas as pd

CURVA = "data/curva_primi_del_mese.csv"
PREZZI = "data/{asset}_giornaliero.csv"
GIORNI = 30
MESI_INIZIALI = 24
PERMUTAZIONI = 100_000
ALFA = 0.025


def rv(r):
    return 100 * np.sqrt((r ** 2).mean() * 365)


def tabella(asset):
    k = pd.read_csv(CURVA, parse_dates=["data"])
    k = k[k.asset == asset.upper()].set_index("data").sort_index()
    c = pd.read_csv(PREZZI.format(asset=asset), parse_dates=["date"]).set_index("date").close
    r = np.log(c).diff()
    righe = []
    for t, x in k.iterrows():
        futuro = r[t:t + pd.Timedelta(days=GIORNI - 1)]
        if len(futuro) < GIORNI or futuro.isna().any():
            continue
        prezzo_prima = c.get(t - pd.Timedelta(days=1))
        prezzo_fine = c.get(t + pd.Timedelta(days=GIORNI - 1))
        righe.append({"mese": t, "iv30": x.iv30, "iv7": x.iv7, "iv90": x.iv90, "pendenza": x.pendenza,
                      "skew30": x.skew30, "rv_futura": rv(futuro),
                      "rendimento_30g": prezzo_fine / prezzo_prima - 1 if prezzo_prima and prezzo_fine else np.nan})
    d = pd.DataFrame(righe)
    d["premio"] = d.iv30 - d.rv_futura
    return d


def segno(x, rng):
    """p a una coda (media > 0) con permutazioni di segno."""
    x = np.asarray(x)
    out = 0
    for blocco in range(0, PERMUTAZIONI, 10_000):
        segni = rng.choice([-1, 1], size=(min(10_000, PERMUTAZIONI - blocco), len(x)))
        out += np.sum((segni * x).mean(axis=1) >= x.mean())
    return out / PERMUTAZIONI


def matrice(d, extra, idx):
    cols = [np.ones(len(idx)), np.log(d.iv30.values[idx])]
    if extra:
        cols.append(d[extra].values[idx])
    return np.column_stack(cols)


def previsione(d, extra):
    """Errori al quadrato in log fuori campione (base, con extra): il mese t usa solo i mesi fino a t-2."""
    y = np.log(d.rv_futura.values)
    base, con = [], []
    for i in range(MESI_INIZIALI, len(d)):
        prima = np.arange(0, i - 1)
        for lista, ex in ((base, None), (con, extra)):
            b = np.linalg.lstsq(matrice(d, ex, prima), y[prima], rcond=None)[0]
            lista.append((y[i] - matrice(d, ex, np.array([i]))[0] @ b) ** 2)
    return np.array(base), np.array(con)


def analizza(asset, rng, principale):
    d = tabella(asset)
    print(f"\n=== {asset.upper()} ({'test principale' if principale else 'conferma'}): {len(d)} mesi"
          f" ({d.mese.min():%Y-%m} .. {d.mese.max():%Y-%m})")
    print(f"  IV30 media {d.iv30.mean():.1f}  RV futura media {d.rv_futura.mean():.1f}"
          f"  pendenza media {d.pendenza.mean():+.1f}  skew medio {d.skew30.mean():+.1f}")
    y = np.log(d.rv_futura)
    for h, extra, nome in (("H1", "pendenza", "pendenza della curva"), ("H2", "skew30", "skew a 30 giorni")):
        e_base, e_con = previsione(d, extra)
        p = segno(e_base - e_con, rng)
        esito = "CONFERMATA" if p < ALFA else "NON confermata"
        print(f"  {h} {nome}: fuori campione su {len(e_base)} mesi, errore medio solo IV30 {e_base.mean():.4f}"
              f" | IV30 + {extra} {e_con.mean():.4f} | p {p:.4f} -> {esito}{'' if principale else ' [conferma]'}")
        b = np.linalg.lstsq(matrice(d, extra, np.arange(len(d))), y, rcond=None)[0]
        print(f"     contorno: ln(RV) = {b[0]:+.2f} + {b[1]:.2f} ln(IV30) {b[2]:+.4f} x {extra}"
              + (" (segno atteso: positivo)" if extra == "pendenza" else " (nessun segno atteso)"))

    inv = d.pendenza > 0
    print(f"  Descrittivo: curva invertita in {inv.sum()} mesi su {len(d)}")
    for etichetta, g in (("invertita", d[inv]), ("normale", d[~inv])):
        if len(g):
            print(f"     curva {etichetta:<9}: IV30 {g.iv30.mean():5.1f}  RV futura {g.rv_futura.mean():5.1f}"
                  f"  premio {g.premio.mean():+5.1f}  rotture {100 * (g.premio < 0).mean():.0f}%")
    anni = d.groupby(d.mese.dt.year).agg(pendenza=("pendenza", "mean"), skew=("skew30", "mean"))
    print("     per anno (pendenza / skew): " + ", ".join(
        f"{k} {v.pendenza:+.1f}/{v['skew']:+.1f}" for k, v in anni.iterrows()))
    dd = d.dropna(subset=["rendimento_30g"])
    q = pd.qcut(dd.skew30.rank(method="first"), 3, labels=["basso", "medio", "alto"])
    g = dd.groupby(q, observed=True).agg(skew=("skew30", "mean"), r=("rendimento_30g", "mean"),
                                         pos=("rendimento_30g", lambda x: (x > 0).mean()))
    print(f"     skew e rendimento dei 30 giorni dopo (solo descrittivo, Spearman "
          f"{dd.skew30.rank().corr(dd.rendimento_30g.rank()):+.2f}): " + " | ".join(
              f"skew {k} ({v['skew']:+.1f}): {100 * v.r:+.1f}% ({100 * v.pos:.0f}% positivi)" for k, v in g.iterrows()))


def main():
    rng = np.random.default_rng(2)
    analizza("btc", rng, True)
    analizza("eth", rng, False)


if __name__ == "__main__":
    main()
