"""Step 4: draw the bankroll chart."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.dates as md, pandas as pd
from score import load, bets, rating_bets, bankroll, NAMES, START
from chart_style import INK, SOFT, GRID, COL

ALL = {**NAMES, "tradingagents": "TradingAgents"}
k = load(); days = sorted(k.day.unique()); x = pd.to_datetime(days); x0 = x[0] - pd.Timedelta(days=1)
plt.rcParams["font.family"] = ["Helvetica Neue", "Arial", "DejaVu Sans"]
fig, ax = plt.subplots(figsize=(10, 6), dpi=160)
ends, at, note = {}, {}, {}
for t in ALL:
    e, bust = bankroll(rating_bets(k) if t == "tradingagents" else bets(k, t), days)
    if bust: e = e[:bust]; note[t] = f"{ALL[t]} runs out of money, {pd.Timestamp(bust):%b} {pd.Timestamp(bust).day}"
    xs = [x0, *x[:len(e)]]
    ax.plot(xs, [START, *e], color=COL[t], lw=2, solid_capstyle="round", label=ALL[t], zorder=3)
    ax.plot(xs[-1], e.iloc[-1], "o", ms=7, color=COL[t], mec="white", mew=1.5, zorder=4, clip_on=False)
    if bust: ax.annotate(note[t], (xs[-1], e.iloc[-1]), xytext=(12, 5), textcoords="offset points", va="bottom", color=INK, fontsize=11)
    else: ends[t] = e.iloc[-1]
ax.set_ylim(0, None)
ax.axhline(START, color=SOFT, lw=1, zorder=2)
lo, hi = ax.get_ylim(); gap = (hi - lo) * 0.052; ys = {}; prev = None
for t in sorted(ends, key=ends.get):
    y = ends[t] if prev is None else max(ends[t], prev + gap); ys[t] = prev = y
for t, y in ys.items():
    ax.annotate(f"{ALL[t]}  \\${ends[t]:,.0f}", (x[-1], y), xytext=(12, 0), textcoords="offset points", va="center", color=INK, fontsize=11)
ax.set_xlim(x0, x[-1] + pd.Timedelta(hours=6)); ax.grid(axis="y", color=GRID, lw=.8); ax.set_axisbelow(True)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color(GRID); ax.tick_params(colors=SOFT, length=0, labelsize=10); ax.tick_params(axis="x", pad=10)
ax.yaxis.set_major_formatter(lambda v, _: f"${v:,.0f}"); ax.xaxis.set_major_locator(md.WeekdayLocator(md.MO)); ax.xaxis.set_major_formatter(md.DateFormatter("%b %-d"))
ax.legend(frameon=False, ncol=5, loc="lower left", bbox_to_anchor=(-0.01, 1.0), fontsize=10, labelcolor=SOFT, handlelength=1.4)
fig.text(0.075, 0.945, "AI trading tools betting on Bitcoin against Kalshi for 30 days", fontsize=16, weight="bold", color=INK)
fig.text(0.075, 0.905, f"Paper bankroll starting at \\$1,000, Kalshi fees included. \\$10 a bet, except TradingAgents: one bet of \\$40 or \\$80 a day", fontsize=11, color=SOFT)
fig.subplots_adjust(left=0.075, right=0.79, top=0.83, bottom=0.08)
fig.savefig("bankroll.png"); print(ends, note)
