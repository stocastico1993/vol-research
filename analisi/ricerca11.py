"""
Ricerca 11: combinare trend, volatilita', inizio/fine mese e VIX alto. Regole in IPOTESI_RICERCA11.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca11.py
"""
import numpy as np
import pandas as pd

import ricerca3

INIZIO_STIMA = pd.Timestamp("1990-01-01")
INIZIO_NASDAQ = pd.Timestamp("2000-01-03")
BOOTSTRAP = 10_000
BLOCCO = 21
ALFA = 0.025
COLONNE_X = ["trend", "finestra", "vix_alto"]


def btc():
    d = pd.read_csv("data/btc_giornaliero.csv", parse_dates=["date"])
    return d.set_index("date").close.astype(float)


def segnali(p, vix=None, calendario=False, anno=252):
    d = pd.DataFrame({"p": p})
    d["r_dopo"] = d.p.shift(-1) / d.p - 1
    d["trend"] = (d.p > d.p.shift(252)).astype(float).where(d.p.shift(252).notna())
    if calendario:
        giorno = d.index.day
        bandiera = (giorno <= 3) | (giorno == d.index.days_in_month)
    else:
        mese = d.index.to_period("M")
        pos = pd.Series(np.arange(len(d)), index=d.index)
        primo = pos.groupby(mese).transform("min")
        ultimo = pos.groupby(mese).transform("max")
        bandiera = ((pos - primo) < 3) | (pos == ultimo)
    d["finestra"] = pd.Series(np.asarray(bandiera, dtype=float), index=d.index).shift(-1)
    lr = np.log(d.p).diff()
    d["rv"] = 100 * np.sqrt((lr ** 2).rolling(21).mean() * anno)
    obiettivo = d.rv.expanding().median()
    d["dimensione"] = np.minimum(1.0, obiettivo / d.rv)
    d["vix_alto"] = 0.0 if vix is None else (vix.reindex(d.index) >= 30).astype(float).where(vix.reindex(d.index).notna())
    return d


def coefficienti_mensili(d):
    """Per ogni fine mese M: OLS di r_dopo su [1, trend, finestra, vix_alto] con le righe prima di M."""
    dd = d.dropna(subset=COLONNE_X + ["r_dopo"])
    dd = dd[dd.index >= INIZIO_STIMA]
    fine_mesi = dd.groupby(dd.index.to_period("M")).tail(1).index
    out = {}
    for m in fine_mesi:
        st = dd[dd.index < m]
        if len(st) < 252 * 5:
            continue
        X = np.column_stack([np.ones(len(st)), st[COLONNE_X].values])
        b, *_ = np.linalg.lstsq(X, st.r_dopo.values, rcond=None)
        out[m.to_period("M") + 1] = b  # coefficienti usati nel mese successivo
    return pd.DataFrame(out, index=["costante"] + COLONNE_X).T


def esposizione_b(d, coef):
    mesi = d.index.to_period("M")
    b = coef.reindex(mesi).values
    x = np.column_stack([np.ones(len(d)), d[COLONNE_X].values])
    previsto = np.nansum(b * x, axis=1)
    ok = ~np.isnan(b).any(axis=1)
    return pd.Series(np.where(ok, (previsto > 0) * d.dimensione.values, np.nan), index=d.index)


def rendimenti(d, esposizione, costo):
    e = esposizione.fillna(0.0)
    cambio = e.diff().abs().fillna(e.abs())
    return e * d.r_dopo - costo * cambio


def sharpe(r, anno):
    return r.mean() / r.std() * np.sqrt(anno)


def misure(r, anno):
    v = (1 + r).cumprod()
    anni = len(r) / anno
    return {"annuo": v.iloc[-1] ** (1 / anni) - 1, "vol": r.std() * np.sqrt(anno), "sharpe": sharpe(r, anno),
            "perdita_max": (v / v.cummax() - 1).min()}


def bootstrap(r_s, r_m, anno, rng):
    a, b = r_s.values, r_m.values
    n = len(a)
    k = int(np.ceil(n / BLOCCO))
    diff = np.empty(BOOTSTRAP)
    for i in range(BOOTSTRAP):
        inizi = rng.integers(0, n, k)
        idx = ((inizi[:, None] + np.arange(BLOCCO)) % n).ravel()[:n]
        x, y = a[idx], b[idx]
        diff[i] = (x.mean() / x.std() - y.mean() / y.std()) * np.sqrt(anno)
    return np.mean(diff <= 0)


