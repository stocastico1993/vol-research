"""
Scarica da FRED (Federal Reserve Bank of St. Louis) le serie giornaliere della ricerca 3 in data/fred/.

Usa curl con la sua identificazione standard: FRED chiude la connessione a client con un nome che
non riconosce.

Uso (dalla cartella principale del repo):
    python3 analisi/scarica_fred.py
"""
import os
import subprocess
import time

URL = "https://fred.stlouisfed.org/graph/fredgraph.csv?id={serie}"
SERIE = ["VXNCLS", "NASDAQ100", "VIXCLS", "SP500", "OVXCLS", "DCOILWTICO", "VXVCLS"]
CARTELLA = "data/fred"


def main():
    os.makedirs(CARTELLA, exist_ok=True)
    for s in SERIE:
        for tentativo in range(4):
            r = subprocess.run(["curl", "-sS", "-m", "120", URL.format(serie=s)], capture_output=True, text=True)
            if r.returncode == 0 and r.stdout.startswith("observation_date"):
                break
            print(f"{s}: tentativo {tentativo + 1} fallito ({r.stderr.strip()[:100]})")
            time.sleep(10 * (tentativo + 1))
        else:
            raise SystemExit(f"{s}: FRED non risponde")
        with open(f"{CARTELLA}/{s}.csv", "w") as f:
            f.write(r.stdout)
        righe = r.stdout.strip().splitlines()
        print(f"{s}: {len(righe) - 1} righe, {righe[1].split(',')[0]} .. {righe[-1].split(',')[0]}")
        time.sleep(1)


if __name__ == "__main__":
    main()
