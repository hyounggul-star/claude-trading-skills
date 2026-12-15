---
name: thesis-review
description: A structured challenge to a view before it is acted on: a devil's advocate case against it, a pre-mortem, a check of how the view differs from consensus, and the risks that would break it. Use it when the user asks to stress-test a thesis, for the case against, or what would prove a view wrong.
metadata:
  group: Risk
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: the specialist devil's advocate replaced with a separate stage in Claude (see ../TOOLS.md). -->

A view is tested best by someone arguing the other side in earnest.

## Workflow in Claude

1. **Devil's advocate.** Take the discipline the thesis leans on most (fundamentals, valuation, price trend or macro) and build the strongest case against the thesis from that discipline, using the same evidence the thesis used plus whatever the record shows against it. Write it as its own section before weighing it, arguing to win rather than to be balanced. If the user wants a truly independent counter-case, run it as a subagent given only the thesis and the evidence. Rotate the discipline across reviews so it does not become a ritual.
2. **Pre-mortem.** Assume a year later the position has lost a third of its value. What most likely happened? The answers that come quickly are the risks the thesis leans away from.
3. **Variant perception.** What does the consensus believe: `get_analyst_data` ratings, price_target and eps_trend, and what the price implies (the implied growth from `../_tools/dcf.py`, or the multiple against peers). Where does the thesis differ? A thesis that agrees with consensus has no edge to defend; one that differs needs a reason the market has not priced.
4. **Thesis-breaking risks.** The few developments that would make the view wrong, how likely they look, and what would show them early (a data release, a margin print, a price level).

## Method

The review ends by weighing the counter-case honestly: a point conceded, a point answered, a point the evidence cannot settle. Each point rests on dated, cited evidence.
