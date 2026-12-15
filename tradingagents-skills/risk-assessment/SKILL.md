---
name: risk-assessment
description: The risks of holding one stock or other instrument: price risk (volatility, drawdowns, VaR, risk-adjusted return, beta against the market), balance-sheet health, and the events that could move it, with what would change the view. Use it when the user asks how risky a holding is, about its downside, or what could make it lose.
metadata:
  group: Risk
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A risk assessment weighs what could go wrong with holding an instrument, and what would show it early. It is good when it fits the instrument and separates the kinds of risk: how the price has behaved, how sound the balance sheet is, and which events lie ahead. An ETF, a future or a crypto pair has no balance sheet, so its assessment rests on price and events.

## Data in Claude

1. **Price risk**: a year of daily bars for the instrument and its benchmark (SPY for a US stock) through one `get_time_series` call, then `python3 -I ../_tools/price_metrics.py <files> --benchmark SPY --rf <T-bill yield %>`. It returns volatility (last 20 sessions against the year), the deepest drawdown with its dates and whether it recovered, one-day 95% VaR and expected shortfall, Sharpe, Sortino and Calmar, and beta with its standard error. Get the T-bill yield by web search and state its date.
2. **Balance sheet** (companies only): `get_financials` balance_sheet and cash_flow, quarterly and annual, for debt against cash, interest cover (operating income over interest expense) and free cash flow, and how they changed.
3. **Event risk**: `get_earnings` for the next date, `get_analyst_data` (eps_trend, eps_revisions) for estimate direction, `get_company_news` and web search for guidance, litigation and regulation.
4. **ETFs**: `get_etf_data` composition for concentration in the top holdings, and risk for its own reported figures.

## Method

Sortino counts only downside volatility, which suits an instrument whose swings are lopsided; Calmar sets the annualized return against the deepest drawdown, the loss a holder actually sat through. Historical measures describe the window they come from, which is how they read best, rather than as forecasts. Where the user has stated a loss limit, compare the drawdown and the stress figures with it. A holding inside a portfolio also carries risk through what it moves with, which a portfolio review measures.
