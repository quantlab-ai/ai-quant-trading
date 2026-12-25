# 4 AI trading tools bet on Bitcoin for 30 days

I took four popular AI tools from GitHub that people use for trading, gave each one $1,000 of paper money, and had them bet against [Kalshi](https://docs.kalshi.com/)'s daily Bitcoin market. This is a backtest on real past prices. No real money was used.

![Paper bankrolls over 30 days: Chronos $1,517, TimesFM $1,363, TradingAgents $1,180, simple baseline $896, Kronos out of money on December 5](bankroll.png)

| Tool | What it is | $1,000 became | Bets | Won |
| --- | --- | --- | --- | --- |
| [Chronos](https://github.com/amazon-science/chronos-forecasting) | Amazon's forecasting model | $1,517 | 261 | 41% |
| [TimesFM](https://github.com/google-research/timesfm) | Google's forecasting model | $1,363 | 210 | 35% |
| [TradingAgents](https://github.com/TauricResearch/TradingAgents) | A team of AI agents that debate a trade | $1,180 | 28 | 54% |
| Simple baseline | Assumes the price stays where it is, no AI | $896 | 168 | 41% |
| [Kronos](https://github.com/shiyu-coder/Kronos) | A model trained on price candles | $0 on day 12 | 548* | 55% |

\* Over all 30 days, including the bets it could no longer afford.

**Three of the four made money, but I don't think any of them has an edge.** The rest of this page explains why.

## The bet

Every day Kalshi lists a set of yes or no questions such as "Will Bitcoin be above $48,000 at 5pm ET?" A share pays $1 if the answer is yes, so a price of 40 cents means the market sees about a 40% chance.

At 5pm ET each day, the three forecasting models got Bitcoin's hourly prices up to that moment and predicted the price 24 hours later. I turned each forecast into odds for every question. When a tool's odds beat Kalshi's price by more than 5 cents after fees, it bet $10.

TradingAgents works differently. Its agents argue and end with a rating, not odds, so it made one bet a day on the question closest to Bitcoin's current price: $80 for Buy or Sell, $40 for Overweight or Underweight, and nothing for Hold.

## What happened

**One crash decided the month.** Bitcoin fell from about $59,000 to $43,600 between December 2 and December 5. Chronos made $922 on December 5 alone and TimesFM made $720, mostly from cheap bets on a further fall. Without that day, both lost money over the month.

**Kronos kept calling a rebound.** With Bitcoin at $48,000, it gave an 80% chance of a price between $57,600 and $60,300 the next day. Bitcoin finished at $43,556. Over the month, the result landed inside its 80% range on only 20% of days. For the other models it was 80% to 87%.

**TradingAgents was close to a coin flip.** It won 15 of 28 bets. Flipping a coin on the same bets does at least as well 27% of the time. On the day Bitcoin fell another 10.5%, it had said Buy, with a stop loss at $71,189. Bitcoin was at $53,659 at the time.

**None of the forecasting models was more accurate than Kalshi's price.** This is the average squared error of the odds, where lower is better:

| | Error |
| --- | --- |
| Kalshi's price | 0.166 |
| TimesFM | 0.170 |
| Chronos | 0.171 |
| Simple baseline | 0.171 |
| Kronos | 0.307 |

Only Kronos's gap is too big to be chance. TradingAgents isn't in the table because it doesn't give odds.

## Then I ran it for 14 months

Thirty days is short, so I ran the three forecasting models and the baseline from November 2025 to December 2026. All four went broke in February 2026. The chart shows what they would have lost if they had kept betting $10 at a time.

![Total paper profit or loss over 14 months: simple baseline minus $3,041, TimesFM minus $3,206, Chronos minus $3,687, Kronos minus $6,869](profit_14_months.png)

They lose before fees too, and at every minimum edge I tried from 2 to 20 cents. If you start on any day in that period and run for 30 days, Chronos and TimesFM finish ahead about one time in six. The month in the first chart was one of the good ones.

TradingAgents isn't included because it took about 25 minutes a day on my laptop.

## What to know before trusting this

- **TradingAgents ran on a small free model**, Qwen3 8B through [Ollama](https://github.com/ollama/ollama), with price data only and no news. A bigger model could do better or worse. I used v0.7.1 because the newer version can't be run on past dates.
- **Two rules came after I had seen some results.** I set TradingAgents' bet sizes after its first day, which was a loss. I added the rule that a tool stops at $0 after seeing Kronos go below it. With unlimited credit, Kronos would have ended the month at $804.
- **The models were used as downloaded**, with no training on this market. These are Kronos-base, TimesFM 2.5 and Chronos-2. Newer versions exist of the last two. All three were published before the test period starts, so they can't have seen the answers.
- **Bets fill at the asking price five minutes after the forecast**, with Kalshi's fees. I assumed there were always enough shares for a $10 bet.
- **Some prices were skipped**: questions priced below 5 cents or above 95, and any with more than 5 cents between the buy and sell price. That leaves 404 of 418 days in the long test and all 30 in the short one.
- **I trade on Kalshi myself.** None of my own strategies are in here.

This isn't financial advice.

## Run it yourself

Everything is free and no account is needed. You need Python 3.12. Bitcoin prices come from Coinbase through [CCXT](https://docs.ccxt.com/), and the baseline uses [StatsForecast](https://github.com/Nixtla/statsforecast).

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.lock.txt
git clone https://github.com/shiyu-coder/Kronos vendor/Kronos && git -C vendor/Kronos checkout 67b630e

python get_data.py                 # 30 days of Bitcoin and Kalshi prices
for t in baseline timesfm chronos kronos; do python forecast.py $t; done
python score.py                    # the results table
```

For the 14 months:

```bash
python get_history.py              # slow, Kalshi's archive serves one question at a time
for t in baseline timesfm chronos kronos; do python forecast.py $t 2025-11-01; done
python score.py year
python chart_year.py
```

TradingAgents needs its own environment, [Ollama](https://github.com/ollama/ollama) running, and the Bitcoin prices from `get_history.py`:

```bash
OLLAMA_CONTEXT_LENGTH=16384 ollama serve &     # skip if you already run it with a 16k context
ollama pull qwen3:8b
git clone -b v0.7.1 https://github.com/TauricResearch/TradingAgents vendor/TradingAgents
python -m venv .venv-ta && .venv-ta/bin/pip install ./vendor/TradingAgents pyarrow
.venv-ta/bin/python run_tradingagents.py 2026-12-23 30     # about 25 minutes per day tested
python chart.py                    # the 30-day chart
```

All the tools used here are in [Quant Pantry](https://github.com/quantlab-ai/quant-pantry), a list of tools, models and data for AI trading.
