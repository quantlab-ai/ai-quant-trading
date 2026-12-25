"""TradingAgents (v0.7.1, Qwen3 8B through Ollama) on each test day.

The agents debate as shipped and end with a rating (Buy, Overweight, Hold, Underweight, Sell), which score.py
turns into bets. Daily price bars are rebuilt to end at the hour the bets are placed,
so the agents never see the rest of that day."""
import datetime as dt, json, os, sys, time
from zoneinfo import ZoneInfo
import pandas as pd, yfinance as yf

MODEL = "qwen3:8b"
hours = pd.read_parquet("data/btc_hourly_year.parquet").set_index("start").drop(columns="ts")
hours = hours.reindex(pd.date_range(hours.index.min(), hours.index.max(), freq="h")).ffill()
local = hours.index.tz_convert(ZoneInfo("America/New_York")).tz_localize(None)
label = (local + pd.Timedelta(hours=7)).normalize()          # 5pm to 5pm ET, labelled by the day it ends
g = hours.groupby(label)
bars = pd.DataFrame({"Open": g.open.first(), "High": g.high.max(), "Low": g.low.min(), "Close": g.close.last(), "Volume": g.volume.sum()})[g.size() >= 23]
bars.index.name = "Date"
NOW = [None]                                                  # the day being tested

class Ticker:                                                 # stands in for yfinance: same bars, never past NOW
    def __init__(self, symbol): self.symbol = symbol
    def history(self, start=None, end=None, **_):
        x = bars[bars.index <= NOW[0]]
        if start: x = x[x.index >= pd.Timestamp(start)]
        if end: x = x[x.index < pd.Timestamp(end)]
        return x.copy()
    @property
    def info(self): return {}
    def get_news(self, *a, **k): return []
yf.Ticker = Ticker

from tradingagents.default_config import DEFAULT_CONFIG
from tradingagents.graph.trading_graph import TradingAgentsGraph

def one(day):
    """day is the settlement day; bets are placed 24 hours earlier."""
    out = f"data/ta/{day}.json"
    if os.path.exists(out): return
    d = day - dt.timedelta(days=1); NOW[0] = pd.Timestamp(d); t0 = time.time()
    base = os.path.abspath(f"data/ta/work/{d}")
    cfg = dict(DEFAULT_CONFIG, llm_provider="ollama", quick_think_llm=MODEL, deep_think_llm=MODEL, temperature=0.6,
               results_dir=base, data_cache_dir=base + "/cache", memory_log_path=base + "/memory.md")
    ta = TradingAgentsGraph(selected_analysts=["market"], config=cfg)
    state, rating = ta.propagate("BTC-USD", d.isoformat(), asset_type="crypto")
    p = float(bars.Close[NOW[0]])
    json.dump(dict(day=day.isoformat(), rating=str(rating), price=p, secs=round(time.time() - t0), report=state["market_report"],
                   plan=state["investment_plan"], decision=state["final_trade_decision"]), open(out, "w"))
    print(day, rating, round(p), f"{time.time()-t0:.0f}s", flush=True)

if __name__ == "__main__":
    os.makedirs("data/ta/work", exist_ok=True)
    last, n = dt.date.fromisoformat(sys.argv[1]), int(sys.argv[2])
    for i in list(range(n)) * 2:        # second pass retries any day that failed
        d = last - dt.timedelta(days=i)
        try: one(d)
        except Exception as e: print(d, "FAILED", type(e).__name__, str(e)[:300], flush=True)
