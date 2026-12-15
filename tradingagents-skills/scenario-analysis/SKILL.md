---
name: scenario-analysis
description: Bull, base and bear cases for a company or a position, each with the drivers that make it, the value or move it implies, and what would show it is unfolding. Use it when the user asks what could happen, for upside and downside, or for the range around a view.
metadata:
  group: Valuation
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

Scenario analysis replaces one point estimate with the range a view lives in. Each case rests on a few drivers that genuinely differ between the cases (growth, margins, the multiple, rates, an event's outcome), so the cases explain why they differ rather than only by how much.

## Data in Claude

- Drivers from the record: `get_financials` (growth, margins), `get_analyst_data` (growth_estimates, price_target high and low for the spread of views), and the macro backdrop (macro-outlook).
- A value for each case, by one of:
  - a DCF: run `../_tools/dcf.py` once per case with that case's growth, margin-driven free cash flow and discount rate (dcf-valuation);
  - peers' multiples: the case's earnings or sales times a multiple from the peer range (relative-valuation);
  - a price move: for an index or ETF, a move sized by its historical volatility and drawdowns from `../_tools/price_metrics.py`.
- Compute the skew in Python: upside in the bull case against downside in the bear case, from today's price.

## Method

The base case is the outcome the evidence supports most; the bull and bear cases are what plausible changes in those drivers would bring, not the extremes. Each case states its drivers' values and where they come from, and what it implies. The skew between the cases, how much more there is on one side than the other, often says more than the base case alone. Probabilities help when the evidence supports them; stated without support they add false precision.

Each case is also something to watch: the signs that would show it unfolding (a margin print, a guidance change, a rate decision) let the reader act on it later. Build the cases from four angles in turn: the company's drivers (fundamentals), the backdrop (macro), the price paths (volatility and history), and the bear case's tail (what could make it worse than the bear case).
