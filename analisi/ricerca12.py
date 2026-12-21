"""
Ricerca 12: posizioni CFTC sul future E-mini S&P 500 (e VIX) anticipano il mercato?
Regole in IPOTESI_RICERCA12.md.

Uso (dalla cartella principale del repo, serve pandas):
    python3 analisi/scarica_cot.py
    PYTHONPATH=analisi python3 analisi/ricerca12.py
"""
import numpy as np
import pandas as pd

import ricerca3

PERMUTAZIONI = 20_000
GRUPPI = {"dealer": "dealer", "asset manager": "asset_mgr", "leveraged funds": "lev_money"}
ORIZZONTI = {"R1 (5 sedute)": (5, 1), "R4 (20 sedute)": (20, 4)}
FINE_SCOPERTA = pd.Timestamp("2016-12-16")
INIZIO_VERIFICA = pd.Timestamp("2016-12-19")


def posizioni():
    c = pd.read_csv("data/cot_emini_sp500.csv", parse_dates=["data"]).set_index("data").sort_index()
    out = pd.DataFrame(index=c.index)
    for nome, pref in GRUPPI.items():
        lungo = c[f"{pref}_positions_long" + ("_all" if pref == "dealer" else "")]
        corto = c[f"{pref}_positions_short" + ("_all" if pref == "dealer" else "")]
        netto = (lungo - corto) / c.open_interest_all
        media = netto.shift(1).rolling(52).mean()
        sd = netto.shift(1).rolling(52).std()
        out[nome] = (netto - media) / sd
        out[f"{nome}_netto"] = netto
    return out


def con_rendimenti(pos, prezzi, vix):
    """Rendimenti dalla prima seduta >= data rapporto + 3 giorni."""
    giorni = prezzi.index
    righe = []
    for data in pos.index:
        i = giorni.searchsorted(data + pd.Timedelta(days=3))
        if i >= len(giorni) or giorni[i] - data > pd.Timedelta(days=10):  # niente prezzi vicino al rapporto
            continue
        r = {"data": data, "inizio": giorni[i], "vix": vix.asof(giorni[i])}
        for etichetta, (h, _) in ORIZZONTI.items():
            r[etichetta] = prezzi.iloc[i + h] / prezzi.iloc[i] - 1 if i + h < len(giorni) else np.nan
        r["r_prima4"] = prezzi.iloc[i] / prezzi.iloc[i - 20] - 1 if i >= 20 else np.nan
        righe.append(r)
    return pos.join(pd.DataFrame(righe).set_index("data"), how="inner")


def campione(d, etichetta, passo, col):
    d = d.dropna(subset=[col, etichetta])
    return d.iloc[::passo]


def spearman(x, y, rng):
    rx, ry = pd.Series(x).rank().values, pd.Series(y).rank().values
    r = np.corrcoef(rx, ry)[0, 1]
    perm = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(PERMUTAZIONI)])
    return r, perm


def descrittivo(d, titolo):
    print(f"\n  Descrittivo {titolo}")
    for nome in GRUPPI:
        c = campione(d, "R4 (20 sedute)", 4, nome)
        q = pd.qcut(c[nome], 5, labels=False)
        print(f"    {nome:<16} R4 per quintile z: " + " | ".join(
            f"Q{k + 1} [{c[nome][q == k].min():+.1f}..{c[nome][q == k].max():+.1f}] {100 * c['R4 (20 sedute)'][q == k].mean():+.2f}%"
            f" ({100 * (c['R4 (20 sedute)'][q == k] > 0).mean():.0f}%+)" for k in range(5)))
    dd = d.dropna(subset=["leveraged funds", "R4 (20 sedute)"])
    a = dd[(dd["leveraged funds"] <= -1.5) & (dd.vix >= 25)]
    b = dd[(dd["leveraged funds"] >= 1.5) & (dd.vix <= 15)]
    print(f"    speculatori molto corti e VIX >= 25: {len(a)} settimane, R4 medio {100 * a['R4 (20 sedute)'].mean():+.2f}%"
          f" ({100 * (a['R4 (20 sedute)'] > 0).mean():.0f}%+); tutte le settimane {100 * dd['R4 (20 sedute)'].mean():+.2f}%")
    print(f"    speculatori molto lunghi e VIX <= 15: {len(b)} settimane, R4 medio {100 * b['R4 (20 sedute)'].mean():+.2f}%"
          f" ({100 * (b['R4 (20 sedute)'] > 0).mean():.0f}%+)")
    e = d.dropna(subset=["leveraged funds_netto", "r_prima4"])
    print(f"    correlazione (Spearman) posizione netta speculatori / rendimento 4 settimane PRECEDENTI: "
          f"{e['leveraged funds_netto'].rank().corr(e.r_prima4.rank()):+.2f}")


def main():
    rng = np.random.default_rng(12)
    pos = posizioni()
    vix = ricerca3.serie("VIXCLS")
    nq = con_rendimenti(pos, ricerca3.serie("NASDAQ100"), vix)
    sp = con_rendimenti(pos, ricerca3.serie("SP500"), vix)
    scoperta = nq[nq.inizio <= FINE_SCOPERTA]
    verifica = sp[sp.inizio >= INIZIO_VERIFICA]
    print(f"Scoperta: posizioni {scoperta.dropna(subset=['leveraged funds']).index.min():%Y-%m-%d} .. "
          f"{scoperta.index.max():%Y-%m-%d}, rendimenti Nasdaq 100")
    print(f"Verifica: posizioni {verifica.index.min():%Y-%m-%d} .. {verifica.index.max():%Y-%m-%d}, rendimenti S&P 500")

    print("\n=== FASE 1 – Scoperta (due code, soglia 0,0083)")
    soglia = 0.05 / 6
    passati = []
    for etichetta, (h, passo) in ORIZZONTI.items():
        for nome in GRUPPI:
            c = campione(scoperta, etichetta, passo, nome)
            r, perm = spearman(c[nome], c[etichetta], rng)
            p = np.mean(np.abs(perm) >= abs(r))
            ok = p < soglia
            print(f"  {etichetta:<15} {nome:<16} n={len(c):4d}  rho {r:+.3f}  p {p:.4f}  {'PASSA' if ok else '-'}")
            if ok:
                passati.append((etichetta, passo, nome, np.sign(r)))

    print(f"\n=== FASE 2 – Verifica sull'S&P 500 ({len(passati)} segnali passati)")
    if not passati:
        print("  Nessun segnale passato: la ricerca finisce qui (regola fissata in anticipo).")
    else:
        alfa = 0.05 / len(passati)
        for etichetta, passo, nome, segno in passati:
            c = campione(verifica, etichetta, passo, nome)
            r, perm = spearman(c[nome], c[etichetta], rng)
            p = np.mean(segno * perm >= segno * r)
            print(f"  {etichetta:<15} {nome:<16} n={len(c):4d}  rho {r:+.3f} (atteso {'+' if segno > 0 else '-'})"
                  f"  p {p:.4f}  -> {'CONFERMATO' if p < alfa else 'non confermato'} (soglia {alfa:.4f})")

    descrittivo(scoperta, "scoperta (Nasdaq 100, 2007-2016)")
    descrittivo(verifica, "verifica (S&P 500, 2016-2026)")


if __name__ == "__main__":
    main()
