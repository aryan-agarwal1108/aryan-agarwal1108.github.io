"""SURVIVORS-ONLY pilot download (Phase 0). Not for training: it only sees
companies still listed today. Random order, resumable, so a partial run is a
random sample of today's listings."""
import csv, io, json, random, re, sys, threading, time, tomllib
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import numpy as np, pandas as pd, requests

ROOT = Path(__file__).resolve().parents[1]
DATA, CFG = ROOT / "data", tomllib.loads((ROOT / "config.toml").read_text())
NOT_COMMON = re.compile(
    r"\b(warrants?|units?|rights?|preferred|pfd|depositary|notes?|debentures?|bonds?|etf|etn|fund|trust units?"
    r"|acquisition (corp|inc|co|ltd|limited|company|holdings)\w*|blank check|spac)\b|%", re.I)
EXCH = {"NYSE", "NASDAQ", "NYSE MKT", "NYSE AMERICAN", "AMEX"}


def common(r):
    return (r["assetType"] == "Stock" and r["exchange"].upper() in EXCH
            and re.fullmatch(r"[A-Z]{1,5}(-[AB])?", r["symbol"]) is not None
            and not NOT_COMMON.search(r["name"] or "")
            and not (len(r["symbol"]) == 5 and r["symbol"][-1] in "WUR"))


def listing():
    f = DATA / "active_now.csv"
    if not f.exists():
        r = requests.get("https://www.alphavantage.co/query",
                         params=dict(function="LISTING_STATUS", apikey="demo"), timeout=60)
        r.raise_for_status()
        if not r.text.startswith("symbol,"):
            sys.exit("listing unavailable: " + r.text[:200])
        f.write_text(r.text)
    return list(csv.DictReader(io.StringIO(f.read_text())))


def main():
    syms = sorted(r["symbol"] for r in listing() if common(r))
    random.Random(7).shuffle(syms)
    out = DATA / "px"; out.mkdir(exist_ok=True)
    print(len(syms), "common stocks listed today", flush=True)
    p1 = int(pd.Timestamp(CFG["pilot"]["start"]).timestamp()); now = int(time.time())
    stop, log = threading.Event(), {}

    def get(sym):
        f = out / f"{sym}.npz"
        if f.exists() or stop.is_set():
            return
        for wait in (2, 10, 30):
            r = requests.get(f"https://query1.finance.yahoo.com/v8/finance/chart/{sym}",
                             params=dict(period1=p1, period2=now, interval="1d", events="split"),
                             headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
            if r.status_code != 429:
                break
            time.sleep(wait)
        else:
            stop.set(); print("rate limited, stopping", flush=True); return
        if not r.ok:
            log[sym] = r.status_code; return
        x = r.json()["chart"]["result"][0]
        if not x.get("timestamp"):
            log[sym] = "empty"; return
        q = x["indicators"]["quote"][0]
        a = np.array([[np.nan if v is None else v for v in q[k]]
                      for k in ("open", "high", "low", "close", "volume")], float)
        sp = x.get("events", {}).get("splits", {}).values()
        np.savez_compressed(f, day=np.array(x["timestamp"]) // 86400, px=a.astype("f4"),
                            split_day=[s["date"] // 86400 for s in sp],
                            split=[s["numerator"] / s["denominator"] for s in sp],
                            name=x["meta"].get("longName") or "")

    def safe(s):
        try: get(s)
        except Exception as e: log[s] = repr(e)[:80]

    t = time.time()
    with ThreadPoolExecutor(CFG["pilot"]["workers"]) as ex:
        for i, _ in enumerate(ex.map(safe, syms), 1):
            if i % 250 == 0: print(i, f"{time.time()-t:.0f}s", len(log), "failed", flush=True)
    (DATA / "failed.json").write_text(json.dumps(log))
    print("done", f"{time.time()-t:.0f}s", len(log), "failed")


if __name__ == "__main__":
    main()
