"""
Ricerca 10: funding e differenza future-spot dei perpetui crypto anticipano il mese dopo?
Regole in IPOTESI_RICERCA10.md.

Uso (dalla cartella principale del repo, serve pandas):
    python3 analisi/ricerca10.py
"""
import numpy as np
import pandas as pd

PERMUTAZIONI = 20_000
ALFA = 0.025
MIN_MESI = 36
CONTRATTI = [  # (nome, borsa, simbolo, prezzi, principale)
    ("Binance BTCUSDT (principale)", "binance-futures", "BTCUSDT", "data/btc_giornaliero.csv", True),
    ("Binance ETHUSDT (conferma)", "binance-futures", "ETHUSDT", "data/eth_giornaliero.csv", False),
    ("Deribit BTC-PERPETUAL (conferma)", "deribit", "BTC-PERPETUAL", "data/btc_giornaliero.csv", False),
]
SEGNALI = [("H1", "base_media", "B differenza future-spot (%)"), ("H2", "funding_medio", "F funding medio")]


def chiusure(percorso):
    d = pd.read_csv(percorso, parse_dates=["date"])
    return d.set_index("date").close.astype(float)


def tabella(borsa, simbolo, prezzi):
    t = pd.read_csv("data/perpetui_primi_del_mese.csv", parse_dates=["data"])
    t = t[(t.borsa == borsa) & (t.simbolo == simbolo) & (t.stato == "ok")].set_index("data").sort_index()
    c = chiusure(prezzi)
    t["p"] = c.reindex(t.index)
    dopo = t.index + pd.offsets.MonthBegin(1)
    prima = t.index - pd.offsets.MonthBegin(1)
    t["r_dopo"] = c.reindex(dopo).values / t.p - 1
    t["r_prima"] = t.p / c.reindex(prima).values - 1
    return t


def spearman(x, y, rng):
    rx, ry = pd.Series(x).rank().values, pd.Series(y).rank().values
    r = np.corrcoef(rx, ry)[0, 1]
    perm = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(PERMUTAZIONI)])
    return r, np.mean(perm <= r), np.mean(perm >= r)


def main():
    rng = np.random.default_rng(10)
    for nome, borsa, simbolo, prezzi, principale in CONTRATTI:
        t = tabella(borsa, simbolo, prezzi)
        print(f"\n=== {nome}")
        for chiave, col, etichetta in SEGNALI:
            d = t.dropna(subset=[col, "r_dopo"])
            if len(d) < MIN_MESI:
                print(f"  {chiave} {etichetta}: solo {len(d)} mesi, non valutato")
                continue
            r, p_neg, p_pos = spearman(d[col], d.r_dopo, rng)
            esito = "CONFERMATA" if p_neg < ALFA else "NON confermata"
            if p_pos < ALFA:
                esito += " (correlazione POSITIVA significativa: opposto all'ipotesi)"
            print(f"  {chiave} {etichetta}: {len(d)} mesi ({d.index[0]:%Y-%m}..{d.index[-1]:%Y-%m})"
                  f"  rho {r:+.3f}  p(neg) {p_neg:.4f}  -> {esito}{'' if principale else ' [solo conferma]'}")
            q = pd.qcut(d[col].rank(method="first"), 5, labels=False)
            print("    per quintile: " + " | ".join(
                f"Q{k + 1} [{d[col][q == k].min():.4g}..{d[col][q == k].max():.4g}]"
                f" {100 * d.r_dopo[q == k].mean():+.1f}% ({100 * (d.r_dopo[q == k] > 0).mean():.0f}%+)"
                for k in range(5)))
            dp = d.dropna(subset=["r_prima"])
            print(f"    correlazione (Spearman) con il mese PRECEDENTE: {dp[col].corr(dp.r_prima, method='spearman'):+.2f}")
            if col == "base_media":
                top = d[d[col] >= d[col].quantile(0.9)]
                print("    mesi nel 10% piu' alto: " + ", ".join(
                    f"{i:%Y-%m} B {v:.3f} -> {100 * rr:+.0f}%" for i, v, rr in zip(top.index, top[col], top.r_dopo)))


if __name__ == "__main__":
    main()
