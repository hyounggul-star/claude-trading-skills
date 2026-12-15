---
name: relative-valuation
description: How a company is valued against its peers on multiples (P/E, forward P/E, PEG, price to book, price to sales), and what its value would be at the peers' median. Use it when the user asks whether a company is cheap or expensive relative to others, or for comparable companies.
metadata:
  group: Valuation
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A relative valuation reads how a company is priced against comparable companies. It is good when the peers are chosen for a reason the reader can judge, the multiples fit the business, and the gaps are explained rather than only measured.

## Data in Claude

1. `get_company_info` profile gives the company's sector and industry; `get_statistics` its size and multiples.
2. Candidate peers: the top holdings of the sector ETF (`get_etf_data` composition) and companies of the same industry found by web search. Keep those of the same sub-industry and a comparable business, and name each with the reason.
3. `get_statistics` for every peer: trailing P/E, forward P/E, PEG, price to book, price to sales, EV to EBITDA where given. Compute the peers' median and range in Python, and the company's implied price at the median multiple (median multiple × the company's per-share earnings, book or sales).
4. `get_analyst_data` growth_estimates and `get_financials` for the peers' growth, which explains part of a gap.

## Method

Which multiples fit depends on the business: earnings multiples for profitable companies, sales for those without earnings, book for financials. Values implied at the peers' median assume the peers are fairly valued, so they say where the company sits within its group, not what the group is worth; a multiple that could not be computed (negative earnings, say) stays out rather than being estimated.
