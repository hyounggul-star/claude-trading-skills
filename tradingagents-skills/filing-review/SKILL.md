---
name: filing-review
description: What a company's latest 10-K or 10-Q says in its risk factors and management discussion, and what changed from the filing a year before. Use it when the user asks about a company's risks as it discloses them, what its filing says, or what changed in it.
metadata:
  group: Companies
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A filing review reads what a company discloses and what changed. It is good when each point rests on the text, quoted or closely paraphrased and cited, so the reader can find it in the filing.

## Data in Claude

1. `get_regulatory_data` edgar_filings lists the company's 10-Ks and 10-Qs with their links. Take the latest one the question needs and the same form a year earlier.
2. Web fetch each filing from sec.gov and read the sections part by part: Item 1A Risk Factors, and Management's Discussion and Analysis (Item 7 in a 10-K, Item 2 in a 10-Q). A long filing comes back in parts; keep reading until the section ends.
3. Save the text of each section to a file and compare them in Python (for example difflib on the risk-factor headings) to find risks added, removed or reworded.
4. For a Korean company, use DART `search_disclosures` for the business report (사업보고서) or quarterly report and read its risk and MD&A sections (사업의 내용, 이사의 경영진단 및 분석의견).

## Method

Look for risks added, removed or reworded with new weight, and changes in what management says drives results, guidance and liquidity. Each point carries the form, accession number, period and filing date of its filing. A filing supports what it says, so the review names the sections and parts it read; a part left unread is a gap in the comparison, not evidence that nothing changed there.
