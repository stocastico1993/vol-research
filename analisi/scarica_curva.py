"""
Ricerca 2: curva della volatilita' e skew di BTC ed ETH alle 01:00 UTC del primo di ogni mese, dai file
gratuiti options_chain di Tardis.dev (Deribit). Definizioni in IPOTESI_RICERCA2.md.

Per ogni scadenza: IV ATM = media delle mark IV di call e put sullo strike piu' vicino al forward.
IV a 7, 30 e 90 giorni: interpolazione lineare della varianza totale (IV^2 x tempo) tra le scadenze.
Skew a 30 giorni: IV della put con delta piu' vicino a -0,25 meno IV della call con delta piu' vicino
a +0,25, sulla scadenza piu' vicina a 30 giorni.

Il file options_chain e' ordinato per tempo: si legge solo fino alle 01:10, quindi si scarica poco.
L'accesso gratuito blocca dopo circa 20 richieste: al primo 429 lo script si ferma e salva quello
che ha. Solo libreria standard.

Uso (dalla cartella principale del repo):
    python3 analisi/scarica_curva.py --mancanti 12      # i prossimi 12 mesi che mancano
    python3 analisi/scarica_curva.py --mesi 2024-06-01  # mesi indicati
"""
import argparse
import csv
import gzip
import io
import math
import os
import statistics
import time
import urllib.error
import urllib.request
from datetime import date, datetime, timedelta, timezone

URL = "https://datasets.tardis.dev/v1/deribit/options_chain/{d:%Y/%m/%d}/OPTIONS.csv.gz"
TABELLA = "data/curva_primi_del_mese.csv"
PRIMO_GIORNO = date(2020, 3, 1)
ULTIMO_GIORNO = date(2026, 11, 1)       # gli stessi 81 mesi della ricerca 1
ORA_FOTO = 1
MARGINE_LETTURA = timedelta(minutes=10)
DURATE = (7, 30, 90)
DELTA_SKEW = 0.25
TOLLERANZA_DELTA = 0.10                 # oltre questa distanza dal delta voluto lo skew resta vuoto
COLONNE = ["data", "asset", "spot", "n_scadenze", "n_opzioni", "iv7", "iv30", "iv90", "pendenza",
           "skew30", "delta_put", "delta_call", "giorni_skew"]


class Bloccato(Exception):
    """Tardis risponde 429: troppe richieste."""


def apri(giorno):
    req = urllib.request.Request(URL.format(d=giorno), headers={"User-Agent": "vol-research"})
    for tentativo in range(3):
        try:
            risposta = urllib.request.urlopen(req, timeout=120)
            return risposta, io.TextIOWrapper(gzip.GzipFile(fileobj=risposta), encoding="utf-8")
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None, None
            if e.code == 429:
                raise Bloccato(str(e))
            errore = e
        except Exception as e:
            errore = e
        time.sleep(10 * (tentativo + 1))
    raise errore


def foto(giorno):
    """Ultimo stato di ogni opzione con timestamp <= 01:00 UTC."""
    ora = datetime(giorno.year, giorno.month, giorno.day, ORA_FOTO, tzinfo=timezone.utc)
    limite, stop = int(ora.timestamp() * 1e6), int((ora + MARGINE_LETTURA).timestamp() * 1e6)
    risposta, f = apri(giorno)
    if f is None:
        return None, ora
    nomi = f.readline().strip().split(",")
    servono = ["symbol", "timestamp", "local_timestamp", "type", "strike_price", "expiration",
               "mark_iv", "underlying_price", "delta"]
    mancanti = [c for c in servono if c not in nomi]
    if mancanti:
        raise SystemExit(f"options_chain: colonne mancanti {mancanti}. Trovate: {nomi}")
    c = {k: nomi.index(k) for k in servono}
    stato = {}
    for riga in f:
        v = riga.rstrip("\n").split(",")
        if int(v[c["local_timestamp"]]) > stop:
            break
        if int(v[c["timestamp"]]) <= limite:
            stato[v[c["symbol"]]] = v
    risposta.close()
    return (c, stato), ora


def num(x):
    try:
        return float(x)
    except ValueError:
        return None


