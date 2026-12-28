"""SURVIVORS-ONLY base-rate estimate (Phase 0). See PHASE0.md for why these
numbers must not be used for training or as a performance benchmark."""
import json, re, time
from multiprocessing import Pool
from pathlib import Path
import numpy as np, pandas as pd
from .labels import eligible, make_labels, raw_from_adjusted
from .pilot_download import CFG, DATA

DROP = re.compile(r"\b(inc|incorporated|corp|corporation|co|company|ltd|limited|plc|holdings?|group|the|lp|llc|sa|nv|ag|class [a-c]|de|md|nv)\b")


def norm(s):
    s = re.sub(r"\s-\s.*|/.*", "", s.lower())
    return re.sub(r"\s+", "", DROP.sub("", re.sub(r"[^a-z0-9 ]", " ", s.replace(".", ""))))


def shares_table():
    """SEC cover-page share counts keyed by normalised company name. Names used by
    more than one filer are dropped rather than guessed."""
    rows, owner, clash = {}, {}, set()
    for f in sorted((DATA / "sec").glob("*.json")):
        for d in json.loads(f.read_text())["data"]:
            k = norm(d["entityName"])
            if owner.setdefault(k, d["cik"]) != d["cik"]: clash.add(k)
            if d["val"] > 0: rows.setdefault(k, {})[d["end"]] = d["val"]
    return {k: sorted(v.items()) for k, v in rows.items() if k and k not in clash}


def one(f):
    z = np.load(f)
    df = pd.DataFrame(z["px"].astype(float).T, columns=["open", "high", "low", "close", "volume"],
                      index=pd.to_datetime(z["day"], unit="D"))
    df = df[~df.index.duplicated()].dropna()
    df = df[(df[["open", "high", "low", "close"]] > 0).all(axis=1)]
    if len(df) < 150: return None
    sp = dict(zip(pd.to_datetime(z["split_day"], unit="D"), z["split"]))
    df["raw_close"] = raw_from_adjusted(df["close"], df.index, sp)
    ok = eligible(df, CFG["universe"])
    y = make_labels(df, CFG["label"])
    # An overnight jump of 2.5x+ is either real news or an unrecorded reverse split.
    gap = (df["open"] / df["close"].shift(1)).to_numpy()
    y["gap"] = pd.Series(gap, df.index)[::-1].rolling(21, min_periods=1).max()[::-1].shift(-2)
    y["raw_close"] = df["raw_close"]
    y["vol"] = np.log(df["close"]).diff().rolling(63).std()
    s = SH.get(norm(str(z["name"])))
    if s:
        end = pd.to_datetime([a for a, _ in s])
        n = np.array([v for _, v in s], float)
        for d, r in sp.items(): n[end < d] *= r         # into today's share units
        i = np.searchsorted((end + pd.Timedelta("30D")).values, df.index.values, "right") - 1
        age = (df.index.values - end.values[np.clip(i, 0, None)]) / np.timedelta64(1, "D")
        y["mcap"] = np.where((i >= 0) & (age < 250), n[np.clip(i, 0, None)] * df["close"], np.nan)
    else: y["mcap"] = np.nan
    y = y[ok & y["y_touch"].notna()]
    y["sym"] = f.stem
    return y


def summary(d, by):
    # A cluster is one stock's run of overlapping windows, so it is the honest count.
    g = d.groupby(by, observed=True)
    r = g.agg(stock_days=("y_touch", "size"), stocks=("sym", "nunique"), touch=("y_touch", "mean"),
              close=("y_close", "mean"), half=("y_half", "mean"), median_ret=("fwd_ret", "median"),
              mean_ret=("fwd_ret", "mean"))
    r["episodes"] = d[d.new_ep].groupby(by, observed=True).size()
    for c in ("touch", "close", "half", "median_ret", "mean_ret"): r[c] = (100 * r[c]).round(2)
    return r


def quarter_ci(d, col, n=2000):
    """Block bootstrap over calendar quarters."""
    g = d.groupby(d.index.to_period("Q"))[col].agg(["sum", "size"]).to_numpy(float)
    i = np.random.default_rng(0).integers(0, len(g), (n, len(g)))
    s = g[i].sum(axis=1)
    return np.round(100 * np.percentile(s[:, 0] / s[:, 1], [2.5, 97.5]), 2)


SH = {}
def _init(s): SH.update(s)


def main():
    t = time.time(); sh = shares_table()
    files = sorted((DATA / "px").glob("*.npz"))
    with Pool(4, _init, (sh,)) as p:
        d = pd.concat([x for x in p.imap_unordered(one, files, 20) if x is not None and len(x)]).sort_index()
    d.index.name = "date"
    e = d[d.y_touch == 1].reset_index()[["sym", "date"]].sort_values(["sym", "date"])
    e["new"] = (e.groupby("sym")["date"].diff() > pd.Timedelta("31D")) | (e["sym"] != e["sym"].shift())
    key = pd.MultiIndex.from_frame(e[e.new][["sym", "date"]])
    d["new_ep"] = pd.MultiIndex.from_arrays([d["sym"], d.index]).isin(key)
    d["year"] = d.index.year
    d["price"] = pd.cut(d.raw_close, [0, 1, 2, 5, 10.01], labels=["0.50-1", "1-2", "2-5", "5-10"])
    d["cap"] = pd.cut(d.mcap / 1e6, [0, 50, 150, 300, 1000, 1e9], labels=["<50M", "50-150M", "150-300M", "300M-1B", ">1B"]).cat.add_categories("unknown").fillna("unknown")
    d["volq"] = pd.qcut(d.groupby(level=0)["vol"].rank(pct=True), 10, labels=range(1, 11))
    d.to_pickle(DATA / "pilot_rows.pkl")
    pd.set_option("display.width", 200)
    print(f"{len(files)} files, {d.sym.nunique()} stocks ever eligible, {len(d):,} stock-days, {d.index.min().date()}..{d.index.max().date()}")
    for c in ("y_touch", "y_touch_raw", "y_close", "y_half"):
        print(c, f"{100*d[c].mean():.3f}%", "95% CI", quarter_ci(d, c))
    h = d[d.y_touch == 1]
    print("episodes", int(d.new_ep.sum()), "| of touches: still >=2x at day 21", f"{100*h.y_close.mean():.1f}%",
          "| fell 50% first", f"{100*h.stop_first.mean():.1f}%", "| window has a 2.5x+ overnight gap", f"{100*(h.gap>2.5).mean():.1f}%")
    print("cap known for", f"{100*d.mcap.notna().mean():.0f}% of rows")
    for by in ("year", "price", "cap", "volq"): print(summary(d, by).to_string(), "\n")
    print(f"{time.time()-t:.0f}s")


if __name__ == "__main__":
    main()
