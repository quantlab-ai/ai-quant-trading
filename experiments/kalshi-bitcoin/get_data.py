"""Step 1: download Bitcoin prices (CCXT) and Kalshi's daily 5pm ET Bitcoin markets."""
import datetime as dt, json, time, urllib.error, urllib.parse, urllib.request
from concurrent.futures import ThreadPoolExecutor
from zoneinfo import ZoneInfo
import ccxt, pandas as pd

LAST_DAY, DAYS = dt.date(2026, 12, 23), 30
API = "https://api.elections.kalshi.com/trade-api/v2"
ET, UTC = ZoneInfo("America/New_York"), dt.timezone.utc

def get(path, **q):
    url = API + path + ("?" + urllib.parse.urlencode(q) if q else "")
    for i in range(7):
        try:
            return json.load(urllib.request.urlopen(url, timeout=30))
        except urllib.error.HTTPError as e:
            if e.code != 429 and e.code < 500: raise
            time.sleep(2 ** i / 2)
    raise RuntimeError(url)

def quotes(tickers, ts):
    """Best bid and ask for each market at the end of its last 1-minute candle at or before ts."""
    out = {}
    for i in range(0, len(tickers), 100):
        r = get("/markets/candlesticks", market_tickers=",".join(tickers[i:i + 100]), start_ts=ts - 1800, end_ts=ts, period_interval=1)
        for m in r["markets"]:
            c = [x for x in m["candlesticks"] if x["end_period_ts"] <= ts]
            if c: out[m["market_ticker"]] = (float(c[-1]["yes_bid"]["close_dollars"]), float(c[-1]["yes_ask"]["close_dollars"]), c[-1]["end_period_ts"])
    return out

def one_day(day):
    settle = dt.datetime(day.year, day.month, day.day, 17, tzinfo=ET)
    decide = settle - dt.timedelta(hours=24)
    ev = f"KXBTCD-{day:%y%b%d}17".upper()
    ms = get("/markets", event_ticker=ev, limit=1000)["markets"]
    ms = [m for m in ms if m["strike_type"] == "greater" and m["result"] in ("yes", "no")]
    qs = quotes([m["ticker"] for m in ms], int(decide.timestamp()) + 300)
    rows = []
    for m in ms:
        bid, ask, at = qs.get(m["ticker"], (None, None, None))
        rows.append(dict(day=day.isoformat(), ticker=m["ticker"], strike=m["floor_strike"], bid=bid, ask=ask, quoted=at,
                         yes=int(m["result"] == "yes"), settle=float(m["expiration_value"]),
                         decide=decide.astimezone(UTC).isoformat(), open=m["open_time"], volume=float(m["volume_fp"])))
    print(day, len(rows), "price levels", flush=True)
    return rows

if __name__ == "__main__":
    days = [LAST_DAY - dt.timedelta(days=i) for i in range(DAYS)][::-1]
    ex = ccxt.coinbaseexchange({"enableRateLimit": True})
    t = int(dt.datetime.combine(days[0] - dt.timedelta(days=50), dt.time(), UTC).timestamp() * 1000)
    end = int(dt.datetime.combine(LAST_DAY + dt.timedelta(days=1), dt.time(), UTC).timestamp() * 1000)
    bars = []
    while t < end:
        b = ex.fetch_ohlcv("BTC/USD", "1h", since=t, limit=300)
        bars += b; t += 300 * 3600 * 1000
    px = pd.DataFrame(bars, columns=["ts", "open", "high", "low", "close", "volume"]).drop_duplicates("ts").sort_values("ts")
    px["start"] = pd.to_datetime(px.ts, unit="ms", utc=True)
    px = px[px.ts < end]
    px.to_parquet("data/btc_hourly.parquet")
    print("hourly bars", len(px), px.start.min(), px.start.max(), "gaps", int((px.ts.diff().dropna() != 3600000).sum()))
    with ThreadPoolExecutor(4) as p:
        k = pd.DataFrame([r for d in p.map(one_day, days) for r in d])
    k.to_parquet("data/kalshi.parquet")
    print(len(k), "markets", k.day.nunique(), "days; missing quotes:", int(k.ask.isna().sum()))
