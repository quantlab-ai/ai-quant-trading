# AI Quant Trading

**Tools, models, agents and data for quantitative finance in the AI era.** A curated list, checked every week, of what quant researchers, traders and developers build with now: AI agents, LLMs, time-series foundation models, ML and RL for trading, MCP data connectors, benchmarks and papers, plus the core quant libraries and data they run on.

292 resources · 198 on AI · links checked weekly · last built 2026-12-23

[Search the list](https://quantlab-ai.github.io/ai-quant-trading/) · [catalog.json](catalog.json) · [llms.txt](llms.txt) · [Suggest a resource](../../issues/new/choose)

## Why this list

- **Curated, not exhaustive.** Each section opens with its top picks, then the rest. Every entry says what it is for, what it costs and who it suits.
- **Never stale.** A weekly job checks every link, refreshes stars and last-update dates, and flags anything dead or abandoned.
- **AI first.** Agents, LLMs, foundation models and MCP servers lead; traditional libraries and data are kept to what AI work actually runs on.
- **Readable by machines.** The whole list is in [catalog.json](catalog.json) and [llms.txt](llms.txt), so scripts and AI assistants can use it directly.

## Contents

- [Start here](#start-here)
  - [Connect live market data and a broker to an AI agent with MCP](#connect-live-market-data-and-a-broker-to-an-ai-agent-with-mcp)
  - [Backtest an ML signal without leakage](#backtest-an-ml-signal-without-leakage)
  - [Build an LLM research agent over SEC filings](#build-an-llm-research-agent-over-sec-filings)
  - [Forecast with a time-series foundation model, honestly](#forecast-with-a-time-series-foundation-model-honestly)
- [AI agents for trading and research](#ai-agents-for-trading-and-research)
  - [Multi-agent trading frameworks](#multi-agent-trading-frameworks)
  - [Research and analyst agents](#research-and-analyst-agents)
  - [Autonomous factor and strategy discovery](#autonomous-factor-and-strategy-discovery)
  - [Agent building blocks and testbeds](#agent-building-blocks-and-testbeds)
- [LLMs for finance](#llms-for-finance)
  - [Finance LLMs and fine-tunes](#finance-llms-and-fine-tunes)
  - [Sentiment and text models](#sentiment-and-text-models)
  - [Filings, earnings calls and documents](#filings-earnings-calls-and-documents)
  - [Fine-tuning and serving recipes](#fine-tuning-and-serving-recipes)
- [Time-series foundation models and forecasting](#time-series-foundation-models-and-forecasting)
  - [Foundation models](#foundation-models)
  - [Finance-specific time-series models](#finance-specific-time-series-models)
  - [Forecasting libraries](#forecasting-libraries)
- [Machine learning and reinforcement learning for trading](#machine-learning-and-reinforcement-learning-for-trading)
  - [Research platforms and alpha mining](#research-platforms-and-alpha-mining)
  - [Core model libraries](#core-model-libraries)
  - [Reinforcement learning](#reinforcement-learning)
  - [Deep learning on prices and order books](#deep-learning-on-prices-and-order-books)
  - [Feature engineering and validation](#feature-engineering-and-validation)
  - [Courses and books](#courses-and-books)
- [MCP servers and AI data connectors](#mcp-servers-and-ai-data-connectors)
  - [Protocol, registries and building your own](#protocol-registries-and-building-your-own)
  - [Market data MCP servers](#market-data-mcp-servers)
  - [Filings and fundamentals](#filings-and-fundamentals)
  - [Broker and exchange MCP servers](#broker-and-exchange-mcp-servers)
  - [Crypto and on-chain](#crypto-and-on-chain)
  - [LLM-ready datasets and corpora](#llm-ready-datasets-and-corpora)
- [AI coding workflow for quants](#ai-coding-workflow-for-quants)
  - [Coding agents](#coding-agents)
  - [Notebooks and data-science assistants](#notebooks-and-data-science-assistants)
  - [Guides to building reliable agents](#guides-to-building-reliable-agents)
- [Benchmarks, datasets and evaluation](#benchmarks-datasets-and-evaluation)
  - [LLM and agent benchmarks](#llm-and-agent-benchmarks)
  - [Time-series forecasting benchmarks](#time-series-forecasting-benchmarks)
  - [Finance text datasets](#finance-text-datasets)
  - [Look-ahead bias, leakage and overfitting](#look-ahead-bias-leakage-and-overfitting)
- [Papers](#papers)
  - [LLMs and agents in finance](#llms-and-agents-in-finance)
  - [Machine learning for asset pricing and trading](#machine-learning-for-asset-pricing-and-trading)
  - [Time-series foundation models](#time-series-foundation-models)
  - [Classics the AI work builds on](#classics-the-ai-work-builds-on)
- [Core quant stack](#core-quant-stack)
  - [Backtesting and research frameworks](#backtesting-and-research-frameworks)
  - [Data handling and analysis](#data-handling-and-analysis)
  - [Options and derivatives pricing](#options-and-derivatives-pricing)
  - [Portfolio optimisation and risk](#portfolio-optimisation-and-risk)
  - [Execution and broker APIs](#execution-and-broker-apis)
  - [Visualisation and reporting](#visualisation-and-reporting)
  - [Performance and high-performance computing](#performance-and-high-performance-computing)
- [Market data](#market-data)
  - [Free market data](#free-market-data)
  - [Fundamental and macro data](#fundamental-and-macro-data)
  - [Alternative data](#alternative-data)
  - [Crypto data](#crypto-data)
  - [Professional and academic data](#professional-and-academic-data)
- [Follow](#follow)
  - [Forums and Q&A](#forums-and-qa)
  - [Newsletters](#newsletters)
  - [Podcasts and video](#podcasts-and-video)
  - [Conferences and research venues](#conferences-and-research-venues)

## Start here

Step-by-step recipes for common AI quant builds, using tools from the list.

### Connect live market data and a broker to an AI agent with MCP

Let an AI assistant read prices, fundamentals and positions through MCP servers, starting on a paper-trading account.

1. **Learn the protocol.** An MCP server exposes tools and data to any compatible assistant; read the spec and find existing servers. [Model Context Protocol](https://modelcontextprotocol.io/), [Official MCP Registry](https://registry.modelcontextprotocol.io/).
2. **Add market data.** Connect one data server first and ask the assistant questions you can verify by hand. [Massive MCP server](https://github.com/massive-com/mcp_massive), [Alpha Vantage MCP server](https://mcp.alphavantage.co/), [OpenBB MCP server](https://docs.openbb.co/python/extensions/interface/openbb-mcp).
3. **Add a paper broker.** Connect a broker server on a paper account, and keep order placement behind your own confirmation. [Alpaca MCP server](https://github.com/alpacahq/alpaca-mcp-server), [Interactive Brokers AI integration](https://www.interactivebrokers.com/en/trading/ai-integrations.php).
4. **Build your own server.** Wrap your own data or models as tools when no server exists. [FastMCP](https://github.com/PrefectHQ/fastmcp), [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents).
5. **Drive it from your editor.** Use a coding agent that speaks MCP to explore data and write analysis code against the same tools. [Claude Code](https://www.anthropic.com/claude-code), [Codex CLI](https://github.com/openai/codex).

### Backtest an ML signal without leakage

Go from features to a tradable signal while avoiding the look-ahead and overfitting mistakes that ruin most ML backtests.

1. **Learn the pitfalls first.** Financial data breaks the assumptions most ML tutorials make; read about why before writing code. [Advances in Financial Machine Learning](https://www.wiley.com/en-us/Advances+in+Financial+Machine+Learning-p-9781119482086), [Machine Learning for Trading (Stefan Jansen)](https://github.com/stefan-jansen/machine-learning-for-trading).
2. **Build features and a model.** Gradient-boosted trees on well-built features remain the strong baseline for tabular return prediction. [tsfresh](https://github.com/blue-yonder/tsfresh), [LightGBM](https://github.com/lightgbm-org/LightGBM), [Qlib](https://github.com/microsoft/qlib).
3. **Validate without leaking the future.** Purge and embargo overlapping samples when cross-validating, and tune within the training folds only. [purged-cross-validation](https://github.com/eslazarev/purged-cross-validation), [skfolio](https://skfolio.org/), [Optuna](https://github.com/optuna/optuna).
4. **Backtest with costs.** Test the signal as positions with realistic fees and slippage, not as a correlation. [vectorbt](https://vectorbt.dev/), [Alphalens Reloaded](https://alphalens.ml4trading.io/), [NautilusTrader](https://nautilustrader.io/).
5. **Check you have not overfit.** Adjust the Sharpe ratio for the number of things you tried, and estimate the chance the result is luck. [The Deflated Sharpe Ratio](https://doi.org/10.3905/jpm.2014.40.5.094), [The Probability of Backtest Overfitting](https://doi.org/10.21314/JCF.2016.322), [... and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059).

### Build an LLM research agent over SEC filings

Turn 10-Ks, 10-Qs and earnings calls into answers you can check, with an agent that cites its sources.

1. **Get the filings.** Pull filings and XBRL financials straight from the SEC, or use a library that wraps the API. [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces), [EdgarTools](https://edgartools.readthedocs.io/), [EDGAR-CRAWLER](https://github.com/lefterisloukas/edgar-crawler).
2. **Turn documents into clean text.** Filings mix tables, footnotes and boilerplate; convert them to structured text before any model sees them. [Docling](https://github.com/docling-project/docling), [Unstructured](https://github.com/Unstructured-IO/unstructured).
3. **Give the agent tools.** Expose filings and fundamentals to the model as tools rather than pasting them into the prompt. [SEC EDGAR MCP](https://github.com/stefanoamorelli/sec-edgar-mcp), [Financial Datasets MCP server](https://github.com/financial-datasets/mcp-server), [Model Context Protocol](https://modelcontextprotocol.io/).
4. **Write the agent.** Start with a single agent and a short loop; add more roles only when one agent clearly falls short. [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python), [LangGraph](https://github.com/langchain-ai/langgraph), [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents).
5. **Measure it.** Score answers against questions with known answers before trusting the agent on new filings. [FinanceBench](https://github.com/patronus-ai/financebench), [Finance Agent Benchmark](https://www.vals.ai/benchmarks/finance_agent).

### Forecast with a time-series foundation model, honestly

Try pretrained forecasting models on market data and find out whether they beat a simple baseline.

1. **Get clean price data.** Daily bars are enough to start; adjust for splits and dividends and keep a calendar of trading days. [yfinance](https://ranaroussi.github.io/yfinance/), [Databento](https://databento.com/), [exchange_calendars](https://github.com/gerrymanoim/exchange_calendars).
2. **Run zero-shot forecasts.** Load a pretrained model and forecast without any training; it is the cheapest experiment you can run. [Chronos](https://github.com/amazon-science/chronos-forecasting), [TimesFM](https://github.com/google-research/timesfm), [Kronos](https://github.com/shiyu-coder/Kronos).
3. **Build the baselines.** Compare against naive, seasonal and statistical models; most published gains disappear without them. [StatsForecast](https://github.com/Nixtla/statsforecast), [Darts](https://github.com/unit8co/darts).
4. **Evaluate the way benchmarks do.** Use rolling-origin evaluation and the metrics standard benchmarks report, so results are comparable. [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval), [fev-bench](https://github.com/autogluon/fev).
5. **Read the sceptics.** Know the evidence that large models often add little for forecasting before you build on them. [Are Language Models Actually Useful for Time Series Forecasting?](https://arxiv.org/abs/2406.16964), [Foundation Models for Time Series Analysis: A Tutorial and Survey](https://arxiv.org/abs/2403.14735).

## AI agents for trading and research

Open-source agent frameworks, research assistants and factor-discovery loops that put LLMs to work on market analysis and strategy research.

**Top picks**

- [TradingAgents](https://github.com/TauricResearch/TradingAgents) - Multi-agent LLM framework where analyst, researcher, trader and risk roles debate before a trade; a readable starting point for agentic trading research. `open-source` `AI` `intermediate` ★ 127.2k
- [Claude for Financial Services](https://github.com/anthropics/financial-services) - Anthropic's reference agents, skills and data connectors for equity research, modelling and fund operations; runs as Claude plugins or Managed Agents. `open-source` `AI` `intermediate` ★ 42.2k
- [RD-Agent](https://github.com/microsoft/RD-Agent) - Microsoft's agent that proposes factors and models, writes the code, and tests them in Qlib in a loop; includes the RD-Agent-Quant scenario. `open-source` `AI` `advanced` ★ 15.8k
- [LangGraph](https://github.com/langchain-ai/langgraph) - Library for building agents as explicit state graphs with checkpoints and human review steps; suits research pipelines that must be reproducible. `open-source` `AI` `intermediate` ★ 46.5k

### Multi-agent trading frameworks

- [TradingAgents-CN](https://github.com/hsliuping/TradingAgents-CN) - Chinese-language extension of TradingAgents for A-share research, with local data sources and Chinese LLMs; Apache core plus a source-available app layer. `free` `AI` `intermediate` ★ 33.4k
- [AI Hedge Fund](https://github.com/virattt/ai-hedge-fund) - Educational project where LLM agents modelled on investor styles produce signals that a portfolio agent combines; paper trading and backtests only. `open-source` `AI` `beginner` ★ 65.2k
- [ContestTrade](https://github.com/FinStep-AI/ContestTrade) - Event-driven stock-selection system in which data and research agent teams compete internally and only the top-scoring signals reach the final portfolio. `open-source` `AI` `advanced` ★ 685
- [ValueCell](https://github.com/ValueCell-ai/valuecell) - Self-hosted multi-agent platform with research, news and strategy agents that can be pointed at equities or crypto and different LLM providers. `open-source` `AI` `intermediate` ★ 11.1k

### Research and analyst agents

- [FinRobot](https://github.com/AI4Finance-Foundation/FinRobot) - Agent platform for financial analysis that chains LLM agents to pull data, run analysis and draft equity research reports. `open-source` `AI` `intermediate` ★ 8.6k
- [Dexter](https://github.com/virattt/dexter) - Command-line agent that plans and runs multi-step research on companies using financial statement data, then checks its own answers. `open-source` `AI` `beginner` ★ 28.1k
- [GPT Researcher](https://github.com/assafelovic/gpt-researcher) - Agent that plans sub-questions, searches the web and local documents, and writes a long research report with citations; works with most LLM providers. `open-source` `AI` `beginner` ★ 31.3k
- [STORM](https://github.com/stanford-oval/storm) - Stanford system that researches a topic from several simulated perspectives and writes a cited, outline-first report; useful for sector and theme primers. `open-source` `AI` `intermediate` ★ 32.1k
- [Fincept Terminal](https://github.com/Fincept-Corporation/FinceptTerminal) - AGPL desktop finance terminal that combines market and economic data, analytics and LLM agents in one application. `open-source` `AI` `intermediate` ★ 35k
- [alphaXiv](https://www.alphaxiv.org/) - arXiv front end with discussion threads and an AI assistant that answers questions about a paper; handy for working through q-fin and ML papers. `free` `AI` `beginner`
- [NotebookLM](https://notebooklm.google/) - Google tool that answers questions grounded only in the PDFs and notes you upload, with citations back to the source passages. `freemium` `AI` `beginner`
- [Elicit](https://elicit.com/) - Literature search assistant that finds papers and extracts methods and results into a table; the free plan covers search and summaries. `freemium` `AI` `beginner`

### Autonomous factor and strategy discovery

- [QuantaAlpha](https://github.com/QuantaAlpha/QuantaAlpha) - Factor-mining framework that evolves LLM research trajectories (hypothesis, code, backtest) and recombines the best ones; you supply a research direction. `open-source` `AI` `advanced` ★ 1.7k
- [AlphaAgent](https://github.com/RndmVariableQ/AlphaAgent) - A-share factor research framework with a factor DSL, IC and turnover reports, and optional LLM agents that propose and refine factor expressions. `open-source` `AI` `advanced` ★ 453
- [AlphaGen](https://github.com/ICT-FinD-Lab/alphagen) - Reinforcement-learning search for sets of formulaic alpha factors that work well together, with an LLM-assisted variant; built on Qlib data. `open-source` `AI` `advanced` ★ 1.3k

### Agent building blocks and testbeds

- [OpenAI Agents SDK](https://github.com/openai/openai-agents-python) - OpenAI's lightweight Python SDK for agents with tools, handoffs between agents, guardrails and tracing; works with other model providers too. `open-source` `AI` `intermediate` ★ 31.4k
- [Claude Agent SDK](https://github.com/anthropics/claude-agent-sdk-python) - Python SDK that exposes the Claude Code agent loop, tools and MCP support for building your own research or data agents. `open-source` `AI` `intermediate` ★ 8.8k
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework) - Microsoft's successor to AutoGen and Semantic Kernel for building agents and multi-agent workflows in Python and .NET. `open-source` `AI` `intermediate` ★ 433
- [CrewAI](https://github.com/crewAIInc/crewAI) - Python framework for role-based agent teams with tasks and flows; a common base for analyst-desk style prototypes. `open-source` `AI` `beginner` ★ 62.1k
- [PydanticAI](https://github.com/pydantic/pydantic-ai) - Agent framework from the Pydantic team with typed, validated outputs; useful when an agent must return structured numbers rather than prose. `open-source` `AI` `intermediate` ★ 21.8k
- [smolagents](https://github.com/huggingface/smolagents) - Hugging Face's small agent library in which the model writes and runs Python code as its actions; easy to read and to run with open models. `open-source` `AI` `beginner` ★ 30.9k
- [DSPy](https://github.com/stanfordnlp/dspy) - Stanford framework that compiles LLM pipelines from typed modules and tunes prompts against a metric you define, instead of hand-editing prompts. `open-source` `AI` `advanced` ★ 39.6k
- [Agno](https://github.com/agno-agi/agno) - Python framework and runtime for agents with memory, knowledge bases and tools, including ready-made finance data toolkits. `open-source` `AI` `intermediate` ★ 43.6k
- [MarS](https://github.com/microsoft/MarS) - Microsoft's market simulator driven by a generative order-level model, for testing strategies and agents against realistic simulated order flow. `open-source` `AI` `advanced` ★ 1.9k

## LLMs for finance

Finance-tuned language models, text and sentiment models, tools for turning filings into model-ready text, and recipes for fine-tuning and serving your own.

**Top picks**

- [FinGPT](https://github.com/AI4Finance-Foundation/FinGPT) - Open recipes and LoRA fine-tunes for adapting open LLMs to financial sentiment, forecasting and question answering on modest hardware. `open-source` `AI` `intermediate` ★ 21.8k
- [FinBERT](https://github.com/ProsusAI/finBERT) - BERT model fine-tuned for sentiment on financial news; still a cheap, fast baseline for scoring headlines before reaching for a large LLM. `open-source` `AI` `beginner` ★ 2.3k
- [Docling](https://github.com/docling-project/docling) - IBM-started converter that turns PDFs, Word and HTML into Markdown or JSON while keeping table structure; a solid first step for filings and reports. `open-source` `AI` `beginner` ★ 72.2k
- [Unsloth](https://github.com/unslothai/unsloth) - Fine-tuning and RL library with memory-saving kernels and free notebooks, so LoRA runs on open models fit on one consumer GPU. `open-source` `AI` `intermediate` ★ 84.7k

### Finance LLMs and fine-tunes

- [BloombergGPT: A Large Language Model for Finance](https://arxiv.org/abs/2303.17564) (Shijie Wu et al., 2023) - Paper on a 50B-parameter model trained on Bloomberg's financial text plus general data; the reference point for domain-specific finance LLMs. `free` `AI` `intermediate`
- [Fin-R1](https://github.com/SUFE-AIFLM-Lab/Fin-R1) - 7B reasoning model trained with supervised and reinforcement learning on financial reasoning traces; an example of the 2025 reasoning-model approach in finance. `open-source` `AI` `advanced` ★ 825
- [PIXIU (FinMA and FinBen)](https://github.com/The-FinAI/PIXIU) - The FinAI group's instruction data, FinMA fine-tuned models and FinBen evaluation suite for financial NLP and prediction tasks. `open-source` `AI` `intermediate` ★ 899
- [Open-FinLLMs: Open Multimodal Large Language Models for Financial Applications](https://arxiv.org/abs/2408.11878) (Jimin Huang et al., 2024) - Paper on FinLLaMA, continually pre-trained on 52B tokens of financial text, plus instruction-tuned and multimodal variants and their evaluation. `free` `AI` `advanced`
- [Palmyra-Fin-70B-32K](https://huggingface.co/Writer/Palmyra-Fin-70B-32K) - Writer's 70B finance model with a 32K context, released as open weights under Writer's own model licence; read its terms before commercial use. `free` `AI` `advanced`
- [XuanYuan](https://github.com/Duxiaoman-DI/XuanYuan) - Du Xiaoman's family of Chinese finance LLMs (6B to 176B) with base, chat and reasoning versions and released weights. `open-source` `AI` `advanced` ★ 1.3k

### Sentiment and text models

- [FinBERT-tone](https://huggingface.co/yiyanghkust/finbert-tone) - FinBERT variant pre-trained on filings, earnings calls and analyst reports and tuned for positive, negative and neutral tone in analyst text. `open-source` `AI` `beginner`
- [SEC-BERT](https://huggingface.co/nlpaueb/sec-bert-base) - BERT models pre-trained on 10-K filings, with a variant that handles numbers better; a base for tagging or classifying filing text. `open-source` `AI` `intermediate`
- [DistilRoBERTa financial news sentiment](https://huggingface.co/mrm8488/distilroberta-finetuned-financial-news-sentiment-analysis) - Small RoBERTa model fine-tuned on Financial PhraseBank; fast enough to score large news archives on a CPU. `open-source` `AI` `beginner`

### Filings, earnings calls and documents

- [Financial Statement Analysis with Large Language Models](https://arxiv.org/abs/2407.17866) (Alex Kim, Maximilian Muhn and Valeri Nikolaev, 2024) - Study finding that GPT-4, given anonymised statements and chain-of-thought prompts, predicts earnings direction on par with specialised ML models. `free` `AI` `intermediate`
- [MinerU](https://github.com/opendatalab/MinerU) - PDF-to-Markdown and JSON extractor with layout, table and formula recognition; handles scanned annual reports and research papers. `open-source` `AI` `intermediate` ★ 85.4k
- [Marker](https://github.com/datalab-to/marker) - Fast PDF to Markdown and JSON converter with table and equation handling and an optional LLM pass for hard pages; weights are free below a revenue cap. `open-source` `AI` `beginner` ★ 41.3k
- [Unstructured](https://github.com/Unstructured-IO/unstructured) - Library that partitions PDFs, HTML, emails and slides into typed elements and chunks for retrieval pipelines. `open-source` `AI` `intermediate` ★ 16k
- [EDGAR-CRAWLER](https://github.com/lefterisloukas/edgar-crawler) - Downloads 10-K, 10-Q and 8-K filings from EDGAR and splits them into item sections as JSON, ready for NLP work. `open-source` `AI` `beginner` ★ 557

### Fine-tuning and serving recipes

- [TRL](https://github.com/huggingface/trl) - Hugging Face library for supervised fine-tuning, DPO and GRPO-style reinforcement learning of language models. `open-source` `AI` `advanced` ★ 20k
- [LLaMA-Factory](https://github.com/hiyouga/LlamaFactory) - Config-driven fine-tuning for many open model families with LoRA, QLoRA and preference training, plus a web UI. `open-source` `AI` `intermediate` ★ 76.6k
- [vLLM](https://github.com/vllm-project/vllm) - High-throughput inference server for open models with an OpenAI-compatible API; the usual choice for batch-scoring large text archives on GPUs. `open-source` `AI` `intermediate` ★ 99.2k
- [Ollama](https://github.com/ollama/ollama) - Runs open models locally with one command and a local API; good for keeping proprietary research text off third-party servers. `open-source` `AI` `beginner` ★ 190.8k
- [llama.cpp](https://github.com/ggml-org/llama.cpp) - C/C++ inference engine for quantised open models on CPUs, Apple silicon and GPUs; the engine underneath many local LLM tools. `open-source` `AI` `intermediate` ★ 139.9k

## Time-series foundation models and forecasting

Pretrained forecasting models, the libraries that train and compare them, and models built for market data.

**Top picks**

- [Chronos](https://github.com/amazon-science/chronos-forecasting) - Amazon's pretrained time-series forecasting models (Chronos, Chronos-Bolt, Chronos-2) that give zero-shot probabilistic forecasts from a few lines of Python. `open-source` `AI` `intermediate` ★ 6.6k
- [TimesFM](https://github.com/google-research/timesfm) - Google Research's decoder-only forecasting model with released checkpoints; a common zero-shot baseline to compare against your own return or volume models. `open-source` `AI` `intermediate` ★ 36.5k
- [Kronos](https://github.com/shiyu-coder/Kronos) - Foundation model pretrained on candlestick (OHLCV) data from many exchanges, with code to forecast bars and fine-tune on your own market. `open-source` `AI` `intermediate` ★ 50.3k
- [Darts](https://github.com/unit8co/darts) - Forecasting library with one API over ARIMA, gradient boosting and deep models, plus backtesting helpers for time-series validation. `open-source` `AI` `beginner` ★ 9.6k
- [AutoGluon](https://github.com/autogluon/autogluon) - AutoML library whose tabular and time-series modules build strong ensembles quickly; good for baselines in competitions and research. `open-source` `AI` `beginner` ★ 10.9k

### Foundation models

- [Moirai (uni2ts)](https://github.com/SalesforceAIResearch/uni2ts) - Salesforce library for training and running Moirai, a universal forecasting transformer that handles any frequency and multiple covariates. `open-source` `AI` `advanced` ★ 1.6k
- [Time-MoE](https://github.com/Time-MoE/Time-MoE) - Mixture-of-experts forecasting models scaled to billions of parameters (ICLR 2025), with weights and fine-tuning scripts. `open-source` `AI` `advanced` ★ 1k
- [Granite Time Series (TinyTimeMixer)](https://github.com/ibm-granite/granite-tsfm) - IBM's compact pretrained forecasters (under a few million parameters) that run fast on CPU, useful when latency or compute budget matters. `open-source` `AI` `intermediate` ★ 928
- [TimeGPT (Nixtla)](https://github.com/Nixtla/nixtla) - Python SDK for Nixtla's hosted TimeGPT forecasting model; the SDK is open but forecasts go through a paid API with a limited free trial. `freemium` `AI` `beginner` ★ 4.1k
- [Lag-Llama](https://github.com/time-series-foundation-models/lag-llama) - Early open decoder-only model for probabilistic univariate forecasting that uses lagged values as features; weights and fine-tuning code included. `open-source` `AI` `intermediate` ★ 1.6k
- [MOMENT](https://github.com/moment-timeseries-foundation-model/moment) - Family of open time-series models from CMU that cover forecasting, classification, anomaly detection and imputation with one pretrained backbone. `open-source` `AI` `intermediate` ★ 894
- [Timer and Sundial (THUML)](https://github.com/thuml/Large-Time-Series-Model) - Tsinghua code and checkpoints for Timer, Timer-XL and Sundial, generative forecasting models loadable through Hugging Face transformers. `open-source` `AI` `advanced` ★ 1k
- [TiRex](https://github.com/NX-AI/tirex) - Small xLSTM-based zero-shot forecaster from NXAI with reported strong GIFT-Eval results at short and long horizons; weights under the NXAI community licence. `open-source` `AI` `intermediate` ★ 317
- [TabPFN-TS](https://github.com/PriorLabs/tabpfn-time-series) - Treats forecasting as tabular regression with the pretrained TabPFN model, so calendar and exogenous features plug in directly with no training. `open-source` `AI` `intermediate` ★ 487

### Finance-specific time-series models

- [FinCast](https://github.com/vincent05r/FinCast-fts) - Decoder-only mixture-of-experts forecaster trained on about 20 billion financial time points (CIKM 2025), with weights and fine-tuning code. `open-source` `AI` `advanced` ★ 149

### Forecasting libraries

- [NeuralForecast](https://github.com/Nixtla/neuralforecast) - Nixtla's library of neural forecasters (N-BEATS, NHITS, PatchTST, TFT and others) with a scikit-learn style interface. `open-source` `AI` `intermediate` ★ 4.4k
- [StatsForecast](https://github.com/Nixtla/statsforecast) - Fast ARIMA, ETS, Theta and GARCH implementations compiled with Numba; the statistical baselines any neural forecast should beat. `open-source` `AI` `beginner` ★ 5k
- [MLForecast](https://github.com/Nixtla/mlforecast) - Builds lag and rolling-window features and fits LightGBM, XGBoost or any scikit-learn model across many series at once. `open-source` `AI` `intermediate` ★ 1.3k
- [sktime](https://github.com/sktime/sktime) - Unified scikit-learn style interface for forecasting, classification and transformations, with wrappers for several foundation models. `open-source` `AI` `intermediate` ★ 10.1k
- [GluonTS](https://github.com/awslabs/gluonts) - AWS toolkit for probabilistic deep forecasting (DeepAR and others) with dataset loaders and evaluation metrics; Lag-Llama builds on it. `open-source` `AI` `advanced` ★ 5.3k
- [PyTorch Forecasting](https://github.com/sktime/pytorch-forecasting) - PyTorch Lightning implementations of the Temporal Fusion Transformer, N-BEATS and DeepAR with data loaders for panels of series. `open-source` `AI` `intermediate` ★ 5k
- [Time-Series-Library (TSLib)](https://github.com/thuml/Time-Series-Library) - Research codebase with dozens of deep time-series architectures (PatchTST, iTransformer, TimesNet and others) under one training script. `open-source` `AI` `advanced` ★ 13.2k
- [skforecast](https://github.com/skforecast/skforecast) - Turns any scikit-learn regressor into a recursive or direct multi-step forecaster, with backtesting and prediction intervals. `open-source` `AI` `beginner` ★ 1.6k

## Machine learning and reinforcement learning for trading

Platforms, model libraries, reinforcement learning environments and validation tools for building trading models with machine learning.

**Top picks**

- [Qlib](https://github.com/microsoft/qlib) - Microsoft's quant research platform with data handling, factor libraries (Alpha158/360), model zoo and backtesting in one pipeline. `open-source` `AI` `intermediate` ★ 51.2k
- [LightGBM](https://github.com/lightgbm-org/LightGBM) - Gradient-boosted trees that train fast on large tabular panels; the default model for cross-sectional return prediction on stock features. `open-source` `AI` `intermediate` ★ 19.1k
- [FinRL](https://github.com/AI4Finance-Foundation/FinRL) - Deep reinforcement learning library with market environments and tutorials for stock trading and portfolio allocation. `open-source` `AI` `intermediate` ★ 17.4k
- [Machine Learning for Trading (Stefan Jansen)](https://github.com/stefan-jansen/machine-learning-for-trading) (Stefan Jansen, 2020) - Notebooks for the book of the same name, covering alpha factors, gradient boosting, NLP, deep learning and RL from data to backtest. `open-source` `AI` `intermediate` ★ 22.6k
- [Advances in Financial Machine Learning](https://www.wiley.com/en-us/Advances+in+Financial+Machine+Learning-p-9781119482086) (Marcos López de Prado, 2018) - Book on labeling, sample weights, purged cross-validation, backtest overfitting and feature importance for financial data. `paid` `AI` `advanced`

### Research platforms and alpha mining

- [VeighNa (vn.py)](https://github.com/vnpy/vnpy) - Python trading platform popular in China; version 4 adds vnpy.alpha for factor features, ML model training and signal backtests. Docs mostly in Chinese. `open-source` `AI` `intermediate` ★ 46.8k
- [gplearn](https://github.com/trevorstephens/gplearn) - Genetic programming symbolic regression with a scikit-learn API; a common way to search for formulaic alpha expressions. `open-source` `AI` `intermediate` ★ 1.9k

### Core model libraries

- [XGBoost](https://github.com/dmlc/xgboost) - Gradient boosting library with GPU training and monotonic constraints, widely used alongside LightGBM for tabular alpha models. `open-source` `AI` `intermediate` ★ 29.1k
- [scikit-learn](https://github.com/scikit-learn/scikit-learn) - Standard Python library for linear models, trees, pipelines and cross-validation; most finance ML tools follow its interface. `open-source` `AI` `beginner` ★ 68.6k

### Reinforcement learning

- [FinRL-Meta](https://github.com/AI4Finance-Foundation/FinRL-Meta) - Collection of market environments and data processors for FinRL, built to benchmark RL agents on stocks, crypto and portfolios. `open-source` `AI` `intermediate` ★ 2k
- [ElegantRL](https://github.com/AI4Finance-Foundation/ElegantRL) - Lightweight deep RL library with massively parallel GPU simulation, used as one of the agent back ends in FinRL. `open-source` `AI` `advanced` ★ 4.4k
- [Stable-Baselines3](https://github.com/DLR-RM/stable-baselines3) - Reliable PyTorch implementations of PPO, SAC, DQN and other RL algorithms; the usual agent library behind trading environments. `open-source` `AI` `intermediate` ★ 14.2k
- [TensorTrade](https://github.com/tensortrade-org/tensortrade) - Framework for building composable trading environments (exchanges, actions, rewards) for training RL agents. `open-source` `AI` `intermediate` ★ 7.4k
- [TradeMaster](https://github.com/TradeMaster-NTU/TradeMaster) - NTU platform with RL environments and algorithms for portfolio management, order execution and high-frequency trading, plus evaluation tools. `open-source` `AI` `advanced` ★ 3.2k

### Deep learning on prices and order books

- [LOBFrame](https://github.com/FinancialComputingUCL/LOBFrame) - UCL pipeline for processing large limit order book datasets, training deep forecasters and scoring them by trading simulation. No licence file. `free` `AI` `advanced` ★ 274
- [TLOB](https://github.com/LeonardoBerti00/TLOB) - Transformer with dual attention for limit order book price-trend prediction, with code for FI-2010 and LOBSTER data and several baselines. `open-source` `AI` `advanced` ★ 191
- [DeepLOB code](https://github.com/zcakhaa/DeepLOB-Deep-Convolutional-Neural-Networks-for-Limit-Order-Books) - Reference notebooks for the DeepLOB convolutional-LSTM order book model; a classic (last updated 2021) still used as a baseline. `open-source` `AI` `advanced` ★ 633
- [Trading Momentum Transformer](https://github.com/kieranjwood/trading-momentum-transformer) - Oxford code for deep momentum networks and the Momentum Transformer, which learn trend-following positions on futures by optimising Sharpe. `open-source` `AI` `advanced` ★ 648

### Feature engineering and validation

- [tsfresh](https://github.com/blue-yonder/tsfresh) - Extracts hundreds of time-series features and filters them by statistical relevance tests before they reach a model. `open-source` `AI` `intermediate` ★ 9.5k
- [Feature-engine](https://github.com/feature-engine/feature_engine) - scikit-learn compatible transformers for lags, windows, encoding and feature selection that fit inside leakage-safe pipelines. `open-source` `AI` `beginner` ★ 2.3k
- [purged-cross-validation](https://github.com/eslazarev/purged-cross-validation) - scikit-learn compatible purged and embargoed k-fold, combinatorial purged CV and deflated Sharpe ratio, following López de Prado. `open-source` `AI` `advanced` ★ 70
- [SHAP](https://github.com/shap/shap) - Shapley-value explanations for tree and neural models; the usual way to check which features drive a return model. `open-source` `AI` `intermediate` ★ 25.9k
- [Optuna](https://github.com/optuna/optuna) - Hyperparameter search with pruning; log every trial, since the number of trials feeds backtest-overfitting corrections. `open-source` `AI` `intermediate` ★ 15.2k
- [MLflow](https://github.com/mlflow/mlflow) - Tracks experiments, parameters, data versions and models so research runs can be reproduced and counted. `open-source` `AI` `intermediate` ★ 29.3k

### Courses and books

- [Machine Learning for Asset Managers](https://www.cambridge.org/core/elements/machine-learning-for-asset-managers/6D9211305EA2E425D33A9F38D0AE3545) (Marcos López de Prado, 2020) - Short Cambridge Element on denoising covariance matrices, clustering, feature importance and false discoveries in strategy research. `paid` `AI` `advanced`
- [Machine Learning in Finance: From Theory to Practice](https://link.springer.com/book/10.1007/978-3-030-41068-1) (Matthew F. Dixon, Igor Halperin, Paul Bilokon, 2020) - Graduate textbook covering Bayesian methods, neural networks and reinforcement learning with finance examples and exercises. `paid` `AI` `advanced`
- [Georgia Tech ML4T](https://lucylabs.gatech.edu/ml4t/) - Site of Georgia Tech's CS7646 course, with the syllabus, lecture links and project specs on learners, Q-learning and strategy evaluation. `free` `AI` `beginner`

## MCP servers and AI data connectors

Model Context Protocol servers and LLM-ready datasets that connect Claude, ChatGPT, Cursor and other AI clients to market data, filings, brokers and exchanges.

**Top picks**

- [Model Context Protocol](https://modelcontextprotocol.io/) - Open standard for connecting AI assistants to tools and data sources; read it before wiring a model to your own market data or backtester. `free` `AI` `intermediate`
- [Financial Datasets MCP server](https://github.com/financial-datasets/mcp-server) - Model Context Protocol server that lets Claude and other MCP clients query prices, statements and news; the data API behind it needs a paid key. `freemium` `AI` `beginner` ★ 2.3k
- [SEC EDGAR MCP](https://github.com/stefanoamorelli/sec-edgar-mcp) - Community server for EDGAR filings, XBRL financial data and insider transactions straight from the SEC, with no API key. `open-source` `AI` `beginner` ★ 397
- [Alpaca MCP server](https://github.com/alpacahq/alpaca-mcp-server) - Official Alpaca server for market data, positions and orders in stocks, options and crypto; start with a paper account before letting an agent trade. `open-source` `AI` `beginner` ★ 1.2k

### Protocol, registries and building your own

- [Official MCP Registry](https://registry.modelcontextprotocol.io/) - The protocol project's public catalogue of MCP servers with install metadata; search it before writing a connector yourself. `free` `AI` `beginner` ★ 7.6k
- [FastMCP](https://github.com/PrefectHQ/fastmcp) - Python framework for writing MCP servers and clients with decorators; the quickest way to expose your own data store or pricing code to an agent. `open-source` `AI` `intermediate` ★ 29.1k
- [Awesome MCP Servers](https://github.com/punkpeye/awesome-mcp-servers) - Large community index of MCP servers with a finance and fintech category; quality varies, so check each project's activity before use. `free` `AI` `beginner` ★ 99.4k

### Market data MCP servers

- [Massive MCP server](https://github.com/massive-com/mcp_massive) - Official server for Massive (formerly Polygon.io) exposing stock, options, forex and crypto aggregates, trades, quotes and reference data; needs an API key. `freemium` `AI` `beginner` ★ 405
- [Alpha Vantage MCP server](https://mcp.alphavantage.co/) - Official hosted and local server for Alpha Vantage prices, fundamentals, indicators and economic series; the free API key has a low daily limit. `freemium` `AI` `beginner` ★ 232
- [Twelve Data MCP server](https://github.com/twelvedata/mcp) - Official server for Twelve Data quotes, time series and reference data across stocks, forex and crypto; uses your Twelve Data API key. `freemium` `AI` `beginner` ★ 93
- [OpenBB MCP server](https://docs.openbb.co/python/extensions/interface/openbb-mcp) - Extension that serves an OpenBB installation, and every data provider configured in it, as an MCP server for any AI client. `open-source` `AI` `intermediate`
- [Yahoo Finance MCP server](https://github.com/Alex2Yang97/yahoo-finance-mcp) - Community server built on yfinance for prices, statements, options chains and news; unofficial, so expect breakage when Yahoo changes its site. `open-source` `AI` `beginner` ★ 378
- [LSEG MCP server](https://www.lseg.com/en/solutions/ai-finance-solutions/lseg-mcp) - LSEG's server that gives AI clients entitled access to its pricing, reference, estimates and news data; requires an LSEG data licence. `paid` `AI` `intermediate`
- [Morningstar MCP server](https://developer.morningstar.com/content/documentation/morningstar-ai-integrations/morningstar-mcp-server/overview) - Remote server for Morningstar fund, equity and research data in Claude and other clients; access follows your Morningstar entitlements. `paid` `AI` `intermediate`

### Filings and fundamentals

- [Kensho LLM-ready API (S&P Global)](https://docs.kensho.com/llmreadyapi/overview) - S&P Global's API and MCP server for Capital IQ financials, estimates and earnings call transcripts with source citations; sold to institutions. `paid` `AI` `intermediate`
- [FactSet AI-Ready Data MCP](https://developer.factset.com/mcp/factset-ai-ready-data-mcp) - FactSet's production MCP server for fundamentals, estimates, prices, ownership and deals data; access follows your FactSet licence. `paid` `AI` `intermediate`

### Broker and exchange MCP servers

- [Interactive Brokers AI integration](https://www.interactivebrokers.com/en/trading/ai-integrations.php) - IBKR's hosted MCP server for account, position and market data with OAuth login; orders are drafted for you to confirm by default. `free` `AI` `intermediate`
- [Kalshi MCP server](https://docs.kalshi.com/getting_started/mcp) - Kalshi's hosted server for prediction-market data with no account needed, plus portfolio access through OAuth scopes. `free` `AI` `beginner`
- [QuantConnect MCP server](https://github.com/QuantConnect/mcp-server) - Official server that lets an AI client create projects, write and compile code, run backtests and deploy live algorithms on QuantConnect. `open-source` `AI` `intermediate` ★ 94

### Crypto and on-chain

- [CoinGecko MCP server](https://docs.coingecko.com/docs/mcp-server) - Official hosted server for coin prices, market data and on-chain DEX data; a keyless endpoint with shared limits, or a paid key for more. `freemium` `AI` `beginner`
- [CCXT MCP server](https://docs.ccxt.com/docs/mcp) - CCXT's own server exposing public market data on its supported exchanges with no setup, and balances and orders when you add keys. `open-source` `AI` `intermediate`
- [Coinbase AgentKit](https://github.com/coinbase/agentkit) - Coinbase toolkit that gives agents a wallet and on-chain actions, with adapters for LangChain, the Vercel AI SDK and MCP. `open-source` `AI` `intermediate` ★ 1.4k
- [CryptoQuant MCP server](https://www.cryptoquant.com/mcp) - Server for CryptoQuant exchange-flow, miner and derivatives metrics and its research notes; on-chain metrics need a paid plan. `freemium` `AI` `intermediate`

### LLM-ready datasets and corpora

- [EDGAR-CORPUS](https://huggingface.co/datasets/eloukas/edgar-corpus) - All 10-K annual reports from 1993 to 2020, split into item sections, as a Hugging Face dataset for pre-training and text analysis. `free` `AI` `intermediate`
- [TeraflopAI SEC-EDGAR](https://huggingface.co/datasets/TeraflopAI/SEC-EDGAR) - About 8 million EDGAR filings converted to plain text with filer metadata, around 43 billion tokens, under Apache 2.0. `free` `AI` `advanced`
- [SPGISpeech](https://huggingface.co/datasets/kensho/spgispeech) - Kensho's 5,000 hours of transcribed earnings-call audio for speech recognition; free for non-commercial use after accepting the terms. `free` `AI` `advanced`
- [Multi-source financial news](https://huggingface.co/datasets/Brianferrell787/financial-news-multisource) - Community merge of 24 public news datasets into one schema, about 57 million rows; check each source's licence before commercial use. `free` `AI` `intermediate`
- [Twitter Financial News Sentiment](https://huggingface.co/datasets/zeroshot/twitter-financial-news-sentiment) - About 12,000 finance tweets labelled bullish, bearish or neutral under MIT; a small set for testing sentiment prompts and classifiers. `free` `AI` `beginner`

## AI coding workflow for quants

Coding agents, notebook assistants and engineering guides for writing research and trading code with AI help.

**Top picks**

- [Claude Code](https://www.anthropic.com/claude-code) - Anthropic's terminal coding agent that reads a repo, edits files and runs tests and scripts; suited to refactoring research code and building backtests. `paid` `AI` `intermediate` ★ 160.2k
- [Codex CLI](https://github.com/openai/codex) - OpenAI's open-source terminal coding agent that runs locally in a sandbox; needs a ChatGPT plan or API key. `open-source` `AI` `intermediate` ★ 139.2k
- [Jupyter AI](https://github.com/jupyterlab/jupyter-ai) - JupyterLab extension that adds a chat panel and %%ai magics so you can generate and explain code inside research notebooks. `open-source` `AI` `beginner` ★ 4.5k
- [Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) (Erik Schluntz and Barry Zhang, 2024) - Anthropic engineering essay on when to use fixed workflows versus agents, with patterns that apply to research and data pipelines. `free` `AI` `beginner`

### Coding agents

- [Gemini CLI](https://github.com/google-gemini/gemini-cli) - Google's open-source terminal agent for Gemini models, with a free usage allowance on a personal Google account. `open-source` `AI` `intermediate` ★ 110.1k
- [Cursor](https://cursor.com/) - VS Code-based editor with inline completion and an agent mode across the codebase; free tier with limited requests, paid plans for heavy use. `freemium` `AI` `beginner`
- [GitHub Copilot](https://github.com/features/copilot) - Code completion and chat inside VS Code, JetBrains and Jupyter; free tier with monthly limits and free Pro access for verified students. `freemium` `AI` `beginner`
- [Aider](https://github.com/Aider-AI/aider) - Terminal pair-programming tool that edits files in a git repo and commits each change; works with most model providers or local models. `open-source` `AI` `intermediate` ★ 50.6k
- [OpenHands](https://github.com/OpenHands/OpenHands) - Open-source coding agent that works in a sandboxed container, with a local GUI, CLI and hosted option; runs with any major model provider. `open-source` `AI` `intermediate` ★ 96.2k

### Notebooks and data-science assistants

- [marimo](https://github.com/marimo-team/marimo) - Reactive Python notebook stored as plain .py files, with built-in AI cell generation and chat; avoids the hidden-state bugs of classic notebooks. `open-source` `AI` `beginner` ★ 24k
- [Positron](https://github.com/posit-dev/positron) - Posit's data-science IDE for Python and R with a data explorer and Positron Assistant for LLM chat and edits; source-available and free. `free` `AI` `beginner` ★ 4.4k
- [Google Colab](https://colab.research.google.com/) - Hosted Jupyter notebooks with Gemini code help and a data-science agent that plans and runs analyses; free GPUs with usage limits. `freemium` `AI` `beginner`

### Guides to building reliable agents

- [Claude Code best practices](https://www.anthropic.com/engineering/claude-code-best-practices) - Practical guide to agentic coding (plan first, test-driven loops, context files) that carries over to any coding agent. `free` `AI` `beginner`
- [Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) (2025) - Anthropic guide to designing, testing and refining the tools an agent calls; relevant when wrapping a data API or backtester for a model. `free` `AI` `intermediate`
- [A practical guide to building agents](https://openai.com/business/guides-and-resources/a-practical-guide-to-building-ai-agents/) (2025) - OpenAI guide covering when an agent is worth it, model and tool choices, orchestration patterns and guardrails. `free` `AI` `beginner`
- [12-Factor Agents](https://github.com/humanlayer/12-factor-agents) - Principles for production LLM software (own your prompts, own your control flow, keep agents small) written from building agents for customers. `free` `AI` `intermediate` ★ 27.8k
- [AGENTS.md](https://agents.md/) - Open format for a repository file that tells coding agents how to build, test and follow conventions; read by Codex, Cursor and others. `free` `AI` `beginner`

## Benchmarks, datasets and evaluation

Benchmarks for finance LLMs, agents and forecasting models, labelled finance text, and the tools and papers for catching look-ahead bias and backtest overfitting.

**Top picks**

- [FinanceBench](https://github.com/patronus-ai/financebench) - Open sample of questions on public company filings with answers and evidence pages, for testing retrieval and LLM answers over 10-Ks. `open-source` `AI` `intermediate` ★ 404
- [GIFT-Eval](https://github.com/SalesforceAIResearch/gift-eval) - Benchmark and leaderboard for time-series foundation models across domains and frequencies, with a held-out pretraining split. `open-source` `AI` `intermediate` ★ 296
- [fev-bench](https://github.com/autogluon/fev) - AutoGluon's forecasting benchmark and library with covariate-rich tasks, bootstrap confidence intervals and a public leaderboard. `open-source` `AI` `intermediate` ★ 203
- [Assessing Look-Ahead Bias in GPT Sentiment Predictions](https://arxiv.org/abs/2309.17322) (Paul Glasserman et al., 2023) - Shows how an LLM's training data can leak future knowledge into backtests and proposes anonymisation to test for it; read before trusting LLM backtests. `free` `AI` `intermediate`
- [The Probability of Backtest Overfitting](https://doi.org/10.21314/JCF.2016.322) (David H. Bailey et al., 2017) - Defines combinatorially symmetric cross-validation to estimate how likely a selected strategy is overfit; apply it to any model search. `paid` `AI` `advanced`

### LLM and agent benchmarks

- [FinBen: A Holistic Financial Benchmark for LLMs](https://arxiv.org/abs/2402.12659) (Qianqian Xie et al., 2024) - Benchmark of dozens of financial datasets across extraction, analysis, forecasting and trading tasks for comparing LLMs. `free` `AI` `intermediate`
- [Finance Agent Benchmark](https://www.vals.ai/benchmarks/finance_agent) - Vals AI leaderboard scoring LLM agents on analyst-style research tasks using web search and SEC EDGAR tools; harness code is on GitHub. `free` `AI` `intermediate`
- [Open Financial LLM Leaderboard](https://huggingface.co/spaces/finosfoundation/Open-Financial-LLM-Leaderboard) - Hugging Face leaderboard ranking open and closed models on financial extraction, QA, sentiment and forecasting tasks. `free` `AI` `beginner`
- [FinMTEB](https://github.com/yixuantt/FinMTEB) - Finance version of the MTEB embedding benchmark, for choosing an embedding model for retrieval over filings and news. `open-source` `AI` `advanced` ★ 56
- [InvestorBench](https://arxiv.org/abs/2412.18174) (Haohang Li et al., 2024) - Benchmark of LLM agents making buy, hold and sell decisions on stocks, crypto and ETFs, comparing many backbone models in one harness. `free` `AI` `intermediate`
- [StockBench](https://github.com/ChenYXxxx/stockbench) - Multi-month daily trading benchmark for LLM agents on Dow stocks, using only data after model cutoffs to avoid contamination. `open-source` `AI` `intermediate` ★ 189
- [LiveTradeBench](https://arxiv.org/abs/2511.03628) (Haofei Yu et al., 2025) - Evaluates LLM agents allocating portfolios on live streamed prices and news, so results cannot come from memorised history. `free` `AI` `intermediate`

### Time-series forecasting benchmarks

- [TFB](https://github.com/decisionintelligence/TFB) - Benchmark comparing statistical, machine learning and deep forecasters on a common pipeline across many domains, including stocks. `open-source` `AI` `intermediate` ★ 1.8k
- [Monash Time Series Forecasting Archive](https://forecastingdata.org/) - Collection of about 30 public forecasting datasets with baseline results; part of the pretraining and evaluation data of most foundation models. `free` `AI` `beginner`

### Finance text datasets

- [Financial PhraseBank](https://huggingface.co/datasets/takala/financial_phrasebank) - About 5,000 financial news sentences labelled positive, negative or neutral by annotators; the standard set for finance sentiment. `free` `AI` `beginner`
- [FNSPID](https://github.com/Zdong104/FNSPID_Financial_News_Dataset) - Large dataset aligning financial news articles with stock prices over time, for building and testing news-driven forecasts. `open-source` `AI` `intermediate` ★ 495
- [FinQA](https://github.com/czyssrs/FinQA) - Classic (2021) dataset of numerical reasoning questions over earnings report tables and text; still widely used to test LLM arithmetic. `open-source` `AI` `intermediate` ★ 418
- [TAT-QA](https://github.com/NExTplusplus/TAT-QA) - Question answering over hybrid table-and-text passages from annual reports, requiring arithmetic and counting. `open-source` `AI` `intermediate` ★ 150
- [Trillion Dollar Words](https://github.com/gtfintechlab/fomc-hawkish-dovish) - FOMC statements, minutes and speeches labelled hawkish or dovish, with models and a market analysis of the resulting measure. `open-source` `AI` `intermediate` ★ 77

### Look-ahead bias, leakage and overfitting

- [The Memorization Problem: Can We Trust LLMs' Economic Forecasts?](https://arxiv.org/abs/2504.14765) (Alejandro Lopez-Lira et al., 2025) - Finds LLMs recall exact pre-cutoff economic values, returns and headlines, and that masking or prompting does not stop it. `free` `AI` `intermediate`
- [Chronologically Consistent Large Language Models](https://arxiv.org/abs/2502.21206) (Songrun He et al., 2025) - ChronoBERT and ChronoGPT, trained only on text available up to each date, giving point-in-time models for leakage-free backtests. `free` `AI` `advanced`
- [Time Machine GPT](https://arxiv.org/abs/2404.18543) (Felix Drinkall et al., 2024) - Series of point-in-time language models, each trained only on text before its cutoff year, released for testing look-ahead bias. `free` `AI` `advanced`
- [The Deflated Sharpe Ratio](https://doi.org/10.3905/jpm.2014.40.5.094) (David H. Bailey, Marcos López de Prado, 2014) - Adjusts a Sharpe ratio for the number of trials, skew and fat tails, so a best-of-many backtest can be judged fairly. `paid` `AI` `advanced`
- [pypbo](https://github.com/esvhd/pypbo) - Python implementation of the probability of backtest overfitting, deflated Sharpe ratio and related performance tests. `open-source` `AI` `advanced` ★ 147

## Papers

Research papers on LLMs and agents in finance, machine learning for asset pricing and trading, time-series foundation models, and the classics they build on.

**Top picks**

- [Can ChatGPT Forecast Stock Price Movements?](https://arxiv.org/abs/2304.07619) (Alejandro Lopez-Lira et al., 2023) - Finds that LLM sentiment scores on news headlines predict next-day US stock returns; the starting point for LLM return-prediction work. `free` `AI` `beginner`
- [Financial Machine Learning](https://www.nber.org/papers/w31502) (Bryan Kelly and Dacheng Xiu, 2023) - Survey of how machine learning is used in empirical asset pricing, return prediction and portfolio choice, written for finance readers. `free` `AI` `intermediate`
- [Empirical Asset Pricing via Machine Learning](https://www.nber.org/papers/w25398) (Shihao Gu et al., 2018) - Compares linear models, trees and neural nets for predicting US stock returns; the paper most ML-in-asset-pricing work builds on. `free` `AI` `intermediate`
- [Chronos: Learning the Language of Time Series](https://arxiv.org/abs/2403.07815) (Abdul Fatir Ansari et al., 2024) - Tokenises scaled values into bins and trains language-model architectures on them, giving zero-shot probabilistic forecasts. `free` `AI` `intermediate`

### LLMs and agents in finance

- [Alpha-GPT](https://arxiv.org/abs/2308.00016) (Saizhuo Wang et al., 2023) - Human-in-the-loop system where an LLM turns trading ideas into formulaic alpha factors and refines them from backtest feedback. `free` `AI` `intermediate`
- [R&D-Agent-Quant](https://arxiv.org/abs/2505.15155) (Yuante Li et al., 2025) - Paper behind RD-Agent's quant scenario, where agents jointly search factors and models and report results on Chinese and US equities. `free` `AI` `advanced`
- [FinMem](https://arxiv.org/abs/2311.13743) (Yangyang Yu et al., 2023) - LLM trading agent with layered short, medium and long-term memory of news and filings, tested on single-stock trading. `free` `AI` `intermediate`
- [FinAgent](https://arxiv.org/abs/2402.18485) (Wentao Zhang et al., 2024) - Multimodal trading agent that reads price charts, news and tool outputs and reflects on past trades before acting. `free` `AI` `intermediate`
- [FinCon](https://arxiv.org/abs/2407.06567) (Yangyang Yu et al., 2024) - Manager and analyst LLM agents that update shared beliefs from trading outcomes, applied to single stocks and portfolios. `free` `AI` `advanced`
- [TradingAgents: Multi-Agents LLM Financial Trading Framework](https://arxiv.org/abs/2412.20138) (Yijia Xiao et al., 2024) - Paper behind the TradingAgents framework, splitting work across analyst, researcher, trader and risk-manager LLM roles that debate before trading. `free` `AI` `intermediate`
- [QuantAgent](https://arxiv.org/abs/2402.03755) (Saizhuo Wang et al., 2024) - Two-loop agent that writes and tests trading signals, storing what worked in a knowledge base that improves later attempts. `free` `AI` `advanced`
- [A Survey of Large Language Models for Financial Applications](https://arxiv.org/abs/2406.11903) (Yuqi Nie et al., 2024) - Longer 2024 survey covering financial LLM tasks, datasets, benchmarks and open problems. `free` `AI` `intermediate`
- [Large Language Model Agent in Financial Trading: A Survey](https://arxiv.org/abs/2408.06361) (Han Ding et al., 2024) - Review of LLM trading agent architectures, data inputs and reported backtest results, with notes on their weaknesses. `free` `AI` `intermediate`

### Machine learning for asset pricing and trading

- [The Virtue of Complexity in Return Prediction](https://www.nber.org/papers/w30217) (Bryan Kelly et al., 2022) - Argues that heavily over-parameterised models can predict returns better than small ones, with theory and evidence. `free` `AI` `advanced`
- [Artificial Intelligence Asset Pricing Models](https://www.nber.org/papers/w33351) (Bryan Kelly et al., 2025) - Puts a transformer inside the stochastic discount factor so each stock's pricing uses information from the others, cutting pricing errors. `free` `AI` `advanced`
- [Autoencoder Asset Pricing Models](https://doi.org/10.1016/j.jeconom.2020.07.009) (Shihao Gu, Bryan Kelly, Dacheng Xiu, 2021) - Conditional factor model whose betas come from a neural network on stock characteristics, extending linear latent-factor models. `paid` `AI` `advanced`
- [Characteristics are Covariances: A Unified Model of Risk and Return](https://doi.org/10.1016/j.jfineco.2019.05.001) (Bryan Kelly, Seth Pruitt, Yinan Su, 2019) - Instrumented PCA, which estimates latent factors with betas that vary with firm characteristics; the linear base for later deep factor models. `paid` `AI` `advanced`
- [Deep Learning in Asset Pricing](https://arxiv.org/abs/1904.00745) (Luyang Chen, Markus Pelger, Jason Zhu, 2019) - Estimates a stochastic discount factor with adversarial networks under no-arbitrage conditions, using macro and firm data. `free` `AI` `advanced`
- [(Re-)Imag(in)ing Price Trends](https://doi.org/10.1111/jofi.13268) (Jingwen Jiang, Bryan Kelly, Dacheng Xiu, 2023) - Trains convolutional networks on images of price charts and finds the learned patterns predict returns across markets and horizons. `paid` `AI` `intermediate`
- [Enhancing Time Series Momentum Strategies Using Deep Neural Networks](https://arxiv.org/abs/1904.04912) (Bryan Lim, Stefan Zohren, Stephen Roberts, 2019) - Deep momentum networks that output futures positions directly and train on a Sharpe-ratio loss instead of forecasting returns. `free` `AI` `intermediate`
- [DeepLOB](https://arxiv.org/abs/1808.03668) (Zihao Zhang et al., 2018) - Convolutional and LSTM network that predicts short-term price moves from raw limit order book data; a standard deep learning baseline for LOB work. `free` `AI` `advanced`
- [Deep Limit Order Book Forecasting](https://arxiv.org/abs/2403.09267) (Antonio Briola et al., 2024) - Large study of deep models on Nasdaq order books showing forecastability depends on each stock's microstructure, and that accuracy does not equal profit. `free` `AI` `advanced`

### Time-series foundation models

- [A decoder-only foundation model for time-series forecasting](https://arxiv.org/abs/2310.10688) (Abhimanyu Das et al., 2023) - The TimesFM paper, a patched decoder-only model pretrained on real and synthetic series that forecasts zero-shot. `free` `AI` `intermediate`
- [Kronos: A Foundation Model for the Language of Financial Markets](https://arxiv.org/abs/2508.02739) (Yu Shi et al., 2025) - Tokenises candlestick data from many exchanges and pretrains a decoder on it for price, volatility and synthetic-data tasks. `free` `AI` `advanced`
- [Financial Fine-tuning a Large Time Series Model](https://arxiv.org/abs/2412.09880) (Xinghong Fu et al., 2024) - Continues pretraining TimesFM on 100 million financial price points and tests its forecasts in mock trading against baselines. `free` `AI` `intermediate`
- [Are Language Models Actually Useful for Time Series Forecasting?](https://arxiv.org/abs/2406.16964) (Mingtian Tan et al., 2024) - Ablations showing that removing the LLM from LLM-based forecasters often keeps or improves accuracy at far lower cost. `free` `AI` `intermediate`
- [Foundation Models for Time Series Analysis: A Tutorial and Survey](https://arxiv.org/abs/2403.14735) (Yuxuan Liang et al., 2024) - Tutorial and taxonomy of time-series foundation models, useful context before choosing among Chronos, TimesFM, Moirai and others. `free` `AI` `intermediate`

### Classics the AI work builds on

- [Portfolio Selection](https://doi.org/10.2307/2975974) (Harry Markowitz, 1952) - Introduces mean-variance analysis and diversification as a trade-off between expected return and variance; the start of modern portfolio theory. `paid` `beginner`
- [The Pricing of Options and Corporate Liabilities](https://doi.org/10.1086/260062) (Fischer Black, Myron Scholes, 1973) - Derives the Black-Scholes formula by dynamic hedging and notes that corporate debt and equity can be priced as options. `paid` `intermediate`
- [Autoregressive Conditional Heteroscedasticity](https://doi.org/10.2307/1912773) (Robert F. Engle, 1982) - Introduces ARCH, letting variance depend on past shocks; the basis of GARCH and most volatility forecasting. `paid` `intermediate`
- [Common Risk Factors in the Returns on Stocks and Bonds](https://doi.org/10.1016/0304-405X(93)90023-5) (Eugene F. Fama, Kenneth R. French, 1993) - The Fama-French three-factor model, adding size and value factors to the market; the template for factor models used today. `free` `intermediate`
- [Returns to Buying Winners and Selling Losers](https://doi.org/10.1111/j.1540-6261.1993.tb04702.x) (Narasimhan Jegadeesh, Sheridan Titman, 1993) - Documents cross-sectional momentum, where stocks with strong 3 to 12 month returns keep outperforming over the following months. `paid` `intermediate`
- [Time Series Momentum](https://doi.org/10.1016/j.jfineco.2011.11.003) (Tobias J. Moskowitz, Yao Hua Ooi, Lasse Heje Pedersen, 2012) - Shows that an asset's own past 12-month return predicts its future return across futures markets; the evidence behind trend-following CTAs. `free` `intermediate`
- [... and the Cross-Section of Expected Returns](https://doi.org/10.1093/rfs/hhv059) (Campbell R. Harvey, Yan Liu, Heqing Zhu, 2016) - Counts hundreds of published factors and argues new ones need a t-statistic above about 3 because of multiple testing. `paid` `intermediate`
- [Optimal Execution of Portfolio Transactions](https://doi.org/10.21314/JOR.2001.041) (Robert Almgren, Neil Chriss, 2000) - The Almgren-Chriss framework that trades off market impact against price risk to produce an efficient frontier of execution schedules. `paid` `advanced`
- [High-Frequency Trading in a Limit Order Book](https://math.nyu.edu/inmemoriam/avellaneda/HighFrequencyTrading.pdf) (Marco Avellaneda, Sasha Stoikov, 2008) - The Avellaneda-Stoikov market-making model, deriving inventory-adjusted reservation prices and optimal quote spreads. Author copy. `free` `advanced`
- [Continuous Auctions and Insider Trading](https://doi.org/10.2307/1913210) (Albert S. Kyle, 1985) - The Kyle model of an informed trader, noise traders and a market maker, which defines price impact (Kyle's lambda) and how information enters prices. `paid` `advanced`

## Core quant stack

The traditional libraries that AI and ML quant work still runs on: backtesting, data handling, pricing, optimisation, execution and fast compute.

**Top picks**

- [vectorbt](https://vectorbt.dev/) - Vectorised backtester on pandas and Numba that runs thousands of parameter combinations at once; the quickest way to sweep and compare signal ideas. `open-source` `intermediate` ★ 10.2k
- [NautilusTrader](https://nautilustrader.io/) - Event-driven trading platform with a Rust core and Python API; the same strategy code runs in tick-level backtests and live on many venues. `open-source` `advanced` ★ 32.5k
- [Polars](https://docs.pola.rs/) - Multi-threaded DataFrame library in Rust with a lazy query engine; handles tick-scale data far faster and in less memory than pandas. `open-source` `intermediate` ★ 40.8k
- [QuantLib](https://www.quantlib.org/) - The reference C++ library for pricing options, bonds, swaps and curves, with Python bindings; what banks' in-house libraries are measured against. `open-source` `advanced` ★ 7.9k
- [CVXPY](https://www.cvxpy.org/) - Write convex optimisation problems in maths-like Python and pass them to many solvers; the base for custom portfolio constructions with real constraints. `open-source` `intermediate` ★ 6.4k

### Backtesting and research frameworks

- [LEAN](https://www.lean.io/) - QuantConnect's C# engine with Python support for equities, futures, options and crypto; run it locally or on QuantConnect's hosted data and cloud. `open-source` `intermediate` ★ 23.1k
- [Zipline Reloaded](https://zipline.ml4trading.io/) - Maintained fork of Quantopian's daily-bar equity backtester with its Pipeline API for cross-sectional factor research. `open-source` `intermediate` ★ 2k
- [Backtesting.py](https://kernc.github.io/backtesting.py/) - Small single-asset backtester with a short API, built-in parameter optimisation and interactive Bokeh result charts; a good first framework. `open-source` `beginner` ★ 9.4k
- [Alphalens Reloaded](https://alphalens.ml4trading.io/) - Maintained fork of Quantopian's factor tear sheets for information coefficient, quantile returns and turnover for a cross-sectional signal. `open-source` `intermediate` ★ 715
- [Freqtrade](https://www.freqtrade.io/en/stable/) - Crypto trading bot with backtesting, hyperparameter search, dry runs and live trading across CCXT exchanges; the largest open-source crypto bot community. `open-source` `intermediate` ★ 58.1k

### Data handling and analysis

- [pandas](https://pandas.pydata.org/) - The DataFrame library most quant code and interview take-homes assume; time-series indexing, resampling and joins are the daily tools. `open-source` `beginner` ★ 50.8k
- [DuckDB](https://duckdb.org/) - In-process SQL database that queries Parquet and CSV files directly, including as-of joins; turns a laptop into a fast research warehouse. `open-source` `intermediate` ★ 44.2k
- [NumPy](https://numpy.org/) - The array library under nearly every scientific Python package; vectorised maths and random sampling for simulations. `open-source` `beginner` ★ 33.7k
- [statsmodels](https://www.statsmodels.org/) - Regression, ARIMA, cointegration and stationarity tests with full statistical output; the standard for econometrics in Python. `open-source` `intermediate` ★ 11.8k
- [arch](https://bashtage.github.io/arch/) - GARCH-family volatility models, unit-root tests and bootstraps for dependent data; the go-to for volatility forecasting in Python. `open-source` `intermediate` ★ 1.7k
- [TA-Lib (Python)](https://ta-lib.github.io/ta-lib-python/) - Python wrapper for the C TA-Lib library with about 150 technical indicators and candlestick patterns, fast on NumPy arrays and pandas. `open-source` `beginner` ★ 12.6k
- [yfinance](https://ranaroussi.github.io/yfinance/) - Downloads free Yahoo Finance prices, fundamentals and option chains; fine for learning and prototypes, unofficial and not for production. `open-source` `beginner` ★ 26.2k
- [OpenBB](https://docs.openbb.co/) - Open-source data platform that puts dozens of free and paid market data providers behind one Python and REST interface. `open-source` `beginner` ★ 76.6k
- [ArcticDB](https://arcticdb.io/) - Man Group's DataFrame database on S3 or local disk, with versioning and time-travel reads; built for storing large tick and factor histories. `open-source` `intermediate` ★ 3.1k
- [exchange_calendars](https://github.com/gerrymanoim/exchange_calendars) - Trading sessions, holidays and early closes for 50+ exchanges; prevents subtle date bugs when aligning data or scheduling jobs. `open-source` `beginner` ★ 700
- [EdgarTools](https://edgartools.readthedocs.io/) - Reads SEC EDGAR filings, XBRL financial statements and insider and fund holdings into Python objects and DataFrames, free and without an API key. `open-source` `beginner` ★ 3k
- [Databento Python client](https://databento.com/docs) - Client for Databento's exchange-grade tick and order-book data; the client is open-source, data is pay-as-you-go with free starting credit. `freemium` `intermediate` ★ 347

### Options and derivatives pricing

- [py_vollib](https://vollib.org/) - Black, Black-Scholes and Black-Scholes-Merton prices, Greeks and implied volatility using Jaeckel's fast and accurate implied-vol algorithm. `open-source` `beginner` ★ 455
- [FinancePy](https://financepy-org.github.io/FinancePy/) - Pure-Python, Numba-accelerated pricing of equity, FX, rates and credit derivatives; easier to read and modify than QuantLib for learning. `open-source` `intermediate` ★ 3.3k

### Portfolio optimisation and risk

- [skfolio](https://skfolio.org/) - Portfolio optimisation with a scikit-learn interface, so models can be cross-validated, tuned and compared out of sample. `open-source` `intermediate` ★ 2.8k
- [Riskfolio-Lib](https://riskfolio-lib.readthedocs.io/en/latest/) - Mean-risk, risk parity and hierarchical portfolio models over two dozen risk measures, built on CVXPY. `open-source` `intermediate` ★ 4.7k
- [PyPortfolioOpt](https://pyportfolioopt.readthedocs.io/) - Mean-variance, Black-Litterman, hierarchical risk parity and covariance shrinkage with clear docs; the easiest place to start. `open-source` `beginner` ★ 6.3k
- [Cvxportfolio](https://www.cvxportfolio.com/) - Multi-period portfolio optimisation and simulation with transaction and holding costs, from the Stanford group behind CVXPY. `open-source` `advanced` ★ 1.3k

### Execution and broker APIs

- [IBKR TWS API](https://www.interactivebrokers.com/campus/ibkr-api-page/twsapi-doc/) - Interactive Brokers' official API for Python, Java and C++ through TWS or IB Gateway; reaches stocks, options, futures and FX worldwide. `free` `intermediate`
- [ib_async](https://ib-api-reloaded.github.io/ib_async/) - Community successor to the archived ib_insync; wraps the IBKR API in a synchronous or asyncio Python interface that is far simpler than the official one. `open-source` `intermediate` ★ 1.8k
- [Alpaca Python SDK](https://alpaca.markets/sdks/python/) - Official SDK for Alpaca's commission-free US stock, options and crypto API, with a free paper-trading account for testing. `open-source` `beginner` ★ 1.6k
- [CCXT](https://docs.ccxt.com/) - One unified API for market data and order placement on 100+ crypto exchanges, in Python, JavaScript, PHP, C# and Go. `open-source` `beginner` ★ 45.3k
- [Hummingbot](https://hummingbot.org/) - Framework for running market-making and arbitrage bots on centralised and decentralised crypto exchanges, with many connectors. `open-source` `intermediate` ★ 21.8k
- [QuickFIX](https://quickfixengine.org/) - C++ engine for the FIX protocol, the message standard between brokers and exchanges, with Python bindings and Java and Go ports. `open-source` `advanced` ★ 2k

### Visualisation and reporting

- [QuantStats](https://github.com/ranaroussi/quantstats) - Turns a return series into a full HTML tear sheet of metrics, drawdowns and monthly returns against a benchmark in one call. `open-source` `beginner` ★ 8.1k
- [Plotly](https://plotly.com/python/) - Interactive charts in Python, including candlesticks and 3D surfaces, that render in notebooks and export to HTML. `open-source` `beginner` ★ 19k
- [Streamlit](https://streamlit.io/) - Turns a Python script into a shareable web app with widgets and charts; the fastest route from a notebook to a research dashboard. `open-source` `beginner` ★ 46.8k

### Performance and high-performance computing

- [Numba](https://numba.pydata.org/) - JIT-compiles numeric Python loops to machine code with one decorator; the quickest fix for slow path-dependent backtest or simulation loops. `open-source` `intermediate` ★ 11.2k
- [JAX](https://docs.jax.dev/) - NumPy-style arrays with automatic differentiation and compilation to GPU and TPU; good for Monte Carlo pricing and exact Greeks. `open-source` `advanced` ★ 36.8k
- [Ray](https://www.ray.io/) - Spreads Python work across cores and machines with little code change; used for large parameter sweeps and distributed backtests. `open-source` `intermediate` ★ 44.6k
- [PyO3](https://pyo3.rs/) - Rust bindings for Python, used by Polars and NautilusTrader; the standard way to move a hot path to Rust and call it from Python. `open-source` `advanced` ★ 16.5k
- [hftbacktest](https://hftbacktest.readthedocs.io/) - Rust and Numba backtester that replays full order-book data with feed and order latency and queue position, for market-making research. `open-source` `advanced` ★ 5.3k

## Market data

Where to get prices, fundamentals, macro, crypto and alternative data, free and professional.

**Top picks**

- [Databento](https://databento.com/) - Exchange-direct tick, order-book and bar data for US equities, futures and options, billed by usage; new accounts get $125 of historical credit. `paid` `advanced` ★ 347
- [SEC EDGAR APIs](https://www.sec.gov/search-filings/edgar-application-programming-interfaces) - Free JSON endpoints for every US filer's submissions and XBRL financial facts, plus bulk archives; requests must send a User-Agent with contact details. `free` `intermediate`
- [FRED](https://fred.stlouisfed.org/docs/api/fred/) - The St. Louis Fed's database of over 800,000 economic series, with a free API key and point-in-time vintages through ALFRED. `free` `beginner`
- [Kenneth French Data Library](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library.html) - Fama-French factor returns and sorted portfolios, US and international, updated monthly; the reference series for factor research. `free` `beginner`
- [WRDS](https://wrds-www.wharton.upenn.edu/) - Wharton's platform that most universities license for CRSP, Compustat, IBES, TAQ and OptionMetrics; check your library for a student login. `paid` `intermediate`

### Free market data

- [Alpha Vantage](https://www.alphavantage.co/) - REST API for stock, FX, crypto and economic series plus technical indicators; the free key allows 25 requests a day. `freemium` `beginner`
- [Massive (formerly Polygon.io)](https://massive.com/) - US stocks, options, FX and crypto API; the free plan gives 5 calls a minute, end-of-day and minute bars, and two years of history. `freemium` `intermediate` ★ 1.5k
- [Tiingo](https://www.tiingo.com/) - Clean end-of-day prices with 30+ years of history, IEX intraday and news; free plan allows 1,000 requests a day and 500 symbols a month. `freemium` `beginner`
- [Financial Modeling Prep](https://site.financialmodelingprep.com/) - Prices, financial statements, ratios and transcripts over one API; the free plan gives 250 calls a day of end-of-day data with about five years of history. `freemium` `beginner`
- [Finnhub](https://finnhub.io/) - Quotes, company news, earnings and fundamentals API; the free key allows 60 calls a minute, while historical candles need a paid plan. `freemium` `beginner`
- [Alpaca Market Data](https://docs.alpaca.markets/docs/about-market-data-api) - Broker data API whose free plan streams real-time IEX quotes and serves US stock bars since 2016 at 200 requests a minute. `freemium` `intermediate` ★ 1.6k
- [Stooq](https://stooq.com/) - Free daily and intraday price history for stocks, indices, FX and futures, downloadable in bulk as CSV with no API key. `free` `beginner`

### Fundamental and macro data

- [World Bank Open Data](https://data.worldbank.org/) - Development indicators for every country, such as GDP, inflation and trade, with a keyless REST API for annual series back to 1960. `free` `beginner`
- [AQR Datasets](https://www.aqr.com/Insights/Datasets) - Monthly factor series published by AQR, such as quality minus junk, betting against beta, time-series momentum and century-long factor data. `free` `intermediate`
- [Open Source Asset Pricing](https://www.openassetpricing.com/) - Chen and Zimmermann's replications of published cross-sectional stock predictors, with signal and portfolio files and the code that builds them. `free` `advanced` ★ 1.1k
- [JKP Global Factor Data](https://jkpfactors.com/) - Jensen, Kelly and Pedersen's 153 factors across 93 countries, free for non-commercial use with the code that builds them from raw data. `free` `advanced`

### Alternative data

- [Google Trends](https://trends.google.com/trends/) - Relative search interest by term, region and time, free on the web; the official API opened in 2025 as an alpha with access by application. `free` `beginner`
- [Quiver Quantitative](https://www.quiverquant.com/) - Congressional trades, lobbying, government contracts and insider data; browsing the site is free and the API starts at $30 a month. `freemium` `beginner`
- [GDELT Project](https://www.gdeltproject.org/) - Open database of world news events, tone and themes updated every 15 minutes, queryable free through its APIs or Google BigQuery. `free` `intermediate`
- [FINRA Data](https://www.finra.org/finra-data) - Free US short interest, daily short-sale volume, off-exchange (ATS) volume and corporate bond trade data, with a query API. `free` `intermediate`
- [Kalshi API](https://docs.kalshi.com/) - Prediction-market API whose public endpoints return markets, order books and trades without an account, giving event probabilities as data. `free` `intermediate`

### Crypto data

- [Binance Public Data](https://data.binance.vision/) - Free daily and monthly dumps of Binance spot and futures trades, aggregated trades and klines, with download scripts in the repository. `free` `intermediate` ★ 2.7k
- [CoinGecko API](https://docs.coingecko.com/) - Prices, market caps, volumes and exchange data for thousands of coins; the free Demo key gives 10,000 calls a month. `freemium` `beginner`
- [Tardis.dev](https://tardis.dev/) - Tick-level trades, full order-book updates and funding for major crypto venues; the first day of each month downloads free without a key. `paid` `advanced` ★ 151
- [DefiLlama API](https://api-docs.defillama.com/) - Free keyless API for DeFi total value locked, protocol fees, stablecoin supply and yields across chains; a paid tier adds more endpoints. `freemium` `intermediate`
- [Dune](https://dune.com/) - SQL over decoded on-chain data from many blockchains; the free plan runs queries and dashboards on a monthly credit allowance. `freemium` `intermediate`
- [Kaiko](https://www.kaiko.com/) - Institutional crypto trade, order-book and reference-rate data sold by licence; a free research account gives reports, and trials are by request. `paid` `advanced`

### Professional and academic data

- [CRSP](https://www.crsp.org/) - Survivorship-free US stock returns, prices and delistings back to 1925, the standard for academic equity research; usually reached through WRDS. `paid` `advanced`
- [Bloomberg Terminal](https://professional.bloomberg.com/products/bloomberg-terminal/) - The desk standard for prices, news and analytics across asset classes; many universities have terminals in a finance lab for students. `paid` `intermediate`
- [LOBSTER](https://lobsterdata.com/) - Reconstructed Nasdaq limit order books from 2007 at nanosecond resolution for academic subscribers; free sample days exist for a few large stocks. `paid` `advanced`
- [OptionMetrics](https://optionmetrics.com/) - IvyDB historical option prices, implied volatilities and Greeks, the standard options dataset in research; usually accessed through WRDS. `paid` `advanced`

## Follow

Where new AI and quant research, tools and discussion show up first.

**Top picks**

- [arXiv Quantitative Finance](https://arxiv.org/archive/q-fin) - The q-fin preprint archive, with daily new listings across pricing, portfolio management, statistical finance and market microstructure. `free` `advanced`
- [Quantitative Finance Stack Exchange](https://quant.stackexchange.com/) - Moderated Q&A site for pricing, risk, statistics and market microstructure questions, with an archive of answered questions worth searching first. `free` `intermediate`
- [Signals and Threads](https://signalsandthreads.com/) - Jane Street's podcast where its engineers and traders discuss the technology behind trading, from compilers and networking to ML and market data. `free` `intermediate`

### Forums and Q&A

- [r/quant](https://www.reddit.com/r/quant/) - Subreddit for working and aspiring quants; recruiting threads, compensation talk, interview reports and career questions dominate. `free` `beginner`
- [r/algotrading](https://www.reddit.com/r/algotrading/) - Subreddit for retail systematic traders sharing backtests, data sources, broker APIs and strategy ideas; read results with healthy suspicion. `free` `beginner`
- [QuantConnect Forum](https://www.quantconnect.com/forum/) - Community board of the QuantConnect platform where users post algorithms, backtest results and questions about the LEAN engine and data. `free` `intermediate`

### Newsletters

- [Quantocracy](https://quantocracy.com/) - Aggregator that collects new quant blog posts and papers each day, with a daily digest; an easy way to follow the independent quant blog scene. `free`
- [Money Stuff](https://www.bloomberg.com/account/newsletters/money-stuff) - Matt Levine's near-daily Bloomberg Opinion newsletter explaining deals, market structure, fraud and trading-firm news in plain, funny prose. `free` `beginner`

### Podcasts and video

- [Flirting with Models](https://www.flirtingwithmodels.com/) - Corey Hoffstein's long-form interviews with systematic investors and researchers on how their models, risk and portfolio processes work. `free` `intermediate`
- [Jane Street Tech Talks](https://www.janestreet.com/tech-talks/) - Recorded talks with transcripts from Jane Street's speaker series, mostly on programming languages, systems and performance engineering. `free` `advanced`

### Conferences and research venues

- [SSRN Financial Economics Network](https://www.ssrn.com/index.cfm/en/fen/) - SSRN's finance section, where most academic finance working papers appear first; download rankings show what the field is reading. `free` `advanced`
- [ACM ICAIF](https://icaif2026.org/) - ACM's yearly conference on AI in finance, bringing academic and industry papers on ML, LLMs and agents for markets; 2026 edition held in Milan. `paid` `AI` `advanced`

## Contributing

Suggest a resource with the [form](../../issues/new/choose), or edit the YAML in [`data/`](data) and open a pull request: the README, the site and the catalog are generated from it. See [CONTRIBUTING.md](CONTRIBUTING.md) for what gets in.

## License

[CC0 1.0](LICENSE): to the extent possible under law, the authors have waived all copyright and related rights to this list.
