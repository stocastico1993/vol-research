"""
Ricerca 7: pattern giornalieri tra VIX e indice che anticipano la direzione? Regole in IPOTESI_RICERCA7.md.

Uso (dalla cartella principale del repo, serve pandas):
    PYTHONPATH=analisi python3 analisi/ricerca7.py
"""
import numpy as np
import pandas as pd

import ricerca3

PERMUTAZIONI = 20_000
ORIZZONTI = [5, 21]
SEGNALI = {
    "S1 livello VIX": "s1",
    "S2 picco (VIX / media 20 - 1)": "s2",
    "S3 variazione VIX 5 sedute": "s3",
    "S4 divergenza (indice 20g + VIX 20g / 5)": "s4",
}
SCOPERTA = ("NASDAQ100", "1990-01-02", "2016-12-16")
VERIFICA = ("SP500", "2016-12-19", None)
VERIFICA2 = ("NASDAQ100", "2016-12-19", None)


def giornaliero(prezzo_nome, inizio, fine):
    vix, p = ricerca3.serie("VIXCLS"), ricerca3.serie(prezzo_nome)
    comuni = vix.index.intersection(p.index)
    comuni = comuni[(comuni >= pd.Timestamp(inizio)) & ((fine is None) | (comuni <= pd.Timestamp(fine or "2100")))]
    d = pd.DataFrame({"vix": vix[comuni].values, "prezzo": p[comuni].values}, index=comuni)
    d["s1"] = d.vix
    d["s2"] = d.vix / d.vix.rolling(20).mean() - 1
    d["s3"] = d.vix / d.vix.shift(5) - 1
    d["s4"] = (d.prezzo / d.prezzo.shift(20) - 1) + (d.vix / d.vix.shift(20) - 1) / 5
    for h in ORIZZONTI:
        d[f"r{h}"] = d.prezzo.shift(-h) / d.prezzo - 1
    d["r_oggi"] = d.prezzo.pct_change()
    d["dvix_oggi"] = d.vix.pct_change()
    return d


def campione(d, h):
    """Osservazioni non sovrapposte: una ogni h sedute dalla ventunesima seduta."""
    return d.iloc[20::h].dropna(subset=["s1", "s2", "s3", "s4", f"r{h}"])


def spearman(x, y, rng):
    rx, ry = pd.Series(x).rank().values, pd.Series(y).rank().values
    r = np.corrcoef(rx, ry)[0, 1]
    perm = np.array([np.corrcoef(rx, rng.permutation(ry))[0, 1] for _ in range(PERMUTAZIONI)])
    return r, perm


def quintili(d, nome):
    print(f"\n  Descrittivo {nome}:")
    print(f"    correlazione nello stesso giorno rendimento / variazione VIX: "
          f"{d.r_oggi.corr(d.dvix_oggi):+.2f}")
    for h in ORIZZONTI:
        c = campione(d, h)
        print(f"    -- rendimento a {h} sedute per quintile ({len(c)} osservazioni non sovrapposte)")
        for etichetta, col in SEGNALI.items():
            q = pd.qcut(c[col], 5, labels=False, duplicates="drop")
            g = c.groupby(q)
            righe = " | ".join(
                f"Q{int(k) + 1} [{c[col][q == k].min():.2f}..{c[col][q == k].max():.2f}] "
                f"{100 * g[f'r{h}'].mean()[k]:+.2f}% ({100 * (g[f'r{h}'].apply(lambda x: (x > 0).mean())[k]):.0f}%+)"
                for k in g.groups)
            print(f"      {etichetta}: {righe}")
        q = pd.qcut(c.s1, 5, labels=False)
        print("      oscillazione (dev. std) per quintile VIX: " + " | ".join(
            f"Q{k + 1} {100 * c[f'r{h}'][q == k].std():.1f}%" for k in range(5)))


def main():
    rng = np.random.default_rng(7)
    sc = giornaliero(*SCOPERTA)
    ve = giornaliero(*VERIFICA)
    ve2 = giornaliero(*VERIFICA2)
    print(f"Scoperta: Nasdaq 100 {sc.index.min():%Y-%m-%d} .. {sc.index.max():%Y-%m-%d} ({len(sc)} sedute)")
    print(f"Verifica: S&P 500 {ve.index.min():%Y-%m-%d} .. {ve.index.max():%Y-%m-%d} ({len(ve)} sedute)")

    print("\n=== FASE 1 – Scoperta (due code, soglia 0,00625)")
    soglia1 = 0.05 / 8
    passati = []
    for h in ORIZZONTI:
        c = campione(sc, h)
        for etichetta, col in SEGNALI.items():
            r, perm = spearman(c[col], c[f"r{h}"], rng)
            p = np.mean(np.abs(perm) >= abs(r))
            esito = "PASSA" if p < soglia1 else "-"
            print(f"  H{h:<2} {etichetta:<42} n={len(c):4d}  rho {r:+.3f}  p {p:.4f}  {esito}")
            if p < soglia1:
                passati.append((h, etichetta, col, np.sign(r)))

    print(f"\n=== FASE 2 – Verifica ({len(passati)} segnali passati)")
    if not passati:
        print("  Nessun segnale passato: la ricerca finisce qui (regola fissata in anticipo).")
    else:
        alfa = 0.05 / len(passati)
        print(f"  soglia una coda {alfa:.4f}")
        for nome, d in [("S&P 500 (principale)", ve), ("Nasdaq 100 2016-2026 (secondaria)", ve2)]:
            print(f"  -- {nome}")
            for h, etichetta, col, segno in passati:
                c = campione(d, h)
                r, perm = spearman(c[col], c[f"r{h}"], rng)
                p = np.mean(segno * perm >= segno * r)
                esito = "CONFERMATO" if p < alfa else "non confermato"
                print(f"    H{h:<2} {etichetta:<42} n={len(c):4d}  rho {r:+.3f} (atteso {'+' if segno > 0 else '-'})"
                      f"  p {p:.4f}  {esito}")

    quintili(sc, "Nasdaq 1990-2016")
    quintili(ve, "S&P 500 2016-2026")


if __name__ == "__main__":
    main()
