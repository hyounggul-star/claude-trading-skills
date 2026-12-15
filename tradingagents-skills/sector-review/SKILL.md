---
name: sector-review
description: One sector over a window: its performance against the market, where it stands in the sector rotation, its leading and lagging companies on fundamentals, and the spread of valuations within it. Use it when the user asks how a sector is doing, whether it is leading or lagging the market, or which companies lead it.
metadata:
  group: Markets
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A sector review looks at one sector over a window the question sets: how it has done against the market, where it stands among the other sectors, which companies lead it on results, and how the market values them. It is good when price performance, fundamentals and valuation are kept apart and then read together, since a sector can rally on rising multiples while its earnings stall.

## Data in Claude

1. **Performance**: the sector's SPDR ETF (XLK technology, XLF financials, XLV health care, XLE energy, XLI industrials, XLY consumer discretionary, XLP consumer staples, XLU utilities, XLB materials, XLRE real estate, XLC communication) and SPY through `get_time_series`, then `../_tools/price_metrics.py --benchmark SPY` for returns, volatility, drawdowns and beta. The script also gives each one's position against its 200-day average; `get_technical_indicator` RSI with outputsize 60 shows how RSI has moved.
2. **Rotation**: run the same script over all eleven sector ETFs and SPY (split the bar requests to stay under 1000 data points per call) and rank them by 1-week and 1-month return. Leadership by defensive sectors (XLP, XLV, XLU) reads as risk-off, by cyclical and growth sectors as risk-on.
3. **Leaders and laggards**: `get_etf_data` composition for the ETF's top holdings, then `get_financials` (annual income statement) for each to rank by revenue or operating income and its change from the year before.
4. **Valuation spread**: `get_statistics` for the leaders and a few others of their sub-industry; median and range of the multiples in Python.

## Method

Rankings from a single session describe that session, so a trend over the window comes from the price history. A sector ETF weights its holdings by market value, so its largest companies drive much of its return. Filed annual statements can be well behind the price; the latest year most companies have filed is the fair one, and companies without a value are counted rather than ranked.