def riga(nome, r, anno, esp=None, costi=None):
    m = misure(r, anno)
    extra = "" if esp is None else f"  esposizione media {100 * esp.mean():3.0f}%"
    extra += "" if costi is None else f"  costi {100 * costi:.1f}% in totale"
    print(f"    {nome:<34} {100 * m['annuo']:+6.1f}%/a  vol {100 * m['vol']:5.1f}%  Sharpe {m['sharpe']:.2f}"
          f"  perdita max {100 * m['perdita_max']:6.1f}%{extra}")
    return m


def valuta(titolo, d, strategie, costo, anno, rng, test):
    print(f"\n=== {titolo}: {d.index[0]:%Y-%m-%d} .. {d.index[-1]:%Y-%m-%d} ({len(d)} giorni)")
    r_m = d.r_dopo
    riga("Tenere sempre l'indice", r_m, anno)
    esiti = {}
    for nome, esp in strategie.items():
        esp = esp.reindex(d.index)
        r_s = rendimenti(d, esp, costo)
        costi = (costo * esp.fillna(0).diff().abs().fillna(esp.fillna(0).abs())).sum()
        riga(nome, r_s, anno, esp.fillna(0), costi)
        if nome in test:
            p = bootstrap(r_s, r_m, anno, rng)
            esito = "CONFERMATA" if p < ALFA else "NON confermata"
            print(f"      {test[nome]}: differenza di Sharpe {sharpe(r_s, anno) - sharpe(r_m, anno):+.2f}, p {p:.4f}"
                  f" -> {esito}")
            esiti[nome] = p
    return esiti


def pezzi(d, vix=True):
    e_a = ((d.trend == 1) | (d.finestra == 1) | ((d.vix_alto == 1) if vix else False)).astype(float) * d.dimensione
    return {
        "Solo trend": d.trend,
        "Trend x dimensione": d.trend * d.dimensione,
        "Solo finestra inizio/fine mese": d.finestra,
        "Indice x dimensione": d.dimensione,
        "A - regola fissa": e_a,
    }


def main():
    rng = np.random.default_rng(11)
    vix = ricerca3.serie("VIXCLS")

    nq = segnali(ricerca3.serie("NASDAQ100"), vix)
    coef = coefficienti_mensili(nq)
    nq["esp_b"] = esposizione_b(nq, coef)
    valutato = nq[(nq.index >= INIZIO_NASDAQ)].dropna(subset=["r_dopo", "trend", "finestra", "dimensione", "vix_alto"])
    strat = pezzi(valutato)
    strat["B - modello stimato"] = valutato.esp_b
    valuta("Nasdaq 100 (principale)", valutato, strat, 0.0005, 252, rng,
           {"B - modello stimato": "H1", "A - regola fissa": "H2"})

    print("\n  Coefficienti del modello B (rendimento giornaliero in %), alcuni mesi:")
    for m in ["2000-01", "2005-01", "2010-01", "2015-01", "2020-01", "2026-11"]:
        c = coef.loc[pd.Period(m, "M")]
        print(f"    {m}: " + "  ".join(f"{k} {100 * v:+.3f}" for k, v in c.items()))

    sp = segnali(ricerca3.serie("SP500"), vix)
    sp["esp_b"] = esposizione_b(sp, coef)
    v_sp = sp.dropna(subset=["r_dopo", "trend", "finestra", "dimensione", "vix_alto"])
    strat = pezzi(v_sp)
    strat["B - modello stimato"] = v_sp.esp_b
    valuta("S&P 500 (conferma)", v_sp, strat, 0.0005, 252, rng,
           {"B - modello stimato": "H1 conferma", "A - regola fissa": "H2 conferma"})

    bt = segnali(btc(), None, calendario=True, anno=365)
    v_bt = bt[bt.index >= "2016-12-01"].dropna(subset=["r_dopo", "trend", "finestra", "dimensione"])
    valuta("Bitcoin (conferma, senza VIX)", v_bt, pezzi(v_bt, vix=False), 0.0025, 365, rng,
           {"A - regola fissa": "H2 conferma"})


if __name__ == "__main__":
    main()
