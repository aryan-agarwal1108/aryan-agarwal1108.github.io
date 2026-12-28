"""All prices here are hand-made test fixtures, not market data."""
import numpy as np
import pandas as pd
import pytest
from stockmodel.labels import bad_ticks, eligible, make_labels, raw_from_adjusted

L = dict(horizon=21, target=2.0, stop=0.5, delist_return=-0.55, bad_tick_ratio=3.0)
U = dict(min_price=.5, max_price=10., min_dollar_volume=5e5, dv_window=20, min_history=126)


def flat(n=200, p=4.0, vol=1e6):
    return pd.DataFrame({k: np.full(n, p) for k in ("open", "high", "low", "close", "raw_close")}
                        | {"volume": np.full(n, vol)}, index=pd.bdate_range("2020-01-01", periods=n))


def put(df, i, **kw):
    for k, v in kw.items():
        df.iloc[i, df.columns.get_loc(k)] = v


def test_window_starts_at_next_open_and_is_21_days():
    df = flat(); put(df, 100, high=8.0)
    y = make_labels(df, L)["y_touch"].to_numpy()
    assert y[100] == 0                      # same-day move is not tradable
    assert y[99] == 1 and y[79] == 1        # day 1 and day 21
    assert y[78] == 0                       # day 22


def test_entry_is_next_open_not_signal_close():
    df = flat(); put(df, 100, open=6.0, high=8.0)
    y = make_labels(df, L)
    assert y["entry"].iloc[99] == 6.0 and y["y_touch"].iloc[99] == 0


def test_tie_counts_as_stop_first():
    df = flat(); put(df, 100, high=8.0, low=2.0)
    assert make_labels(df, L)["stop_first"].iloc[95] == 1


def test_target_before_stop():
    df = flat(); put(df, 100, high=8.0); put(df, 103, low=1.0)
    r = make_labels(df, L).iloc[95]
    assert r.stop_first == 0 and r.y_half == 1 and r.days_to_target == 5


def test_end_of_data_is_unknown_but_delisting_is_an_outcome():
    df = flat()
    live, dead = make_labels(df, L), make_labels(df, L, delisted=True)
    assert live["fwd_ret"].iloc[-21:].isna().all() and live["fwd_ret"].iloc[-22] == 0
    assert dead["fwd_ret"].iloc[-5] == pytest.approx(-0.55)
    assert dead["y_half"].iloc[-5] == 1 and dead["worst_ret"].iloc[-5] == pytest.approx(-0.55)
    assert np.isnan(dead["fwd_ret"].iloc[-1])   # no next open to buy at
    merger = make_labels(df, L, delisted=True, delist_return=0.0)
    assert merger["fwd_ret"].iloc[-5] == 0 and merger["y_half"].iloc[-5] == 0


def test_bad_tick_does_not_create_a_double():
    df = flat(p=10.43); put(df, 100, high=110.05)   # shape of a real error seen in AMR 2003
    y = make_labels(df, L)
    assert bad_ticks(df, 3.0).sum() == 1
    assert y["y_touch"].iloc[95] == 0 and y["y_touch_raw"].iloc[95] == 1


def test_reverse_split_does_not_leak_into_price_filter():
    d = pd.bdate_range("2020-01-01", periods=4)
    raw = raw_from_adjusted([20., 20., 20., 20.], d, {d[2]: 0.1})
    assert raw.tolist() == [2., 2., 20., 20.]


def test_eligibility_ignores_the_future():
    rng = np.random.default_rng(0)
    df = flat(300); df["close"] = df["raw_close"] = 4 * np.exp(rng.normal(0, .05, 300).cumsum())
    a = eligible(df, U)
    assert not a[:125].any()
    assert (a[:200] == eligible(df.iloc[:200], U)).all()


def test_labels_ignore_the_past():
    rng = np.random.default_rng(1)
    df = flat(300)
    for k in ("open", "high", "low", "close"):
        df[k] = 4 * np.exp(rng.normal(0, .05, 300).cumsum())
    pd.testing.assert_frame_equal(make_labels(df, L).iloc[100:], make_labels(df.iloc[99:], L).iloc[1:])
