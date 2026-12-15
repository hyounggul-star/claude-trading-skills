---
name: full-analysis
description: A full research analysis of one company: its business and results, valuation, how its stock has traded, the macro backdrop, the risks and the range of outcomes, weighed into a view. Use it when the user asks for an analysis of a company, or for a view, a rating or a recommendation on one.
metadata:
  group: Companies
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: specialist agents, memory and decision records replaced with a staged workflow in Claude (see ../TOOLS.md). -->

A full analysis looks at a company from several disciplines and weighs them into one view. A task list lets the user follow the work as it goes.

## Workflow in Claude

The original app hands each discipline to a separate specialist agent. In Claude, work through them as four stages, each kept to its own discipline and written up before the next starts, so one does not colour another. Use subagents only if the user asks for them.

1. **Equity research** — the business, results and valuation: company-snapshot, earnings-review, relative-valuation and, for a company with steady cash flow, dcf-valuation.
2. **Quant research** — how the stock has traded: technical-analysis, and `../_tools/price_metrics.py` against SPY and the sector ETF.
3. **Macro** — the backdrop that bears on this company: the relevant parts of macro-outlook and sector-review.
4. **Risk** — what could make a position lose, weighing the three write-ups above: risk-assessment, plus the risks they surfaced.

A discipline with nothing to read for the instrument (equity research for an index, say) is left out, with the reason. Earlier conversations or memory about the company are context, not evidence about today.

## The answer

Weigh the evidence into a view, as a research report would: the investment summary, the business and its results, valuation, the range of outcomes (scenario-analysis), the risks that would change the view, and the macro and market context, each resting on cited, dated evidence. When the evidence is mixed or the view is strong, test it with thesis-review before giving it. What was missing is part of the answer.

When the user asks for a rating, a common scale has five tiers: Buy (strong conviction to enter or add), Overweight (favorable, gradually increase exposure), Hold (maintain the position), Underweight (reduce, take partial profits), Sell (exit or avoid). A rating means something only with its horizon and the date and price it was given at, so state all three; the user can then check it later against how the price moved. Respect any constraints the user has set (for example, not proposing position weights), and note that this is analysis, not investment advice.
