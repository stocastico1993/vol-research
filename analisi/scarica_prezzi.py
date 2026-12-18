"""
Scarica i prezzi giornalieri (UTC) da Bitstamp, API pubblica, dal 01/12/2015 a oggi.

Uso (dalla cartella principale del repo):
    python3 analisi/scarica_prezzi.py btc eth
"""
import csv
import json
import sys
import time
import urllib.request
from datetime import datetime, timezone

URL = "https://www.bitstamp.net/api/v2/ohlc/{coppia}/?step=86400&limit=1000&start={start}"
INIZIO = datetime(2015, 12, 1, tzinfo=timezone.utc)


def scarica(asset):
    giorni, start, fine = {}, int(INIZIO.timestamp()), int(time.time())
    while start < fine:
        req = urllib.request.Request(URL.format(coppia=f"{asset}usd", start=start),
                                     headers={"User-Agent": "vol-research"})
        righe = json.load(urllib.request.urlopen(req, timeout=60))["data"]["ohlc"]
        if not righe:
            break
        for r in righe:
            giorni[int(r["timestamp"])] = r
        start = int(righe[-1]["timestamp"]) + 86400
        time.sleep(1)
    percorso = f"data/{asset}_giornaliero.csv"
    with open(percorso, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["date", "open", "high", "low", "close", "volume"])
        for ts in sorted(giorni):
            r = giorni[ts]
            w.writerow([datetime.fromtimestamp(ts, timezone.utc).date(), r["open"], r["high"], r["low"],
                        r["close"], r["volume"]])
    print(f"{percorso}: {len(giorni)} giorni")


if __name__ == "__main__":
    for a in sys.argv[1:] or ["btc", "eth"]:
        scarica(a.lower())
