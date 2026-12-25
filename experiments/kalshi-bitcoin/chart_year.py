"""Step 5: draw total profit or loss over the longer test."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as md, pandas as pd
from score import load, bets, NAMES
from chart_style import INK, SOFT, GRID, COL

k = load(year=True); days = sorted(k.day.unique()); x = pd.to_datetime(days); x0 = x[0] - pd.Timedelta(days=1)
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(10, 6), dpi=160); ends = {}
usd = lambda v: ("−" if v < 0 else "") + rf"\${abs(v):,.0f}"
for t in NAMES:
    e = bets(k, t).groupby("day").pnl.sum().reindex(days, fill_value=0).cumsum(); ends[t] = e.iloc[-1]
    ax.plot([x0, *x], [0, *e], color=COL[t], lw=2, solid_capstyle="round", label=NAMES[t], zorder=3)
    ax.plot(x[-1], ends[t], "o", ms=7, color=COL[t], mec="white", mew=1.5, zorder=4, clip_on=False)
ax.axhline(0, color=SOFT, lw=1, zorder=2)
lo, hi = ax.get_ylim(); gap = (hi - lo) * 0.052; prev = None
for t in sorted(ends, key=ends.get):
    prev = ends[t] if prev is None else max(ends[t], prev + gap)
    ax.annotate(f"{NAMES[t]}  {usd(ends[t])}", (x[-1], prev), xytext=(12, 0), textcoords="offset points", va="center", color=INK, fontsize=11)
ax.set_xlim(x0, x[-1] + pd.Timedelta(days=3)); ax.grid(axis="y", color=GRID, lw=.8); ax.set_axisbelow(True)
for s in ax.spines.values(): s.set_visible(False)
ax.tick_params(colors=SOFT, length=0, labelsize=10)
ax.yaxis.set_major_formatter(lambda v, _: usd(v)); ax.xaxis.set_major_locator(md.MonthLocator(interval=2)); ax.xaxis.set_major_formatter(md.DateFormatter("%b %Y"))
ax.legend(frameon=False, ncol=4, loc="lower left", bbox_to_anchor=(-0.01, 1.0), fontsize=10, labelcolor=SOFT, handlelength=1.4)
fig.text(0.075, 0.945, "Forecasting tools betting on Bitcoin against Kalshi for 14 months", fontsize=16, weight="bold", color=INK)
fig.text(0.075, 0.905, rf"Total paper profit or loss, {len(days)} days, \$10 a bet with no limit on losses, Kalshi fees included", fontsize=11, color=SOFT)
fig.subplots_adjust(left=0.075, right=0.76, top=0.83, bottom=0.08)
fig.savefig("profit_14_months.png"); print(ends)