def misure(c, stato, asset, ora):
    opzioni = []
    for s, v in stato.items():
        if not s.startswith(asset + "-"):
            continue
        iv, S, K, d = num(v[c["mark_iv"]]), num(v[c["underlying_price"]]), num(v[c["strike_price"]]), num(v[c["delta"]])
        anni = (datetime.fromtimestamp(int(v[c["expiration"]]) / 1e6, timezone.utc) - ora).total_seconds() / 86400 / 365
        if iv and iv > 0 and S and S > 0 and K and anni > 0:
            opzioni.append({"scad": anni, "tipo": v[c["type"]].lower()[0], "K": K, "S": S, "iv": iv, "delta": d})
    if not opzioni:
        return None
    if statistics.median(o["iv"] for o in opzioni) < 5:      # frazione invece di percento
        for o in opzioni:
            o["iv"] *= 100

    scadenze = {}
    for o in opzioni:
        scadenze.setdefault(o["scad"], []).append(o)
    curva = []                                                # (anni, IV ATM)
    for anni, gruppo in sorted(scadenze.items()):
        F = statistics.median(o["S"] for o in gruppo)
        K = min({o["K"] for o in gruppo}, key=lambda k: abs(k - F))
        ivs = [o["iv"] for o in gruppo if o["K"] == K]
        curva.append((anni, sum(ivs) / len(ivs)))

    def iv_a(giorni):
        T = giorni / 365
        if T <= curva[0][0]:
            return curva[0][1]
        if T >= curva[-1][0]:
            return curva[-1][1]
        for (t1, v1), (t2, v2) in zip(curva, curva[1:]):
            if t1 <= T <= t2:
                w = v1 ** 2 * t1 + (v2 ** 2 * t2 - v1 ** 2 * t1) * (T - t1) / (t2 - t1)
                return math.sqrt(w / T)

    iv = {g: iv_a(g) for g in DURATE}
    scad30 = min(scadenze, key=lambda a: abs(a * 365 - 30))
    con_delta = [o for o in scadenze[scad30] if o["delta"] is not None]
    put = min((o for o in con_delta if o["tipo"] == "p"), key=lambda o: abs(o["delta"] + DELTA_SKEW), default=None)
    call = min((o for o in con_delta if o["tipo"] == "c"), key=lambda o: abs(o["delta"] - DELTA_SKEW), default=None)
    skew = None
    if put and call and abs(put["delta"] + DELTA_SKEW) <= TOLLERANZA_DELTA and abs(call["delta"] - DELTA_SKEW) <= TOLLERANZA_DELTA:
        skew = put["iv"] - call["iv"]
    return {"spot": round(statistics.median(o["S"] for o in scadenze[min(scadenze)]), 2),
            "n_scadenze": len(curva), "n_opzioni": len(opzioni),
            "iv7": round(iv[7], 3), "iv30": round(iv[30], 3), "iv90": round(iv[90], 3),
            "pendenza": round(iv[7] - iv[90], 3), "skew30": "" if skew is None else round(skew, 3),
            "delta_put": "" if put is None else put["delta"], "delta_call": "" if call is None else call["delta"],
            "giorni_skew": round(scad30 * 365, 1)}


def leggi_tabella():
    if not os.path.exists(TABELLA):
        return []
    with open(TABELLA) as f:
        return list(csv.DictReader(f))


def salva(righe):
    os.makedirs(os.path.dirname(TABELLA), exist_ok=True)
    righe = sorted({(r["data"], r["asset"]): r for r in righe}.values(), key=lambda r: (r["data"], r["asset"]))
    with open(TABELLA, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=COLONNE)
        w.writeheader()
        w.writerows(righe)


def mesi_mancanti(righe):
    presenti = {(r["data"], r["asset"]) for r in righe}
    out, g = [], PRIMO_GIORNO
    while g <= ULTIMO_GIORNO:
        if (str(g), "BTC") not in presenti or (str(g), "ETH") not in presenti:
            out.append(g)
        g = date(g.year + g.month // 12, g.month % 12 + 1, 1)
    return out


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--mancanti", type=int)
    a.add_argument("--mesi", nargs="*", default=[])
    arg = a.parse_args()
    righe = leggi_tabella()
    mancanti = mesi_mancanti(righe)
    giorni = [date.fromisoformat(m) for m in arg.mesi] or mancanti[:arg.mancanti or 0]
    print(f"Mesi mancanti: {len(mancanti)}; in questo avvio: {[str(g) for g in giorni]}", flush=True)
    for giorno in giorni:
        try:
            dati, ora = foto(giorno)
        except Bloccato:
            print(f"{giorno}: Tardis blocca (429), mi fermo e riprovo al prossimo avvio", flush=True)
            break
        if dati is None:
            print(f"{giorno}: options_chain non disponibile", flush=True)
            continue
        for asset in ["BTC", "ETH"]:
            m = misure(*dati, asset, ora)
            if m:
                righe.append({"data": str(giorno), "asset": asset, **m})
                print(f"{giorno} {asset}: {m}", flush=True)
        salva(righe)                       # salva dopo ogni mese
        time.sleep(5)
    print(f"Mesi ancora mancanti: {len(mesi_mancanti(leggi_tabella()))}", flush=True)


if __name__ == "__main__":
    main()
