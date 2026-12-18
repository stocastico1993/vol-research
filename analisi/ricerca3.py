"""
Ricerca 3: IV contro volatilita' realizzata su Nasdaq 100, S&P 500 e petrolio, con le regole di
IPOTESI_RICERCA3.md (compresa la modifica del 18/12/2026). Dati FRED in data/fred/.

Uso (dalla cartella principale del repo, serve pandas):
    python3 analisi/ricerca3.py
"""
import numpy as np
import pandas as pd

import iv_vs_rv

MERCATI = {"Nasdaq 100": ("VXNCLS", "NASDAQ100"), "S&P 500": ("VIXCLS", "SP500"),
           "Petrolio": ("OVXCLS", "DCOILWTICO")}
FINE = pd.Timestamp("2026-11-30")
GIORNI = 21
MIN_MESI = 100
MESI_INIZIALI = 60
PERMUTAZIONI = 100_000
BOOTSTRAP = 10_000
ALFA = 0.05 / len(MERCATI)


def serie(nome):
    s = pd.read_csv(f"data/fred/{nome}.csv", na_values=".").dropna()
    return s.set_index(pd.to_datetime(s.observation_date)).iloc[:, 1].astype(float)


def rv(p):
    """Volatilita' realizzata annualizzata da una serie di prezzi consecutivi (GIORNI+1 prezzi)."""
    r = np.diff(np.log(p))
    return 100 * np.sqrt((r ** 2).mean() * 252)


def tabella(iv_nome, prezzo_nome):
    iv, p = serie(iv_nome), serie(prezzo_nome)
    comuni = iv.index.intersection(p.index)
    comuni = comuni[comuni <= FINE]
    fine_mese = pd.Series(comuni, index=comuni).groupby(comuni.to_period("M")).max()
    pos = {d: i for i, d in enumerate(p.index)}
    righe, esclusi = [], 0
    for t in fine_mese:
        i = pos[t]
        if i - GIORNI < 0 or i + GIORNI >= len(p):
            continue
        passato, futuro = p.values[i - GIORNI:i + 1], p.values[i:i + GIORNI + 1]
        if (passato <= 0).any() or (futuro <= 0).any():
            esclusi += 1
            continue
        righe.append({"mese": t, "iv": iv[t], "rv_futura": rv(futuro), "rv_passata": rv(passato)})
    d = pd.DataFrame(righe)
    d["premio"] = d.iv - d.rv_futura
    return d, esclusi


def b_bootstrap(d, rng):
    X = np.c_[np.ones(len(d)), np.log(d.iv)]
    y = np.log(d.rv_futura.values)
    b = np.linalg.lstsq(X, y, rcond=None)[0][1]
    boot = np.empty(BOOTSTRAP)
    for k in range(BOOTSTRAP):
        i = rng.integers(0, len(d), len(d))
        boot[k] = np.linalg.lstsq(X[i], y[i], rcond=None)[0][1]
    return b, np.mean(boot >= 1), np.percentile(boot, [5, 95])


