---
name: company-snapshot
description: A quick picture of one stock: what the company is, its price and recent move, valuation, the analysts' view, the next earnings date and the latest news. Use it when the user asks for an overview of a company, how a stock is doing, or what to know about it at a glance.
metadata:
  group: Companies
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A snapshot is a quick picture of one stock. It is good when the pieces fit together and each figure carries its date: what the company is (sector, size), where the price stands and how it has moved, how the market values it, what the analysts expect, and what is coming next.

## Data in Claude

Gather these in one round of parallel calls:
- `get_quote` for the price, change and 52-week range
- `get_company_info` profile for the business, sector and industry; `get_statistics` for market cap, P/E, forward P/E and price to sales
- `get_analyst_data` ratings and price_target for the consensus and target; `get_earnings` for the next earnings date
- `get_time_series` for about three months of daily bars (outputsize 70)
- `get_company_news` for the latest headlines

Then run `python3 -I ../_tools/price_metrics.py <bars file>` for the move over a month and three months and the volatility.

For a Korean company, use the DART tools (search_company with the Korean name or 6-digit code, get_financial_summary, search_disclosures) in place of Twelve Data fundamentals.

## Method

A snapshot shows where things stand. A reason for a move comes from a headline that states it, cited; without one the cause is unreported. When the user wants a view on the company rather than a picture of it, a deeper analysis goes further.
