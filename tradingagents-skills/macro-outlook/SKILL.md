---
name: macro-outlook
description: The state of the US economy and the markets' macro picture: growth, labor, inflation, policy rates and expectations, the yield curve, credit and volatility. Use it when the user asks about the economy, the Fed, rates or inflation, or for a macro backdrop.
metadata:
  group: Markets
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A macro outlook reads the economy and what markets expect of it: growth and labor, inflation, policy, rates and the curve, credit and volatility. It is good when each figure carries its period and when it became known, since economic data arrives after the period it describes, and when market-implied expectations sit beside the data they anticipate.

## Data in Claude

- **Economic data** (CPI and core CPI, the unemployment rate, payrolls, GDP, ISM, jobless claims): web search for the latest release, with the year in the query. Prefer the issuing agency or FRED. Record the period, the release date and the change from a year earlier.
- **Rates and the curve**: web search for the 2-year, 10-year and 10-year real (TIPS) yields and the 10-year breakeven; compute the 2s10s spread in Python. Treasury ETFs through Twelve Data (SGOV short, IEF intermediate, TLT long) show how bond prices moved.
- **Credit**: HYG against IEF over the window through `get_time_series` and `../_tools/price_metrics.py`, and the high-yield spread by web search (FRED series BAMLH0A0HYM2).
- **Volatility**: VIX level by web search; VIXY through Twelve Data as a price proxy.
- **Dollar**: UUP through Twelve Data, DXY level by web search.
- **Policy expectations**: web search for CME FedWatch odds on the next meeting, and for what Fed officials said (impact high).

## Method

Market-implied odds and breakevens are prices, which is how they read best: what the market pays, not a forecast. The outlook itself is an inference from the data and those prices, marked as one, with the releases ahead that would confirm or change it.
