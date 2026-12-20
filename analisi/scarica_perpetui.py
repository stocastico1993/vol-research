"""
Ricerca 10: scarica da Tardis (file gratuiti del primo giorno del mese, tipo derivative_ticker) funding e
differenza future-spot dei perpetui crypto. Regole in IPOTESI_RICERCA10.md.

Gira su GitHub Actions (dalla sessione di lavoro il server di Tardis non e' raggiungibile).
L'accesso gratuito blocca dopo un certo numero di richieste: al primo 429 lo script si ferma e salva.

Uso (solo libreria standard):
    python3 analisi/scarica_perpetui.py --mancanti 40
"""
import argparse
import csv
import gzip
import io
import os
import time
import urllib.error
import urllib.request
from datetime import date

URL = "https://datasets.tardis.dev/v1/{borsa}/derivative_ticker/{d:%Y/%m/%d}/{simbolo}.csv.gz"
CONTRATTI = [("binance-futures", "BTCUSDT"), ("binance-futures", "ETHUSDT"), ("deribit", "BTC-PERPETUAL")]
PRIMO_GIORNO = date(2019, 4, 1)
ULTIMO_GIORNO = date(2026, 12, 1)
TABELLA = "data/perpetui_primi_del_mese.csv"
COLONNE = ["data", "borsa", "simbolo", "stato", "righe", "base_media", "funding_medio", "funding_ultimo",
           "mark_ultimo", "indice_ultimo", "open_interest_ultimo"]


class Bloccato(Exception):
    """Tardis risponde 429: troppe richieste."""


def scarica(borsa, simbolo, giorno):
    url = URL.format(borsa=borsa, simbolo=simbolo, d=giorno)
    req = urllib.request.Request(url, headers={"User-Agent": "vol-research"})
    errore = None
    for tentativo in range(3):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (400, 404):  # 400: data precedente all'inizio del contratto su Tardis
                print(f"  {e.code}: {e.read()[:200]!r}", flush=True)
                return None
            if e.code == 429:
                raise Bloccato(str(e))
            errore = e
        except Exception as e:
            errore = e
        time.sleep(10 * (tentativo + 1))
    raise errore


def num(x):
    try:
        v = float(x)
        return v if v == v else None
    except (TypeError, ValueError):
        return None


def misure(contenuto):
    testo = io.TextIOWrapper(gzip.GzipFile(fileobj=io.BytesIO(contenuto)), encoding="utf-8")
    basi, funding = [], []
    ultimo = {}
    n = 0
    for riga in csv.DictReader(testo):
        n += 1
        mark, indice, f = num(riga.get("mark_price")), num(riga.get("index_price")), num(riga.get("funding_rate"))
        if mark and indice:
            basi.append(mark / indice - 1)
            ultimo["mark"], ultimo["indice"] = mark, indice
        if f is not None:
            funding.append(f)
            ultimo["funding"] = f
        oi = num(riga.get("open_interest"))
        if oi is not None:
            ultimo["oi"] = oi
    if not basi and not funding:
        return {"stato": "vuoto", "righe": n}
    return {
        "stato": "ok", "righe": n,
        "base_media": f"{100 * sum(basi) / len(basi):.6f}" if basi else "",
        "funding_medio": f"{sum(funding) / len(funding):.8f}" if funding else "",
        "funding_ultimo": f"{ultimo['funding']:.8f}" if "funding" in ultimo else "",
        "mark_ultimo": ultimo.get("mark", ""), "indice_ultimo": ultimo.get("indice", ""),
        "open_interest_ultimo": ultimo.get("oi", ""),
    }


def leggi_tabella():
    if not os.path.exists(TABELLA):
        return []
    with open(TABELLA) as f:
        return list(csv.DictReader(f))


def salva(righe):
    os.makedirs(os.path.dirname(TABELLA), exist_ok=True)
    unici = {(r["data"], r["borsa"], r["simbolo"]): r for r in righe}
    with open(TABELLA, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNE)
        w.writeheader()
        w.writerows(sorted(unici.values(), key=lambda r: (r["data"], r["borsa"], r["simbolo"])))


def mancanti(righe):
    presenti = {(r["data"], r["borsa"], r["simbolo"]) for r in righe}
    out, g = [], PRIMO_GIORNO
    while g <= ULTIMO_GIORNO:
        for borsa, simbolo in CONTRATTI:
            if (str(g), borsa, simbolo) not in presenti:
                out.append((g, borsa, simbolo))
        g = date(g.year + g.month // 12, g.month % 12 + 1, 1)
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--mancanti", type=int, default=40)
    arg = a.parse_args()
    righe = leggi_tabella()
    lista = mancanti(righe)
    print(f"File mancanti: {len(lista)}; in questo avvio al massimo {arg.mancanti}", flush=True)
    for giorno, borsa, simbolo in lista[:arg.mancanti]:
        try:
            contenuto = scarica(borsa, simbolo, giorno)
        except Bloccato:
            print(f"{giorno} {borsa} {simbolo}: Tardis blocca (429), mi fermo", flush=True)
            break
        m = {"stato": "assente", "righe": 0} if contenuto is None else misure(contenuto)
        righe.append({"data": str(giorno), "borsa": borsa, "simbolo": simbolo, **m})
        print(f"{giorno} {borsa} {simbolo}: {m}", flush=True)
        salva(righe)
        time.sleep(3)
    print(f"File ancora mancanti: {len(mancanti(leggi_tabella()))}", flush=True)


if __name__ == "__main__":
    main()
