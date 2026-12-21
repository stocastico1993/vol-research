"""
Ricerca 12: scarica dal portale dati aperti della CFTC le posizioni settimanali sul future E-mini S&P 500
(Traders in Financial Futures, solo future). Regole in IPOTESI_RICERCA12.md.

Uso (solo libreria standard):
    python3 analisi/scarica_cot.py
"""
import csv
import json
import os
import urllib.parse
import urllib.request

URL = "https://publicreporting.cftc.gov/resource/gpe5-46if.json"
CODICE = "13874A"
TABELLA = "data/cot_emini_sp500.csv"
CAMPI = ["report_date_as_yyyy_mm_dd", "open_interest_all",
         "dealer_positions_long_all", "dealer_positions_short_all",
         "asset_mgr_positions_long", "asset_mgr_positions_short",
         "lev_money_positions_long", "lev_money_positions_short"]


def main():
    q = urllib.parse.urlencode({"$select": ",".join(CAMPI), "$where": f"cftc_contract_market_code='{CODICE}'",
                                "$order": "report_date_as_yyyy_mm_dd", "$limit": 50000})
    with urllib.request.urlopen(f"{URL}?{q}", timeout=120) as r:
        righe = json.load(r)
    os.makedirs("data", exist_ok=True)
    with open(TABELLA, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["data"] + CAMPI[1:])
        for x in righe:
            w.writerow([x["report_date_as_yyyy_mm_dd"][:10]] + [x.get(c, "") for c in CAMPI[1:]])
    print(f"{len(righe)} settimane: {righe[0]['report_date_as_yyyy_mm_dd'][:10]} .. {righe[-1]['report_date_as_yyyy_mm_dd'][:10]}")


if __name__ == "__main__":
    main()
