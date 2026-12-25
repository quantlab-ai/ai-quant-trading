"""Step 2: each tool forecasts Bitcoin 24 hours ahead, once a day.
Usage: python forecast.py kronos|timesfm|chronos|baseline [first day, for example 2025-11-01]
Output: data/f_<tool>.parquet (or y_<tool>.parquet for the longer test) with 999 quantiles of the price at settlement."""
import datetime as dt, sys, time
from zoneinfo import ZoneInfo
import numpy as np, pandas as pd
from get_data import LAST_DAY, DAYS

H = 24
Q = np.arange(1, 1000) / 1000
YEAR = len(sys.argv) > 2
px = pd.read_parquet("data/btc_hourly_year.parquet" if YEAR else "data/btc_hourly.parquet").set_index("start")
px = px.reindex(pd.date_range(px.index.min(), px.index.max(), freq="h")).ffill()  # a few missing hours
if YEAR: DAYS = (LAST_DAY - dt.date.fromisoformat(sys.argv[2])).days + 1
days = [LAST_DAY - dt.timedelta(days=i) for i in range(DAYS)][::-1]
decide = [pd.Timestamp(dt.datetime(d.year, d.month, d.day, 17, tzinfo=ZoneInfo("America/New_York")) - dt.timedelta(hours=24)).tz_convert("UTC") for d in days]

def past(t, n):
    """The last n finished hourly bars at time t. Bars are labelled by start, so the last one starts an hour before t."""
    x = px[px.index < t].tail(n)
    assert len(x) == n and x.index[-1] + pd.Timedelta(hours=1) == t
    return x

def spread_quantiles(levels, values):
    """Turn a tool's few quantiles into 999, with normal tails beyond the outermost ones."""
    from scipy.stats import norm
    z, v = norm.ppf(levels), np.maximum.accumulate(values)
    zq = norm.ppf(Q)
    out = np.interp(zq, z, v)
    mid = np.interp(0, z, v)
    lo, hi = zq < z[0], zq > z[-1]
    out[lo] = mid + (v[0] - mid) * zq[lo] / z[0]
    out[hi] = mid + (v[-1] - mid) * zq[hi] / z[-1]
    return out

def kronos(paths=500, top_p=0.9):
    import torch
    from fast_kronos import load, final_prices
    torch.manual_seed(0)
    model, tok = load()
    out = []
    for t in decide:
        x = past(t, 400)
        ends = final_prices(model, tok, x, pd.Series(x.index), pd.Series(pd.date_range(t, periods=H, freq="h")), paths, top_p)
        out.append(np.quantile(ends, Q)); print(t, round(x.close.iloc[-1]), round(np.median(ends)), round(np.std(ends)), flush=True)
    return out

def timesfm():
    import timesfm as tf
    m = tf.TimesFM_2p5_200M_torch.from_pretrained("google/timesfm-2.5-200m-pytorch")
    m.compile(tf.ForecastConfig(max_context=1024, max_horizon=128, normalize_inputs=True, use_continuous_quantile_head=True, fix_quantile_crossing=True))
    _, q = m.forecast(horizon=H, inputs=[past(t, 1024).close.to_numpy() for t in decide])
    return [spread_quantiles(np.arange(1, 10) / 10, x[H - 1, 1:]) for x in q]  # column 0 is the mean

def chronos():
    import torch
    from chronos import Chronos2Pipeline
    lv = [0.01, 0.05, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 0.95, 0.99]
    m = Chronos2Pipeline.from_pretrained("amazon/chronos-2", device_map="cpu")
    q, _ = m.predict_quantiles([torch.tensor(past(t, 1024).close.to_numpy(), dtype=torch.float32) for t in decide], prediction_length=H, quantile_levels=lv)
    return [spread_quantiles(lv, x[0, H - 1].numpy()) for x in q]

def baseline():
    from scipy.stats import norm
    from statsforecast.models import RandomWalkWithDrift, Naive
    out = []
    for t in decide:
        r = Naive().forecast(np.log(past(t, 720).close.to_numpy()), h=H, level=[80])
        mu = r["mean"][-1]; hi = r.get("hi-80", r.get("fitted-hi-80"))[-1]
        out.append(np.exp(mu + (hi - mu) / norm.ppf(0.9) * norm.ppf(Q)))
    return out

if __name__ == "__main__":
    name = sys.argv[1]; t0 = time.time()
    out = {"kronos": kronos, "timesfm": timesfm, "chronos": chronos, "baseline": baseline,
           "kronos_full": lambda: kronos(top_p=1.0)}[name]()
    f = pd.DataFrame(np.array(out), columns=[f"q{i}" for i in range(1, 1000)], index=[d.isoformat() for d in days])
    f.to_parquet(f"data/{'y' if YEAR else 'f'}_{name}.parquet")
    spot = np.array([past(t, 1).close.iloc[0] for t in decide])
    print(name, f"{time.time()-t0:.0f}s", "median move %", np.round((f.q500.values / spot - 1).mean() * 100, 2),
          "80% band width %", np.round(((f.q900 - f.q100).values / spot).mean() * 100, 2))
