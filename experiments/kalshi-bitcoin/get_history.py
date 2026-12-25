"""Step 1b: the same daily 5pm ET markets from Kalshi's archive, which serves one market at a time.

For each day it starts at the price level nearest Bitcoin's price when the bets are placed and works outwards,
stopping once three levels in a row are priced outside 5-95c."""
import datetime as dt, json, os, sys, threading, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
import ccxt, pandas as pd
from get_data import API, ET, UTC

FIRST, LAST = dt.date(2025, 11, 1), dt.date(2026, 11, 23)
lock, slot = threading.Lock(), [0.0]
from collections import Counter
SEEN = Counter()
def get(path, **q):
    url = API + path + "?" + urllib.parse.urlencode(q)
    for i in range(9):
        with lock:                       # about 3.5 requests a second in total
            slot[0] = max(slot[0] + 0.28, time.time()); wait = slot[0] - time.time()
        time.sleep(max(0, wait))
        try:
            r = json.load(urllib.request.urlopen(url, timeout=30)); SEEN['ok'] += 1; return r
        except urllib.error.HTTPError as e:
            SEEN[e.code] += 1
            if e.code == 404: return {}
            if e.code != 429 and e.code < 500: raise
        except OSError as e: SEEN[type(e).__name__] += 1
        time.sleep(min(2 ** i / 2, 20))
    raise RuntimeError(url)

def quote(m, ts):
    old = m["_old"]
    path = f"/historical/markets/{m['ticker']}/candlesticks" if old else f"/series/KXBTCD/markets/{m['ticker']}/candlesticks"
    c = [x for x in get(path, start_ts=ts - 1800, end_ts=ts, period_interval=1).get("candlesticks", []) if x["end_period_ts"] <= ts]
    if not c: return None, None, None
    f = lambda s: float(s.get("close_dollars") or s.get("close") or "nan")
    return f(c[-1]["yes_bid"]), f(c[-1]["yes_ask"]), c[-1]["end_period_ts"]

def one_day(day, spot_at):
    out = f"data/days/{day}.json"
    if os.path.exists(out): return
    settle = dt.datetime(day.year, day.month, day.day, 17, tzinfo=ET); decide = dt.datetime.combine(day - dt.timedelta(days=1), dt.time(17), ET)
    ts = int(decide.timestamp()); ev = f"KXBTCD-{day:%y%b%d}17".upper(); ms = []
    for old, p in ((True, "/historical/markets"), (False, "/markets")):
        ms = [dict(m, _old=old) for m in get(p, event_ticker=ev, limit=1000).get("markets", []) if m["strike_type"] == "greater" and m["result"] in ("yes", "no")]
        if ms: break
    rows, spot = [], spot_at(ts)
    for side in (sorted((m for m in ms if m["floor_strike"] >= spot), key=lambda m: m["floor_strike"]),
                 sorted((m for m in ms if m["floor_strike"] < spot), key=lambda m: -m["floor_strike"])):
        miss = 0
        for m in side:
            bid, ask, at = quote(m, ts + 300)
            inside = bid is not None and 0.05 <= (bid + ask) / 2 <= 0.95
            miss = 0 if inside else miss + 1
            rows.append(dict(day=day.isoformat(), ticker=m["ticker"], strike=m["floor_strike"], bid=bid, ask=ask, quoted=at, yes=int(m["result"] == "yes"),
                             settle=float(m["expiration_value"] or "nan"), decide=decide.astimezone(UTC).isoformat(), open=m["open_time"], volume=float(m["volume_fp"])))
            if miss == 3: break
    json.dump(rows, open(out, "w")); print(day, len(ms), len(rows), dict(SEEN), flush=True)

if __name__ == "__main__":
    os.makedirs("data/days", exist_ok=True)
    if not os.path.exists("data/btc_hourly_year.parquet"):
        ex = ccxt.coinbaseexchange({"enableRateLimit": True}); bars = []
        t = int(dt.datetime.combine(FIRST - dt.timedelta(days=50), dt.time(), UTC).timestamp() * 1000); end = int(dt.datetime(2026, 12, 24, tzinfo=UTC).timestamp() * 1000)
        while t < end: bars += ex.fetch_ohlcv("BTC/USD", "1h", since=t, limit=300); t += 300 * 3600 * 1000
        px = pd.DataFrame(bars, columns=["ts", "open", "high", "low", "close", "volume"]).drop_duplicates("ts").sort_values("ts"); px = px[px.ts < end]
        px["start"] = pd.to_datetime(px.ts, unit="ms", utc=True); px.to_parquet("data/btc_hourly_year.parquet")
        print("hours", len(px), "missing", int((px.ts.diff().dropna() / 3600000 - 1).sum()), flush=True)
    px = pd.read_parquet("data/btc_hourly_year.parquet"); closes = dict(zip(px.ts // 1000, px.close))
    spot_at = lambda ts: next(closes[ts - 3600 * i] for i in range(1, 9) if ts - 3600 * i in closes)
    days = [FIRST + dt.timedelta(days=i) for i in range((LAST - FIRST).days + 1)][::-1]
    with ThreadPoolExecutor(12) as p: list(p.map(lambda d: one_day(d, spot_at), days))
    print("done")
