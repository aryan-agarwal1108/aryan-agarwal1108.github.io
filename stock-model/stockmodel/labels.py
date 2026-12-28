"""Point-in-time eligibility and forward labels for one security.

Input frame: one row per trading day, ascending, with columns
  open, high, low, close   split-adjusted
  volume                   split-adjusted, so close * volume is true dollar volume
  raw_close                the price actually quoted that day (unadjusted)
"""
import numpy as np
import pandas as pd


def raw_from_adjusted(close, dates, splits):
    """Undo split adjustment. `splits` maps effective date -> new shares per old
    share (2.0 for a 2:1 split, 0.1 for a 1:10 reverse split)."""
    factor = np.ones(len(close))
    dates = pd.DatetimeIndex(dates)
    for day, ratio in splits.items():
        factor[dates < pd.Timestamp(day)] *= ratio
    return np.asarray(close, float) * factor


def eligible(df, cfg):
    """Uses only data up to and including each row's own close."""
    dv = (df["close"] * df["volume"]).rolling(cfg["dv_window"]).median()
    seen = np.arange(1, len(df) + 1)
    return (
        df["raw_close"].between(cfg["min_price"], cfg["max_price"])
        & (dv >= cfg["min_dollar_volume"])
        & (seen >= cfg["min_history"])
    ).to_numpy()


def bad_ticks(df, ratio):
    """Highs far above everything around them, e.g. a misplaced decimal.
    Looks one day ahead, so it may be used for labels but never for features."""
    c = df["close"]
    ref = pd.concat([df["open"], c, c.shift(1), c.shift(-1)], axis=1).max(axis=1)
    return (df["high"] > ratio * ref).to_numpy()


def make_labels(df, cfg, delisted=False, delist_return=None):
    """Label row t with a trade entered at the open of t+1.

    delisted=False: the series just ends at today's date, so incomplete windows
    are unknown (NaN). delisted=True: incomplete windows are real outcomes; the
    position ends at last close * (1 + delist_return).
    """
    h, n = cfg["horizon"], len(df)
    if delist_return is None:
        delist_return = cfg["delist_return"]
    o, hi, lo, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    hi_ok = np.where(bad_ticks(df, cfg["bad_tick_ratio"]), np.maximum(o, c), hi)

    def ahead(x):  # row t -> x[t+1 .. t+h], NaN past the end
        pad = np.concatenate([x[1:], np.full(h, np.nan)])
        return np.lib.stride_tricks.sliding_window_view(pad, h)[:n]

    def first(mask):  # 1-based day of first True, inf if none
        return np.where(mask.any(axis=1), mask.argmax(axis=1) + 1.0, np.inf)

    entry = np.append(o[1:], np.nan)
    good = np.isfinite(entry) & (entry > 0)
    e = np.where(good, entry, np.nan)[:, None]
    H, Hok, L, C = ahead(hi), ahead(hi_ok), ahead(lo), ahead(c)

    with np.errstate(invalid="ignore"):
        t_raw = first(H >= cfg["target"] * e)
        t_hit = first(Hok >= cfg["target"] * e)
        t_stop = first(L <= cfg["stop"] * e)
        worst = np.fmin.reduce(L, axis=1) / e[:, 0] - 1

    full = np.arange(n) + h < n
    exit_ = C[:, -1].copy()
    if delisted and n:
        exit_[~full] = c[-1] * (1 + delist_return)
        worst[~full] = np.fmin(worst[~full], exit_[~full] / e[~full, 0] - 1)
        t_stop = np.where(~full & np.isinf(t_stop) & (exit_ <= cfg["stop"] * e[:, 0]),
                          h, t_stop)
    known = good & (full | delisted)
    fwd = exit_ / e[:, 0] - 1

    out = pd.DataFrame({
        "entry": entry,
        "y_touch": (t_hit <= h).astype(float),
        "y_touch_raw": (t_raw <= h).astype(float),   # no bad-tick filter
        "y_close": (fwd >= cfg["target"] - 1).astype(float),
        "fwd_ret": fwd,
        "worst_ret": worst,                          # lowest point vs entry
        "days_to_target": np.where(np.isinf(t_hit), np.nan, t_hit),
        "y_half": (t_stop <= h).astype(float),
        # A tie counts as the stop first.
        "stop_first": (np.isfinite(t_stop) & (t_stop <= t_hit)).astype(float),
    }, index=df.index)
    out.loc[~known] = np.nan
    return out
