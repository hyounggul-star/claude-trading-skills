---
name: earnings-preview
description: What a company's next earnings report needs to show: the date, the consensus for EPS and revenue, the recent trend of results, how the stock has moved into the report, and what to watch. Use it when the user asks about upcoming earnings, what to expect from a report, or what it needs to show.
metadata:
  group: Companies
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

An earnings preview sets out what is expected of the next report and what it needs to show. It is good when expectations and the recent record sit side by side, so the reader sees where the bar is and how the company has been tracking toward it.

## Data in Claude

- `get_earnings` (symbol) for the next date and the history of actual EPS against estimates; a date not yet announced is worth saying. For the week's reporting calendar, `get_earnings` with calendar=True and a date range.
- `get_analyst_data` earnings_estimate and revenue_estimate for the consensus, eps_trend and eps_revisions for how it has moved, ratings and price_target for the analysts' view.
- `get_financials` income_statement, quarterly, for the last four or five quarters: revenue, gross margin, operating income and diluted EPS against the year before, with growth worked out in Python.
- About three months of daily bars through `get_time_series` and `../_tools/price_metrics.py` for how the stock has moved into the report and its volatility.
- `get_company_news` and web search for guidance, product and demand news.

## Method

What the report needs to show is an inference from these, marked as one. Twelve Data gives past surprises through `get_earnings`, so the record of beats and misses can be stated; an options-implied move is not available from these tools and stays outside what the preview states unless a cited source gives it.
