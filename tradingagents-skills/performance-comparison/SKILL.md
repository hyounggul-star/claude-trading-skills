---
name: performance-comparison
description: Two to five instruments side by side: returns over several windows, volatility, drawdowns, risk-adjusted return, beta against the market, and, for companies, fundamentals and valuation. Use it when the user asks to compare stocks, funds or other instruments, how they performed against each other, or which of several did better on some measure.
metadata:
  group: Markets
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A performance comparison sets the instruments the user names side by side on the same measures. It is fair when like is compared with like: the same dates, windows and measures for every instrument, so a difference in the table is a difference in the instruments.

## Data in Claude

1. Fetch daily bars for all instruments together with one Twelve Data `get_time_series` call (comma-separated symbols, interval 1day, outputsize 260), plus SPY when market risk matters. A multi-symbol call is refused above 1000 data points, so split it into calls of three symbols when needed. Save each result to a file.
2. Run `python3 -I ../_tools/price_metrics.py <files> --benchmark SPY --rf <T-bill yield %>` once over all of them. It aligns them on shared dates and returns returns over 1w/1m/3m/6m/1y, volatility, drawdowns, Sharpe, Sortino, Calmar, the position against the 50- and 200-day averages, beta and the correlation matrix.
3. Get the T-bill yield by web search (or use SGOV's yield) and state its date.
4. For companies, add what the question turns on: `get_statistics` for valuation and size, `get_financials` for growth and margins (the same statement and period type for each), `get_analyst_data` for expectations. For ETFs, `get_etf_data` summary for expense ratio and size.

## Method

A table with the same columns for each instrument shows the differences at a glance; a figure missing for one instrument is worth saying in its place. The period the figures cover belongs with them, since a ranking over one window can reverse over another. Whether a company is cheap against its industry is a different question, answered by peers the method chooses (relative-valuation).
