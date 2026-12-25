"""Step 3: score each tool's odds against Kalshi's price, then place $10 paper bets with fees."""
import glob, json, sys, numpy as np, pandas as pd

EDGE, STAKE, START = 0.05, 10, 1000
NAMES = {"kronos": "Kronos", "timesfm": "TimesFM", "chronos": "Chronos", "baseline": "Simple baseline"}
Q = np.arange(1, 1000) / 1000

def fee(price, n):
    """Kalshi taker fee: 7% x contracts x price x (1 - price), rounded up to the cent."""
    return np.ceil(7 * n * price * (1 - price) - 1e-9) / 100

def markets(year):
    k = pd.read_parquet("data/kalshi.parquet")
    if year: k = pd.concat([pd.DataFrame([r for f in sorted(glob.glob("data/days/*.json")) for r in json.load(open(f))]), k], ignore_index=True)
    return k.astype({"bid": float, "ask": float}).dropna(subset=["bid", "ask"])

def load(tools=NAMES, year=False):
    k = markets(year)
    k["mid"] = (k.bid + k.ask) / 2
    k = k[(k.bid > 0) & (k.ask < 1) & k.mid.between(0.05, 0.95) & (k.ask - k.bid <= 0.05 + 1e-9)].reset_index(drop=True)
    for t in tools:
        f = pd.read_parquet(f"data/{'y' if year else 'f'}_{t}.parquet")
        k[t] = [1 - np.interp(s, f.loc[d].to_numpy(), Q, left=0, right=1) for d, s in zip(k.day, k.strike)]
    return k

def bets(k, t, edge=EDGE):
    out = []
    for r in k.itertuples():
        p = getattr(r, t)
        for side, price, prob, won in (("yes", r.ask, p, r.yes), ("no", round(1 - r.bid, 4), 1 - p, 1 - r.yes)):
            n = int(STAKE / price)
            if n and prob - price - fee(price, n) / n > edge:
                out.append(dict(day=r.day, strike=r.strike, side=side, price=price, prob=prob, won=won, cost=n * price,
                                fee=fee(price, n), pnl=n * (won - price) - fee(price, n)))
    return pd.DataFrame(out, columns=["day", "strike", "side", "price", "prob", "won", "cost", "fee", "pnl"])

RATING = {"Buy": 80, "Overweight": 40, "Hold": 0, "Underweight": -40, "Sell": -80}

def rating_bets(k):
    """TradingAgents gives a rating, not odds: bet up or down at the price level nearest Bitcoin's price."""
    out = []
    for f in sorted(glob.glob("data/ta/*.json")):
        d = json.load(open(f)); size = RATING.get(d["rating"], 0); g = k[k.day == d["day"]]
        if not size or g.empty: continue
        r = g.loc[(g.strike - d["price"]).abs().idxmin()]
        side, price, won = ("yes", r.ask, r.yes) if size > 0 else ("no", round(1 - r.bid, 4), 1 - r.yes)
        n = int(abs(size) / price)
        out.append(dict(day=d["day"], strike=r.strike, side=side, price=price, prob=np.nan, won=won, cost=n * price, fee=fee(price, n), pnl=n * (won - price) - fee(price, n)))
    return pd.DataFrame(out, columns=["day", "strike", "side", "price", "prob", "won", "cost", "fee", "pnl"])

def boot(x, n=5000):
    """95% range from resampling whole days, since price levels on one day all depend on the same outcome."""
    r = np.random.default_rng(0)
    x = np.asarray(x, float)
    return np.percentile(x[r.integers(0, len(x), (n, len(x)))].mean(1), [2.5, 97.5])

def bankroll(b, days):
    """Money left after each day. If a day's bets cost more than is left, they shrink to fit; under $10, the tool is out."""
    cash, out, bust = START, [], None
    g = {d: (x.cost.sum() + x.fee.sum(), x.pnl.sum()) for d, x in b.groupby("day")}
    for d in days:
        cost, pnl = g.get(d, (0, 0))
        if bust is None and cost:
            cash += pnl * min(1, cash / cost)
            if cash < STAKE: bust = d
        out.append(max(cash, 0))
    return pd.Series(out, days), bust

def summary(k, tools=NAMES):
    days = sorted(k.day.unique()); rows = []
    daily = lambda c: ((k[c] - k.yes) ** 2).groupby(k.day).mean()
    mk = daily("mid")
    rows.append(dict(tool="Kalshi price", error=mk.mean()))
    for t in tools:
        d = daily(t); b = bets(k, t); p = b.groupby("day").pnl.sum().reindex(days, fill_value=0)
        lo, hi = boot(d - mk); pl, ph = boot(p)
        eq, bust = bankroll(b, days)
        rows.append(dict(tool=NAMES.get(t, t), error=d.mean(), gap_lo=lo, gap_hi=hi, days_better=int((d < mk).sum()), bets=len(b), won=b.won.mean(),
                         staked=b.cost.sum(), fees=b.fee.sum(), pnl=p.sum(), pnl_lo=pl * len(days), pnl_hi=ph * len(days), low=eq.min(), final=eq.iloc[-1], broke_on=bust))
    return pd.DataFrame(rows)

if __name__ == "__main__":
    year = "year" in sys.argv
    tools = {t: n for t, n in NAMES.items() if "without" not in sys.argv or t not in sys.argv}
    k = load(tools, year)
    print(k.day.nunique(), "days,", len(k), "price levels, average gap between bid and ask", round((k.ask - k.bid).mean(), 3))
    s = summary(k, tools); print(s.round(3).to_string(index=False)); s.to_csv("data/summary_year.csv" if year else "data/summary.csv", index=False)
