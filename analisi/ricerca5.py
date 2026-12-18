"""
Ricerca 5: simulazione della vendita mensile di volatilita' (variance swap). Regole in IPOTESI_RICERCA5.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca5.py
"""
import numpy as np
import pandas as pd

import ricerca3

MERCATI = {"S&P 500": ("VIXCLS", "SP500"), "Nasdaq 100": ("VXNCLS", "NASDAQ100")}
CONTO = 100_000
DIMENSIONI = {"prudente (vega 0,25%)": 0.0025, "aggressivo (vega 1%)": 0.01}
COSTI = {"senza costi": 0.0, "costo 1 punto": 1.0}


def risultato_vega(d, costo):
    strike = (d.iv - costo) ** 2
    return (strike - d.rv_futura ** 2) / (2 * d.iv)


def simula(d, quota, costo):
    conto, storia = CONTO, []
    for r in risultato_vega(d, costo):
        if conto <= 0:
            storia.append(0.0)
            continue
        conto = max(conto + quota * conto * r, 0.0)
        storia.append(conto)
    return pd.Series(storia, index=d.mese)


def drawdown(s):
    picco = s.cummax()
    dd = s / picco - 1
    fondo = dd.idxmin()
    inizio = s[:fondo].idxmax()
    dopo = s[fondo:]
    recupero = dopo[dopo >= s[inizio]]
    mesi = (recupero.index[0].to_period("M") - fondo.to_period("M")).n if len(recupero) else None
    return dd.min(), inizio, fondo, mesi


def riepilogo(nome, d, prezzi):
    print(f"\n=== {nome}: {len(d)} mesi ({d.mese.min():%Y-%m} .. {d.mese.max():%Y-%m})")
    for c_nome, costo in COSTI.items():
        rv = risultato_vega(d, costo)
        peggiori = rv.nsmallest(3)
        print(f"  [{c_nome}] risultato per unita' di vega: medio {rv.mean():+.2f}, mediano {rv.median():+.2f}, "
              f"mesi in guadagno {(rv > 0).mean():.0%}")
        print(f"      3 mesi peggiori: " + ", ".join(f"{d.mese[i]:%Y-%m} {rv[i]:+.1f}" for i in peggiori.index)
              + f"; somma di tutti i mesi {rv.sum():+.1f}, senza i 3 peggiori {rv.drop(peggiori.index).sum():+.1f}")
        for s_nome, quota in DIMENSIONI.items():
            s = simula(d, quota, costo)
            mensile = s.pct_change().fillna(s.iloc[0] / CONTO - 1)
            anni = len(s) / 12
            finale = s.iloc[-1]
            cagr = (finale / CONTO) ** (1 / anni) - 1 if finale > 0 else -1
            dd, inizio, fondo, mesi = drawdown(pd.concat([pd.Series([CONTO], index=[d.mese.min() - pd.offsets.MonthEnd()]), s]))
            rovina = (s <= 0).any()
            print(f"    {s_nome}: conto finale {finale:,.0f} $, annuo {cagr:+.1%}, mese peggiore {mensile.min():+.1%}, "
                  f"migliore {mensile.max():+.1%}")
            print(f"      max drawdown {dd:.1%} ({inizio:%Y-%m} -> {fondo:%Y-%m}), "
                  f"recupero: {'mai' if mesi is None else f'{mesi} mesi'}{'  ROVINA' if rovina else ''}")
    p = prezzi[(prezzi.index >= d.mese.min()) & (prezzi.index <= d.mese.max() + pd.Timedelta(days=31))]
    anni = (p.index[-1] - p.index[0]).days / 365.25
    m = p.resample("ME").last()
    ddi = (m / m.cummax() - 1).min()
    print(f"  confronto: possesso dell'indice {p.index[0]:%Y-%m} .. {p.index[-1]:%Y-%m}: annuo "
          f"{(p.iloc[-1] / p.iloc[0]) ** (1 / anni) - 1:+.1%}, max drawdown mensile {ddi:.1%} (senza dividendi)")


def main():
    for nome, (iv_nome, prezzo_nome) in MERCATI.items():
        d, _ = ricerca3.tabella(iv_nome, prezzo_nome)
        riepilogo(nome, d.reset_index(drop=True), ricerca3.serie(prezzo_nome))


if __name__ == "__main__":
    main()