def analizza(nome, d, esclusi, rng):
    print(f"\n=== {nome}: {len(d)} mesi ({d.mese.min():%Y-%m} .. {d.mese.max():%Y-%m}), esclusi per prezzi <= 0: {esclusi}")
    if len(d) < MIN_MESI:
        print(f"  meno di {MIN_MESI} mesi: escluso")
        return None
    print(f"  IV media {d.iv.mean():.1f}  RV futura media {d.rv_futura.mean():.1f}  RV passata media {d.rv_passata.mean():.1f}")
    p1 = iv_vs_rv.segno(d.premio, rng)
    print(f"  H1  premio medio {d.premio.mean():+.2f} (mediana {d.premio.median():+.2f}), p = {p1:.5f} -> "
          f"{'SIGNIFICATIVO' if p1 < ALFA else 'non significativo'} (alfa {ALFA:.4f})")
    print(f"      mesi con RV futura > IV: {(d.premio < 0).sum()} su {len(d)} ({(d.premio < 0).mean():.0%})")
    for r in d.nsmallest(5, "premio").itertuples():
        print(f"        {r.mese:%Y-%m}  IV {r.iv:5.1f}  RV futura {r.rv_futura:6.1f}  premio {r.premio:+6.1f}")
    iv_vs_rv.MESI_INIZIALI = MESI_INIZIALI
    e = iv_vs_rv.previsione(d)
    p2 = iv_vs_rv.segno(e["RV passata"] - e["IV"], rng)
    print(f"  H2  fuori campione su {len(e['IV'])} mesi: errore IV {e['IV'].mean():.4f}, RV passata "
          f"{e['RV passata'].mean():.4f}, IV + RV passata {e['IV + RV passata'].mean():.4f}; p = {p2:.5f} -> "
          f"{'SIGNIFICATIVO' if p2 < ALFA else 'non significativo'}")
    b, p3, ic = b_bootstrap(d, rng)
    print(f"  H3a b = {b:.3f} (IC 90% {ic[0]:.3f} .. {ic[1]:.3f}), p(b < 1) = {p3:.5f} -> "
          f"{'SIGNIFICATIVO' if p3 < ALFA else 'non significativo'}")
    terzili = pd.qcut(d.iv.rank(method="first"), 3, labels=["bassa", "media", "alta"])
    t = d.groupby(terzili, observed=True).agg(iv=("iv", "mean"), rv=("rv_futura", "mean"), premio=("premio", "mean"),
                                               rotture=("premio", lambda x: (x < 0).mean()))
    print(f"  H3b mesi con RV > IV: IV bassa {t.rotture.iloc[0]:.0%}, IV alta {t.rotture.iloc[-1]:.0%}")
    print(t.round(2).to_string().replace("\n", "\n    ").join(["    ", ""]))
    return {"p1": p1, "p2": p2, "p3": p3}


def descrittivo(tabelle):
    print("\n=== Descrittivo: confronto tra mercati (crypto dalla ricerca 1: 30 giorni di calendario, sqrt(365))")
    righe = []
    for nome, d in tabelle.items():
        righe.append({"mercato": nome, "mesi": len(d), "IV media": d.iv.mean(), "premio medio": d.premio.mean(),
                      "premio mediano": d.premio.median(), "premio / IV": (d.premio / d.iv).mean(),
                      "mesi RV > IV": (d.premio < 0).mean(), "peggiore": d.premio.min()})
    print(pd.DataFrame(righe).round(3).to_string(index=False))
    print("\n  Premio medio per periodo:")
    for nome, d in tabelle.items():
        anni = d.mese.dt.year
        per = {"decennio " + str(k): v for k, v in d.groupby(anni // 10 * 10).premio.mean().round(1).items()}
        crisi = {"2008 set-dic": d[(d.mese >= "2008-09") & (d.mese < "2009-01")].premio.mean(),
                 "2020 feb-apr": d[(d.mese >= "2020-02") & (d.mese < "2020-05")].premio.mean(),
                 "2022": d[anni == 2022].premio.mean()}
        print(f"    {nome}: {per} | crisi: {({k: round(v, 1) for k, v in crisi.items() if pd.notna(v)})}")


def main():
    rng = np.random.default_rng(0)
    tabelle, esiti = {}, {}
    for nome, (iv_nome, prezzo_nome) in MERCATI.items():
        d, esclusi = tabella(iv_nome, prezzo_nome)
        esito = analizza(nome, d, esclusi, rng)
        if esito:
            tabelle[nome], esiti[nome] = d, esito
    print("\n=== Esito")
    for h, k in [("H1", "p1"), ("H2", "p2"), ("H3a", "p3")]:
        sig = [m for m, e in esiti.items() if e[k] < ALFA]
        print(f"  {h}: significativa in {len(sig)} mercati su {len(esiti)} {sig}")
    n3 = sum(e["p3"] < ALFA for e in esiti.values())
    print(f"  H3 {'CONFERMATA' if n3 >= 2 else 'NON CONFERMATA'} (serve H3a significativa in almeno 2 mercati su 3)")
    for a in ["btc", "eth"]:
        tabelle[a.upper()] = iv_vs_rv.tabella(a)
    descrittivo(tabelle)


if __name__ == "__main__":
    main()
