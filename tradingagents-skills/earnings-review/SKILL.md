---
name: earnings-review
description: What a company's latest filed quarter showed: results against the year before, margins and cash flow, and what management said drove them. Use it when the user asks how a company's latest quarter or results went.
metadata:
  group: Companies
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

An earnings review reads what a company's latest filed quarter showed and why. It is good when the numbers and their drivers come together: the change against the year before, and management's own account of what moved it.

## Data in Claude

- `get_regulatory_data` edgar_filings for the latest 10-Q or 10-K and its period and filing date.
- `get_financials` income_statement and cash_flow (quarterly; annual for a 10-K), with the year-earlier period: revenue, gross and operating margin, diluted EPS, operating cash flow, capital expenditure and free cash flow. Work out changes and margins in Python.
- Management's discussion: web fetch the filing on sec.gov and read Item 2 (10-Q) or Item 7 (10-K), Management's Discussion and Analysis, part by part, for what drove results, guidance and the risks management names. Cite it in its own words, briefly. If the filing will not open, use the company's earnings press release (`get_company_news` or web search).
- `get_earnings` for actual EPS against the estimate and the surprise; `get_analyst_data` for the current consensus; `get_company_news` and web search for how the results were received.
- For a Korean company, use DART `search_disclosures` for the quarterly or annual report and `get_full_financial_statements` for the figures.

## Method

Whether the quarter beat or missed comes from `get_earnings` or from a news result that states it, cited. How the disclosed risks and their wording changed is a filing review's subject (filing-review).
