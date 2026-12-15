# Tool map: TradingAgents app → Claude

The skills in this folder were written for the TradingAgents app (TauricResearch/TradingAgents,
Apache-2.0). They have been adapted to run in Claude with the Twelve Data connector, web search
and Python. Use this map whenever a skill names a data source.

| TradingAgents tool | In Claude |
|---|---|
| quote | Twelve Data `get_quote` (several symbols comma-separated) |
| profile (sector, size, P/E, P/S) | `get_company_info` (profile) + `get_statistics` |
| estimates (consensus, targets, next date) | `get_analyst_data` (ratings, price_target, earnings_estimate, revenue_estimate, eps_trend) + `get_earnings` |
| statements | `get_financials` (income_statement / balance_sheet / cash_flow, annual / quarterly) |
| price_history | `get_time_series` interval 1day, outputsize 260 for a year; save the JSON to a file |
| returns_risk, beta | `python3 -I _tools/price_metrics.py <files> --benchmark SPY --rf <T-bill %>` |
| technicals / indicators | `get_technical_indicator` (RSI, MACD, SMA, BBANDS, ATR, STOCH, ADX, OBV …); use outputsize for history |
| news | `get_company_news`, then web search for coverage of a move |
| filings, filing_section | `get_regulatory_data` edgar_filings, then web fetch of the filing on sec.gov |
| macro_series, markets macro / yield_curve / rates / credit / volatility | web search (FRED, Treasury, Fed pages); ETF proxies via Twelve Data: SGOV/IEF/TLT (rates), HYG vs IEF (credit), VIXY (volatility), UUP (dollar) |
| markets sectors, sector_rotation | the 11 SPDR sector ETFs (XLK XLF XLV XLE XLI XLY XLP XLU XLB XLRE XLC) through `get_quote` and `price_metrics.py` |
| screen (rank a sector by a statement line) | `get_financials` on the sector ETF's top holdings (`get_etf_data` composition) |
| dcf | `python3 -I _tools/dcf.py inputs.json` (WACC, value per share, sensitivity grid, implied growth) |
| portfolio_risk, optimize_portfolio | `python3 -I _tools/portfolio_risk.py <files> --weights SYM=w,... [--optimize]` |
| comps (peer multiples) | `get_statistics` for the company and each peer; median and range in Python |
| prediction_markets | web search for CME FedWatch probabilities |
| calc | Python |
| specialist agents (Equity Research, Quant Research, Macro Strategy, Risk Analysis) | staged sections written in turn; subagents only when the user asks |
| recall_memory, record_decision, update_plan | earlier context is background only; state a rating with its date, price and horizon; a task list for progress |

Rules that carry over from the original app:
- Every figure carries its date (and its period for economic data).
- A cause for a move needs a source that states it; otherwise say the cause is unreported.
- A value the tools could not get is written as not available, never estimated from memory.
- If a Twelve Data call is blocked by the plan, say so and use the ETF proxy or web search.
