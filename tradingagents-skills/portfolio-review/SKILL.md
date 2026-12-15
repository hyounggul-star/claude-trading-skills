---
name: portfolio-review
description: How a set of holdings behaves together: weights and concentration, correlation, combined volatility, drawdown and tail risk, each holding's share of the risk, and beta against a benchmark, with alternative weightings when asked. Use it when the user asks how risky or diversified a portfolio is, what drives its risk, how its holdings work together, or how other weights would compare.
metadata:
  group: Risk
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A portfolio review looks at holdings as one position, where weights and correlation decide the risk more than any single holding does. It is good when it shows where the risk actually sits: a holding with a modest weight can carry a large share of the variance, and holdings that move together diversify less than their count suggests.

## Data in Claude

1. The weights are the user's, by value. When the user gives share counts, each holding's value is its shares times the latest price from `get_quote`, worked out in Python. Cash parked in a T-bill ETF (SGOV, say) is a holding like any other.
2. Daily bars for every holding and the benchmark (SPY for US stocks) through `get_time_series` over a common period such as a year (outputsize 260); split calls to stay under 1000 data points each. Save each result to a file.
3. Run `python3 -I ../_tools/portfolio_risk.py <files> --weights SYM=w,... --benchmark SPY --rf <T-bill yield %>`. It returns returns, volatility, the deepest drawdown, one-day VaR and expected shortfall, Sharpe, Sortino and Calmar, the correlation matrix, each holding's share of the variance, the effective number of holdings by weight and by risk, and beta against the benchmark.
4. `../_tools/price_metrics.py` on the same bars shows each holding alone beside the whole.
5. Only when the user asks how other weights would compare, add `--optimize`: it gives the weights the history implies for the least volatile mix, equal risk contributions and the highest Sharpe, each measured on the same bars.

## Method

Minimum variance and risk parity rest on the covariance alone; maximum Sharpe also rests on mean returns, which are noisy and may not repeat, so these weights read as what the window implied, as analysis rather than a recommendation. If the user has said not to propose target weights or rebalancing, do not run `--optimize` and do not suggest weights. Every figure describes its window, on the dates all holdings share, at constant weights rebalanced daily; a holding with a short history shortens the window for all of them, which is worth saying.
