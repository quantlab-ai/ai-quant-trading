# Quant Pantry: tools, models and data for AI quant trading

**Build AI trading agents, test strategies and get market data, mostly for free.**

Tools, models, data and papers for trading with AI. Each one says what it does and what it costs, and four guides show how to put them together. 105 of the 120 are free or open source.

**[Search and filter the full list](https://quantlab-ai.github.io/quant-pantry/)** · [Step-by-step guides](#step-by-step-guides) · [Suggest something](../../issues/new/choose)

## Tools from this list, tested

[**4 AI trading tools bet on Bitcoin for 30 days**](experiments/kalshi-bitcoin): Kronos, TimesFM, Chronos and TradingAgents each got $1,000 of paper money to bet against Kalshi. One went broke on day 12. Code included.

## Start here

| I want to... | Use | Why this one |
| --- | --- | --- |
| Watch a team of AI analysts debate a stock | [TradingAgents](https://github.com/TauricResearch/TradingAgents) | Analyst, researcher, trader and risk agents argue it out before a trade decision |
| Let Claude or another AI check prices and place paper trades | [Alpaca MCP server](https://github.com/alpacahq/alpaca-mcp-server) | Alpaca's official server, with a paper account to start on |
| Pull a US company's financials into Python | [EdgarTools](https://edgartools.readthedocs.io/) | SEC filings and statements as DataFrames, free, with no API key |
| Find out if a trading idea would have worked | [vectorbt](https://vectorbt.dev/) | Tests thousands of parameter combinations at once |
| Get an AI to invent and test its own factors | [RD-Agent](https://github.com/microsoft/RD-Agent) | Microsoft's agent proposes a factor, writes the code, tests it and repeats |
| Forecast price candles with a pretrained model | [Kronos](https://github.com/shiyu-coder/Kronos) | Trained on candlestick data from many exchanges, and you can fine-tune it on your market |
| Learn ML for trading from scratch | [Machine Learning for Trading (Stefan Jansen)](https://github.com/stefan-jansen/machine-learning-for-trading) | Free notebooks that go from raw data to a backtest |
| Go live without rewriting your backtest | [NautilusTrader](https://nautilustrader.io/) | The same strategy code runs in the backtest and in live trading |

## Step-by-step guides

What to use and in what order.

<details>
<summary><b>Connect live market data and a broker to an AI agent with MCP</b></summary>

Let an AI assistant read prices, fundamentals and positions through MCP servers, starting on a paper-trading account.

1. **Learn the protocol.** An MCP server gives an assistant tools and data. Skim the spec, then see which servers already exist. [Model Context Protocol](https://modelcontextprotocol.io/), [Official MCP Registry](https://registry.modelcontextprotocol.io/).
2. **Add market data.** Connect one server and ask it things you can check by hand. [Massive MCP server](https://github.com/massive-com/mcp_massive), [Alpha Vantage MCP server](https://mcp.alphavantage.co/), [OpenBB MCP server](https://docs.openbb.co/python/extensions/interface/openbb-mcp).
3. **Add a paper broker.** Paper account only, and make it ask you before every order. [Alpaca MCP server](https://github.com/alpacahq/alpaca-mcp-server), [Interactive Brokers AI integration](https://www.interactivebrokers.com/en/trading/ai-integrations.php).
4. **Build your own server.** If nothing fits, wrap your own data or model. [FastMCP](https://github.com/PrefectHQ/fastmcp), [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents).
5. **Drive it from your editor.** Coding agents speak MCP too, so they can use the same tools while they write your analysis. [Claude Code](https://www.anthropic.com/claude-code), [Codex CLI](https://github.com/openai/codex).

</details>

<details>
<summary><b>Backtest an ML signal without leakage</b></summary>

From features to a signal you could trade, without letting the future leak into the backtest.

1. **Learn the pitfalls first.** Most ML tutorials assume independent samples. Overlapping returns aren't. [Advances in Financial Machine Learning](https://www.wiley.com/en-us/Advances+in+Financial+Machine+Learning-p-9781119482086), [Machine Learning for Trading (Stefan Jansen)](https://github.com/stefan-jansen/machine-learning-for-trading).
2. **Build features and a model.** Start with boosted trees and a handful of features you can explain. [tsfresh](https://github.com/blue-yonder/tsfresh), [LightGBM](https://github.com/lightgbm-org/LightGBM), [Qlib](https://github.com/microsoft/qlib).
3. **Validate without leaking the future.** Drop training rows whose labels overlap the test period, and tune only inside the training data. [purged-cross-validation](https://github.com/eslazarev/purged-cross-validation), [skfolio](https://skfolio.org/), [Optuna](https://github.com/optuna/optuna).
4. **Backtest with costs.** Trade it with fees and slippage. A good correlation can still lose money. [vectorbt](https://vectorbt.dev/), [Alphalens Reloaded](https://alphalens.ml4trading.io/), [NautilusTrader](https://nautilustrader.io/).
5. **Check you have not overfit.** Count everything you tried and mark the Sharpe ratio down for it. [The Deflated Sharpe Ratio](https://doi.org/10.3905/jpm.2014.40.5.094), [The Probability of Backtest Overfitting](https://doi.org/10.21314/JCF.2016.322), [... and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059).

</details>

<details>
<summary><b>Build an LLM research agent over SEC filings</b></summary>

Turn 10-Ks, 10-Qs and earnings calls into answers you can check, with an agent that cites its sources.

1. **Get the filings.** Pull filings and XBRL financials straight from the SEC, or use a library that wraps the API. [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces), [EdgarTools](https://edgartools.readthedocs.io/), [EDGAR-CRAWLER](https://github.com/lefterisloukas/edgar-crawler).
2. **Turn documents into clean text.** Filings are full of tables and footnotes. Convert them before a model sees them. [Docling](https://github.com/docling-project/docling), [Unstructured](https://github.com/Unstructured-IO/unstructured).
3. **Give the agent tools.** Let the model look filings up instead of pasting them into the prompt. [SEC EDGAR MCP](https://github.com/stefanoamorelli/sec-edgar-mcp), [Financial Datasets MCP server](https://github.com/financial-datasets/mcp-server), [Model Context Protocol](https://modelcontextprotocol.io/).
4. **Write the agent.** One agent and a short loop. Add more only when that clearly isn't enough. [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python), [LangGraph](https://github.com/langchain-ai/langgraph), [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
5. **Measure it.** Test it on questions with known answers before you trust it on new filings. [FinanceBench](https://github.com/patronus-ai/financebench), [Finance Agent Benchmark](https://www.vals.ai/benchmarks/finance_agent).

</details>

<details>
<summary><b>Forecast with a time-series foundation model, honestly</b></summary>

Try pretrained forecasting models on market data and find out whether they beat a simple baseline.

1. **Get clean price data.** Daily bars are enough. Adjust for splits and dividends. [yfinance](https://ranaroussi.github.io/yfinance/), [Databento](https://databento.com/), [exchange_calendars](https://github.com/gerrymanoim/exchange_calendars).
2. **Run zero-shot forecasts.** Load a pretrained model and forecast with no training. It's the cheapest test there is. [Chronos](https://github.com/amazon-science/chronos-forecasting), [TimesFM](https://github.com/google-research/timesfm), [Kronos](https://github.com/shiyu-coder/Kronos).
3. **Build the baselines.** Compare against a naive forecast and simple statistical models. [StatsForecast](https://github.com/Nixtla/statsforecast), [Darts](https://github.com/unit8co/darts).
4. **Evaluate the way benchmarks do.** Roll the forecast date forward and use the metrics the benchmarks use. [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval), [fev-bench](https://github.com/autogluon/fev).
5. **Read the sceptics.** There's good evidence that LLMs add little to forecasting. Read it before you build on one. [Are Language Models Actually Useful for Time Series Forecasting?](https://arxiv.org/abs/2406.16964).

</details>

## The full list

- [AI agents for trading and research](#ai-agents-for-trading-and-research)
- [LLMs for finance](#llms-for-finance)
- [Time-series foundation models and forecasting](#time-series-foundation-models-and-forecasting)
- [Machine learning and reinforcement learning for trading](#machine-learning-and-reinforcement-learning-for-trading)
- [MCP servers and AI data connectors](#mcp-servers-and-ai-data-connectors)
- [AI coding workflow for quants](#ai-coding-workflow-for-quants)
- [Benchmarks, datasets and evaluation](#benchmarks-datasets-and-evaluation)
- [Papers](#papers)
- [Core quant stack](#core-quant-stack)
- [Market data](#market-data)
- [Follow](#follow)

Links, stars and activity are rechecked every Sunday. Last updated 2026-12-25.

## AI agents for trading and research

Open-source agent frameworks, research assistants and factor-discovery loops that put LLMs to work on market analysis and strategy research.

**Top picks**

- [TradingAgents](https://github.com/TauricResearch/TradingAgents) - Analyst, researcher, trader and risk agents debate a stock before anything is traded. The code is readable, so it's a good first one to pull apart. `open-source` `AI` `intermediate` ★ 127.2k
- [Claude for Financial Services](https://github.com/anthropics/financial-services) - Anthropic's reference agents and data connectors for equity research, modelling and fund operations. `open-source` `AI` `intermediate` ★ 42.2k
- [RD-Agent](https://github.com/microsoft/RD-Agent) - Proposes a factor, codes it, tests it in Qlib and tries again. From Microsoft. `open-source` `AI` `advanced` ★ 15.8k
- [LangGraph](https://github.com/langchain-ai/langgraph) - Agents as explicit graphs, with checkpoints and places for a human to step in. `open-source` `AI` `intermediate` ★ 46.5k

### Multi-agent trading frameworks

- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) - Agents modelled on famous investing styles each give a view and a portfolio agent combines them. Educational: backtests and paper trading only. `open-source` `AI` `beginner` ★ 65.2k

### Research and analyst agents

- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) - Chains LLM agents to pull data, run the analysis and draft an equity research report. `open-source` `AI` `intermediate` ★ 8.6k
- [Dexter](https://github.com/virattt/dexter) - Command-line agent for company research. Plans its own steps and checks its answers against the financial statements. `open-source` `AI` `beginner` ★ 28.1k

### Autonomous factor and strategy discovery

- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) - Uses reinforcement learning to find sets of formula alphas that work well together. Runs on Qlib data. `open-source` `AI` `advanced` ★ 1.3k

### Agent building blocks and testbeds

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - Small Python SDK for agents with tools, handoffs and tracing. Works with other model providers too. `open-source` `AI` `intermediate` ★ 31.4k
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) - The agent loop behind Claude Code, as a Python library. `open-source` `AI` `intermediate` ★ 8.8k
- [PydanticAI](https://github.com/pydantic/pydantic-ai) - Typed, validated outputs. Use it when the agent has to return numbers, not prose. `open-source` `AI` `intermediate` ★ 21.8k
- [MarS](https://github.com/microsoft/MarS) - Market simulator from Microsoft, driven by a generative model of individual orders. `open-source` `AI` `advanced` ★ 1.9k

## LLMs for finance

Finance-tuned language models, text and sentiment models, tools for turning filings into model-ready text, and recipes for fine-tuning and serving your own.

**Top picks**

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) - Recipes for tuning open LLMs on financial sentiment and Q&A without big hardware. `open-source` `AI` `intermediate` ★ 21.8k
- [FinBERT](https://github.com/ProsusAI/finBERT) - BERT tuned on financial news. Cheap and fast, so try it before paying for a big model. `open-source` `AI` `beginner` ★ 2.3k
- [Docling](https://github.com/docling-project/docling) - Turns PDFs, Word files and HTML into Markdown or JSON and keeps the tables intact. `open-source` `AI` `beginner` ★ 72.2k

### Finance LLMs and fine-tunes

- [BloombergGPT: A Large Language Model for Finance](https://arxiv.org/abs/2303.17564) (Shijie Wu et al., 2023) - Paper on a 50B model trained on Bloomberg's financial text plus general data. `free` `AI` `intermediate`

### Sentiment and text models

See the top picks above.

### Filings, earnings calls and documents

- [Financial Statement Analysis with Large Language Models](https://arxiv.org/abs/2407.17866) (Alex Kim, Maximilian Muhn and Valeri Nikolaev, 2024) - GPT-4 given anonymised statements predicts earnings direction about as well as specialised models. `free` `AI` `intermediate`
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - Splits PDFs, HTML, emails and slides into chunks ready for retrieval. `open-source` `AI` `intermediate` ★ 16k
- [EDGAR-CRAWLER](https://github.com/lefterisloukas/edgar-crawler) - Downloads 10-Ks, 10-Qs and 8-Ks and splits them by item into JSON. `open-source` `AI` `beginner` ★ 557

### Fine-tuning and serving recipes

- [vLLM](https://github.com/vllm-project/vllm) - Serves open models fast on a GPU. Good for scoring a large text archive. `open-source` `AI` `intermediate` ★ 99.2k
- [Ollama](https://github.com/ollama/ollama) - One command to run a model locally, which keeps your research text on your own machine. `open-source` `AI` `beginner` ★ 190.8k

## Time-series foundation models and forecasting

Pretrained forecasting models, the libraries that train and compare them, and models built for market data.

**Top picks**

- [Chronos](https://github.com/amazon-science/chronos-forecasting) - Amazon's pretrained forecasters. A few lines of Python gets you a probabilistic forecast with no training. `open-source` `AI` `intermediate` ★ 6.6k
- [TimesFM](https://github.com/google-research/timesfm) - Google's pretrained forecaster, often used as the zero-shot model to beat. `open-source` `AI` `intermediate` ★ 36.5k
- [Kronos](https://github.com/shiyu-coder/Kronos) - Pretrained on candlesticks from many exchanges. Includes code to fine-tune it on your own market. `open-source` `AI` `intermediate` ★ 50.3k
- [Darts](https://github.com/unit8co/darts) - One API over ARIMA, boosted trees and deep models, with backtesting helpers. `open-source` `AI` `beginner` ★ 9.6k
- [AutoGluon](https://github.com/autogluon/autogluon) - AutoML that gets you a strong ensemble quickly. `open-source` `AI` `beginner` ★ 10.9k

### Foundation models

- [Moirai (uni2ts)](https://github.com/SalesforceAIResearch/uni2ts) - Salesforce's forecasting transformer. Takes any frequency and several covariates. `open-source` `AI` `advanced` ★ 1.6k
- [TabPFN-TS](https://github.com/PriorLabs/tabpfn-time-series) - Treats forecasting as a table problem, so calendar and outside features go straight in. `open-source` `AI` `intermediate` ★ 487

### Finance-specific time-series models

See the top picks above.

### Forecasting libraries

- [StatsForecast](https://github.com/Nixtla/statsforecast) - Very fast ARIMA, ETS, Theta and GARCH. If a neural model can't beat these, drop it. `open-source` `AI` `beginner` ★ 5k
- [MLForecast](https://github.com/Nixtla/mlforecast) - Builds lag features and fits LightGBM or XGBoost across many series at once. `open-source` `AI` `intermediate` ★ 1.3k

## Machine learning and reinforcement learning for trading

Platforms, model libraries, reinforcement learning environments and validation tools for building trading models with machine learning.

**Top picks**

- [Qlib](https://github.com/microsoft/qlib) - Microsoft's research platform: data, factor libraries, models and backtests in one pipeline. `open-source` `AI` `intermediate` ★ 51.2k
- [LightGBM](https://github.com/lightgbm-org/LightGBM) - Boosted trees that train fast on big tables. A sensible first model for stock features. `open-source` `AI` `intermediate` ★ 19.1k
- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) - Reinforcement learning for trading, with market environments and tutorials. `open-source` `AI` `intermediate` ★ 17.4k
- [Machine Learning for Trading (Stefan Jansen)](https://github.com/stefan-jansen/machine-learning-for-trading) (Stefan Jansen, 2020) - Free notebooks for the whole book, from raw data to backtest. `open-source` `AI` `intermediate` ★ 22.6k
- [Advances in Financial Machine Learning](https://www.wiley.com/en-us/Advances+in+Financial+Machine+Learning-p-9781119482086) (Marcos López de Prado, 2018) - The López de Prado book on labels, purged validation and backtest overfitting. `paid` `AI` `advanced`

### Research platforms and alpha mining

See the top picks above.

### Core model libraries

- [scikit-learn](https://github.com/scikit-learn/scikit-learn) - Linear models, trees, pipelines and cross-validation. Most finance ML tools copy its interface. `open-source` `AI` `beginner` ★ 68.6k

### Reinforcement learning

- [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3) - Dependable PPO, SAC and DQN implementations to plug into a trading environment. `open-source` `AI` `intermediate` ★ 14.2k

### Deep learning on prices and order books

- [Trading Momentum Transformer](https://github.com/kieranjwood/trading-momentum-transformer) - Oxford code for trend-following models that optimise Sharpe directly. `open-source` `AI` `advanced` ★ 648

### Feature engineering and validation

- [tsfresh](https://github.com/blue-yonder/tsfresh) - Generates hundreds of time-series features, then drops the ones that fail a relevance test. `open-source` `AI` `intermediate` ★ 9.5k
- [purged-cross-validation](https://github.com/eslazarev/purged-cross-validation) - Purged and embargoed k-fold, combinatorial purged CV and deflated Sharpe, with a scikit-learn interface. `open-source` `AI` `advanced` ★ 70
- [Optuna](https://github.com/optuna/optuna) - Hyperparameter search. Keep the trial count, because you'll need it to judge overfitting. `open-source` `AI` `intermediate` ★ 15.2k

### Courses and books

See the top picks above.

## MCP servers and AI data connectors

Model Context Protocol servers and LLM-ready datasets that connect Claude, ChatGPT, Cursor and other AI clients to market data, filings, brokers and exchanges.

**Top picks**

- [Model Context Protocol](https://modelcontextprotocol.io/) - The open standard that lets an AI assistant use outside tools and data. `free` `AI` `intermediate`
- [Financial Datasets MCP server](https://github.com/financial-datasets/mcp-server) - Prices, statements and news. The server is open but the data behind it needs a paid key. `freemium` `AI` `beginner` ★ 2.3k
- [SEC EDGAR MCP](https://github.com/stefanoamorelli/sec-edgar-mcp) - Filings, financials and insider trades straight from the SEC. No key. `open-source` `AI` `beginner` ★ 397
- [Alpaca MCP server](https://github.com/alpacahq/alpaca-mcp-server) - Market data, positions and orders from Alpaca. Start on a paper account. `open-source` `AI` `beginner` ★ 1.2k

### Protocol, registries and building your own

- [Official MCP Registry](https://registry.modelcontextprotocol.io/) - Look here before writing your own connector. `free` `AI` `beginner` ★ 7.6k
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - Turns a Python function into an MCP tool with a decorator. `open-source` `AI` `intermediate` ★ 29.1k

### Market data MCP servers

- [Massive MCP server](https://github.com/massive-com/mcp_massive) - Stock, options, FX and crypto data from Massive, formerly Polygon.io. Needs an API key. `freemium` `AI` `beginner` ★ 405
- [Alpha Vantage MCP server](https://mcp.alphavantage.co/) - Prices, fundamentals and economic series. The free key has a low daily limit. `freemium` `AI` `beginner` ★ 232
- [OpenBB MCP server](https://docs.openbb.co/python/extensions/interface/openbb-mcp) - Exposes every data provider you've set up in OpenBB through one server. `open-source` `AI` `intermediate`
- [Yahoo Finance MCP server](https://github.com/Alex2Yang97/yahoo-finance-mcp) - Prices, statements and options chains through yfinance. Unofficial, so expect it to break sometimes. `open-source` `AI` `beginner` ★ 378

### Filings and fundamentals

See the top picks above.

### Broker and exchange MCP servers

- [Interactive Brokers AI integration](https://www.interactivebrokers.com/en/trading/ai-integrations.php) - IBKR's hosted server. By default it drafts orders and you confirm them. `free` `AI` `intermediate`
- [QuantConnect MCP server](https://github.com/QuantConnect/mcp-server) - Lets an assistant write, backtest and deploy algorithms on QuantConnect. `open-source` `AI` `intermediate` ★ 94

### LLM-ready datasets and corpora

- [EDGAR-CORPUS](https://huggingface.co/datasets/eloukas/edgar-corpus) - Every 10-K from 1993 to 2020, split into sections. `free` `AI` `intermediate`

## AI coding workflow for quants

Coding agents, notebook assistants and engineering guides for writing research and trading code with AI help.

**Top picks**

- [Claude Code](https://www.anthropic.com/claude-code) - Anthropic's terminal agent. Reads a repo, edits files and runs the tests. `paid` `AI` `intermediate` ★ 160.2k
- [Codex CLI](https://github.com/openai/codex) - OpenAI's terminal agent, open source and sandboxed. Needs a ChatGPT plan or an API key. `open-source` `AI` `intermediate` ★ 139.2k
- [Jupyter AI](https://github.com/jupyterlab/jupyter-ai) - Adds a chat panel and %%ai magics to JupyterLab. `open-source` `AI` `beginner` ★ 4.5k
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Erik Schluntz and Barry Zhang, 2024) - When a fixed workflow beats an agent, and when it doesn't. Short essay from Anthropic. `free` `AI` `beginner`

### Coding agents

- [Cursor](https://cursor.com/) - VS Code-style editor with completion and an agent mode. The free tier limits requests. `freemium` `AI` `beginner`
- [Aider](https://github.com/Aider-AI/aider) - Pairs with you in the terminal and commits each change to git. Works with local models. `open-source` `AI` `intermediate` ★ 50.6k

### Notebooks and data-science assistants

- [marimo](https://github.com/marimo-team/marimo) - Notebooks saved as plain .py files. Cells update each other, so there's no stale hidden state. `open-source` `AI` `beginner` ★ 24k

### Guides to building reliable agents

- [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (2025) - Worth reading before you wrap a data API or backtester for a model. `free` `AI` `intermediate`

## Benchmarks, datasets and evaluation

Benchmarks for finance LLMs, agents and forecasting models, labelled finance text, and the tools and papers for catching look-ahead bias and backtest overfitting.

**Top picks**

- [FinanceBench](https://github.com/patronus-ai/financebench) - Questions on real company filings, with answers and the pages that prove them. `open-source` `AI` `intermediate` ★ 404
- [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval) - The leaderboard to check before believing a time-series foundation model's own numbers. `open-source` `AI` `intermediate` ★ 296
- [fev-bench](https://github.com/autogluon/fev) - AutoGluon's forecasting benchmark and library, with confidence intervals and a public leaderboard. `open-source` `AI` `intermediate` ★ 203
- [Assessing Look-Ahead Bias in GPT Sentiment Predictions](https://arxiv.org/abs/2309.17322) (Paul Glasserman et al., 2023) - How an LLM's training data leaks the future into a backtest, and a test for it using anonymised text. `free` `AI` `intermediate`
- [The Probability of Backtest Overfitting](https://doi.org/10.21314/JCF.2016.322) (David H. Bailey et al., 2017) - How to estimate the odds that the strategy you picked is just the luckiest one. `paid` `AI` `advanced`

### LLM and agent benchmarks

- [Finance Agent Benchmark](https://www.vals.ai/benchmarks/finance_agent) - Leaderboard for agents doing analyst-style research with web search and EDGAR. Run by Vals AI. `free` `AI` `intermediate`
- [StockBench](https://github.com/ChenYXxxx/stockbench) - Months of daily trading on Dow stocks, using only data from after each model's cutoff. `open-source` `AI` `intermediate` ★ 189

### Time-series forecasting benchmarks

See the top picks above.

### Finance text datasets

- [Financial PhraseBank](https://huggingface.co/datasets/takala/financial_phrasebank) - About 5,000 news sentences labelled positive, negative or neutral. The usual finance sentiment test set. `free` `AI` `beginner`
- [FinQA](https://github.com/czyssrs/FinQA) - Arithmetic questions over earnings-report tables and text. From 2021 and still widely used. `open-source` `AI` `intermediate` ★ 418
- [Trillion Dollar Words](https://github.com/gtfintechlab/fomc-hawkish-dovish) - Fed statements, minutes and speeches labelled hawkish or dovish. `open-source` `AI` `intermediate` ★ 77

### Look-ahead bias, leakage and overfitting

- [The Deflated Sharpe Ratio](https://doi.org/10.3905/jpm.2014.40.5.094) (David H. Bailey, Marcos López de Prado, 2014) - Marks a Sharpe ratio down for the number of things you tried, plus skew and fat tails. `paid` `AI` `advanced`
- [pypbo](https://github.com/esvhd/pypbo) - Python code for backtest-overfitting probability and the deflated Sharpe ratio. `open-source` `AI` `advanced` ★ 147

## Papers

Research papers on LLMs and agents in finance, machine learning for asset pricing and trading, time-series foundation models, and the classics they build on.

**Top picks**

- [Can ChatGPT Forecast Stock Price Movements?](https://arxiv.org/abs/2304.07619) (Alejandro Lopez-Lira et al., 2023) - LLM scores on headlines predict next-day US stock returns. Much of the later work starts here. `free` `AI` `beginner`
- [Empirical Asset Pricing via Machine Learning](https://www.nber.org/papers/w25398) (Shihao Gu et al., 2018) - Linear models, trees and neural nets compared on US stock returns. Start here. `free` `AI` `intermediate`
- [Are Language Models Actually Useful for Time Series Forecasting?](https://arxiv.org/abs/2406.16964) (Mingtian Tan et al., 2024) - Take the LLM out of LLM-based forecasters and accuracy often holds or improves. `free` `AI` `intermediate`

### LLMs and agents in finance

- [Large Language Model Agent in Financial Trading: A Survey](https://arxiv.org/abs/2408.06361) (Han Ding et al., 2024) - Reviews how LLM trading agents are built, what they report and where they're weak. `free` `AI` `intermediate`

### Machine learning for asset pricing and trading

- [The Virtue of Complexity in Return Prediction](https://www.nber.org/papers/w30217) (Bryan Kelly et al., 2022) - Argues that very large models can predict returns better than small ones. `free` `AI` `advanced`
- [Enhancing Time Series Momentum Strategies Using Deep Neural Networks](https://arxiv.org/abs/1904.04912) (Bryan Lim, Stefan Zohren, Stephen Roberts, 2019) - Networks that output futures positions and train on Sharpe, skipping the return forecast. `free` `AI` `intermediate`
- [Deep Limit Order Book Forecasting](https://arxiv.org/abs/2403.09267) (Antonio Briola et al., 2024) - Deep models on Nasdaq order books. Main lesson: accuracy isn't profit. `free` `AI` `advanced`

### Time-series foundation models

See the top picks above.

### Classics the AI work builds on

- [Time Series Momentum](https://doi.org/10.1016/j.jfineco.2011.11.003) (Tobias J. Moskowitz, Yao Hua Ooi, Lasse Heje Pedersen, 2012) - An asset's own past 12 months predict its next move. The evidence behind trend following. `free` `intermediate`
- [... and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059) (Campbell R. Harvey, Yan Liu, Heqing Zhu, 2016) - Counts hundreds of published factors and argues a new one needs a t-stat of about 3. `paid` `intermediate`
- [High-Frequency Trading in a Limit Order Book](https://math.nyu.edu/inmemoriam/avellaneda/HighFrequencyTrading.pdf) (Marco Avellaneda, Sasha Stoikov, 2008) - The Avellaneda-Stoikov market-making model. Free author copy. `free` `advanced`

## Core quant stack

The traditional libraries that AI and ML quant work still runs on: backtesting, data handling, pricing, optimisation, execution and fast compute.

**Top picks**

- [vectorbt](https://vectorbt.dev/) - Tests thousands of parameter combinations at once. Good for ruling ideas out quickly. `open-source` `intermediate` ★ 10.2k
- [NautilusTrader](https://nautilustrader.io/) - Event-driven, with a Rust core. The same strategy code runs in the backtest and live. `open-source` `advanced` ★ 32.5k
- [Polars](https://docs.pola.rs/) - Much faster than pandas on tick-sized data, and uses less memory. `open-source` `intermediate` ★ 40.8k
- [QuantLib](https://www.quantlib.org/) - The reference library for pricing options, bonds and swaps. C++ with Python bindings. `open-source` `advanced` ★ 7.9k
- [CVXPY](https://www.cvxpy.org/) - Write a portfolio problem almost as you would on paper and let a solver handle it. `open-source` `intermediate` ★ 6.4k

### Backtesting and research frameworks

- [LEAN](https://www.lean.io/) - QuantConnect's engine. Run it yourself or use their cloud and data. `open-source` `intermediate` ★ 23.1k
- [Backtesting.py](https://kernc.github.io/backtesting.py/) - Small, simple, one asset at a time. A good first backtester. `open-source` `beginner` ★ 9.4k
- [Alphalens Reloaded](https://alphalens.ml4trading.io/) - Shows whether a stock signal ranks winners above losers, and how much it trades. `open-source` `intermediate` ★ 715

### Data handling and analysis

- [DuckDB](https://duckdb.org/) - Runs SQL straight on Parquet and CSV files. Handles as-of joins. `open-source` `intermediate` ★ 44.2k
- [yfinance](https://ranaroussi.github.io/yfinance/) - Free Yahoo prices in one line. Fine for learning, not for production. `open-source` `beginner` ★ 26.2k
- [exchange_calendars](https://github.com/gerrymanoim/exchange_calendars) - Sessions, holidays and early closes for 50+ exchanges. `open-source` `beginner` ★ 700
- [EdgarTools](https://edgartools.readthedocs.io/) - SEC filings and statements as DataFrames. No API key. `open-source` `beginner` ★ 3k

### Options and derivatives pricing

See the top picks above.

### Portfolio optimisation and risk

- [skfolio](https://skfolio.org/) - Portfolio optimisation you can cross-validate like any scikit-learn model. `open-source` `intermediate` ★ 2.8k

### Execution and broker APIs

- [ib_async](https://ib-api-reloaded.github.io/ib_async/) - A much friendlier way to use the Interactive Brokers API. Replaces ib_insync. `open-source` `intermediate` ★ 1.8k
- [CCXT](https://docs.ccxt.com/) - One API for 100+ crypto exchanges. `open-source` `beginner` ★ 45.3k

### Visualisation and reporting

- [QuantStats](https://github.com/ranaroussi/quantstats) - Hand it a return series, get a full performance report. `open-source` `beginner` ★ 8.1k

### Performance and high-performance computing

- [hftbacktest](https://hftbacktest.readthedocs.io/) - Replays full order books with latency and queue position. For market-making research. `open-source` `advanced` ★ 5.3k

## Market data

Where to get prices, fundamentals, macro, crypto and alternative data, free and professional.

**Top picks**

- [Databento](https://databento.com/) - Tick and order-book data straight from the exchanges. Pay by usage, with $125 of credit to start. `paid` `advanced` ★ 347
- [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) - Every US filer's submissions and XBRL facts as JSON. You must send contact details in the User-Agent. `free` `intermediate`
- [FRED](https://fred.stlouisfed.org/docs/api/fred/) - Over 800,000 economic series. ALFRED has the numbers as first published, which is what a backtest needs. `free` `beginner`
- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) - Fama-French factor returns and sorted portfolios, updated monthly. `free` `beginner`
- [WRDS](https://wrds-www.wharton.upenn.edu/) - How universities get CRSP, Compustat and TAQ. Ask your library for a login. `paid` `intermediate`

### Free market data

- [Massive (formerly Polygon.io)](https://massive.com/) - US stocks, options, FX and crypto. Free plan: 5 calls a minute and two years of history. `freemium` `intermediate` ★ 1.5k
- [Tiingo](https://www.tiingo.com/) - Clean end-of-day prices going back 30+ years. Free plan: 1,000 requests a day, 500 symbols a month. `freemium` `beginner`
- [Alpaca Market Data](https://docs.alpaca.markets/docs/about-market-data-api) - Free real-time IEX quotes, plus US stock bars back to 2016. `freemium` `intermediate` ★ 1.6k
- [Stooq](https://stooq.com/) - Bulk CSV price history for stocks, indices, FX and futures. No key needed. `free` `beginner`

### Fundamental and macro data

- [Open Source Asset Pricing](https://www.openassetpricing.com/) - Published stock predictors, rebuilt, with the signals, portfolios and code. `free` `advanced` ★ 1.1k

### Alternative data

- [FINRA Data](https://www.finra.org/finra-data) - Short interest, daily short volume, dark-pool volume and corporate bond trades. `free` `intermediate`
- [Kalshi API](https://docs.kalshi.com/) - Prediction-market prices, order books and trades. Public data needs no account. `free` `intermediate`

### Crypto data

- [Tardis.dev](https://tardis.dev/) - Tick-level crypto order books. The first day of every month is free without a key. `paid` `advanced` ★ 151

### Professional and academic data

See the top picks above.

## Follow

Where new AI and quant research, tools and discussion show up first.

**Top picks**

- [arXiv Quantitative Finance](https://arxiv.org/archive/q-fin) - New q-fin preprints every day. `free` `advanced`
- [Quantitative Finance Stack Exchange](https://quant.stackexchange.com/) - Moderated Q&A on pricing, risk and microstructure. Search it first, since your question may already be answered. `free` `intermediate`
- [Signals and Threads](https://signalsandthreads.com/) - Jane Street engineers and traders on the technology behind trading. `free` `intermediate`

### Forums and Q&A

- [r/algotrading](https://www.reddit.com/r/algotrading/) - Retail systematic traders on backtests, data and brokers. Treat posted results with suspicion. `free` `beginner`

### Newsletters

- [Quantocracy](https://quantocracy.com/) - Daily links to new posts from independent quant blogs. `free`

### Podcasts and video

- [Flirting with Models](https://www.flirtingwithmodels.com/) - Corey Hoffstein's long interviews with systematic investors. `free` `intermediate`

### Conferences and research venues

See the top picks above.

## Contributing

Suggest a resource with the [form](../../issues/new/choose), or edit the YAML in [`data/`](data) and open a pull request: the README, the site and the catalog are generated from it. See [CONTRIBUTING.md](CONTRIBUTING.md) for what gets in.

## License

[CC0 1.0](LICENSE): to the extent possible under law, the authors have waived all copyright and related rights to this list.
