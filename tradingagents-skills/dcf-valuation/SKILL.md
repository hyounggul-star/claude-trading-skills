---
name: dcf-valuation
description: An intrinsic value for a company from a discounted cash flow, with every assumption stated and a sensitivity grid. Use it when the user asks what a company is worth, whether it is over- or undervalued on fundamentals, or for a DCF.
metadata:
  group: Valuation
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A DCF turns stated assumptions into a value, so the assumptions are the substance: each one with its value and where it came from or why it was chosen. A good one lets the reader change any assumption in their head and see what follows.

## Data in Claude

1. `get_statistics` for market cap, shares outstanding, total debt and cash (fall back to `get_financials` balance_sheet for debt and cash); `get_quote` for the price.
2. `get_financials` cash_flow: annual for history, and the last four quarters summed in Python for trailing twelve months. Free cash flow is operating cash flow minus capital expenditure; that is `base_fcf`.
3. A year of daily bars for the company and SPY through `get_time_series`, then `../_tools/price_metrics.py --benchmark SPY` for beta (with its standard error).
4. The 10-year Treasury yield by web search, as the risk-free rate, with its date.
5. Pre-tax cost of debt: interest expense over debt from `get_financials`, or the risk-free rate plus a spread. Tax rate: income tax over pre-tax income, or the statutory 21% for a US company, stated which.
6. Growth stages from the company's recent growth (`get_financials`) and consensus (`get_analyst_data` growth_estimates, revenue_estimate).
7. Write the inputs to a JSON file and run `python3 -I ../_tools/dcf.py inputs.json`. It returns WACC, enterprise and equity value, value per share, the terminal value's share of the total, a WACC × terminal-growth sensitivity grid and the first-stage growth the current price implies.

## Method

An equity risk premium of 4 to 6% is the usual range. Terminal growth above long-run nominal growth (2 to 3%) would have the company outgrow the economy forever, which is why it stays at or below it. The sensitivity grid shows which assumption moves the value most, and the price today implies what would have to be true; both tell the reader more than a single number, which is why a DCF reads as a range under its assumptions rather than a price target. When the terminal value is most of the total, say so: the value then rests mostly on the far future. A company with negative free cash flow needs explicit flows year by year (the `fcf` list), justified or flagged. Banks and insurers are poorly served by a free-cash-flow DCF; say so and point to relative valuation.
