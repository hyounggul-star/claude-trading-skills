---
name: market-brief
description: What moved markets in the latest session and why: indices, sectors, the biggest movers, rates, commodities and crypto, with the news behind the moves. Use it when the user asks how the market did today, what moved, or for a daily brief.
metadata:
  group: Markets
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A market brief says what moved in the latest session and why. It is good when the largest moves lead and each one carries its reason, so the reader sees the session's story rather than a list of prices.

## Data in Claude

Gather the session in one round of parallel calls:
- Indices through their ETFs with `get_quote`: SPY (S&P 500), QQQ (Nasdaq-100), DIA (Dow), IWM (Russell 2000).
- The eleven sector ETFs with one `get_quote` call: XLK, XLF, XLV, XLE, XLI, XLY, XLP, XLU, XLB, XLRE, XLC.
- `get_market_movers` for stocks gainers, losers and most_active.
- Cross-asset with `get_quote`: TLT and IEF (rates), GLD and XAU/USD (gold), USO (oil), UUP (dollar), BTC/USD and ETH/USD (crypto), VIXY (volatility); the 10-year yield and VIX level by web search.
- `get_market_state` to know whether the session has closed.

For the two or three largest moves, `get_company_news` by symbol and a web search for the story that explains most give the reasons. Add market-wide news (Fed, data releases, geopolitics) by web search with today's date.

## Method

The session date belongs with the figures. During a session, the quote time and the move so far describe where things stand, since nothing has closed. A reason for a move comes from a news result; without one, the cause is unreported. One session is a snapshot: how a sector has done over weeks or months is a sector review's question (sector-review).
