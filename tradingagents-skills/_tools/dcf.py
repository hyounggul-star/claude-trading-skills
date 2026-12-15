#!/usr/bin/env python3
"""Discounted cash flow for the tradingagents-skills (Claude adaptation).

Replaces the TradingAgents app's dcf compute tool. Standard library only.

Inputs come from a JSON file (all money in the same unit, e.g. USD millions):
{
  "base_fcf": 100000,              # trailing free cash flow (or omit and give "fcf": [...])
  "fcf": [110000, 118000],         # optional explicit forecast flows, year by year
  "growth_stages": [[5, 0.10], [5, 0.06]],   # [years, growth] after explicit flows
  "terminal_growth": 0.025,
  "risk_free": 0.043, "beta": 1.1, "equity_risk_premium": 0.05,
  "pre_tax_cost_of_debt": 0.05, "tax_rate": 0.21,
  "market_cap": 3000000, "debt": 100000, "cash": 60000,
  "shares": 15000,                 # shares outstanding, same scale as per-share output
  "price": 200                     # optional: current price, for implied growth
}

Usage: python3 dcf.py inputs.json [--output out.json]
Prints WACC, enterprise and equity value, value per share, a sensitivity grid
(WACC +/-1pt by terminal growth +/-1pt) and, when price is given, the constant
first-stage growth the price implies.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def wacc(p):
    ce = p["risk_free"] + p["beta"] * p["equity_risk_premium"]
    cd = p["pre_tax_cost_of_debt"] * (1 - p["tax_rate"])
    e, d = p["market_cap"], p["debt"]
    return (e * ce + d * cd) / (e + d), ce, cd


def flows(p, first_growth=None):
    out = list(p.get("fcf") or [])
    last = out[-1] if out else p["base_fcf"]
    stages = [list(s) for s in p.get("growth_stages", [])]
    if first_growth is not None and stages:
        stages[0][1] = first_growth
    for years, g in stages:
        for _ in range(int(years)):
            last *= 1 + g
            out.append(last)
    return out


def value(p, r, tg, first_growth=None):
    if r <= tg:
        return None
    cf = flows(p, first_growth)
    pv = sum(c / (1 + r) ** (i + 1) for i, c in enumerate(cf))
    tv = cf[-1] * (1 + tg) / (r - tg)
    pv_tv = tv / (1 + r) ** len(cf)
    ev = pv + pv_tv
    eq = ev - p["debt"] + p["cash"]
    return {"enterprise_value": ev, "equity_value": eq, "per_share": eq / p["shares"],
            "pv_explicit": pv, "pv_terminal": pv_tv, "terminal_share_pct": pv_tv / ev * 100}


def implied_growth(p, r, tg, price):
    lo, hi = -0.5, 1.0
    f = lambda g: value(p, r, tg, g)["per_share"] - price  # noqa: E731
    if f(lo) > 0 or f(hi) < 0:
        return None
    for _ in range(100):
        mid = (lo + hi) / 2
        if f(mid) > 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("inputs")
    ap.add_argument("--output")
    a = ap.parse_args(argv)
    try:
        p = json.loads(Path(a.inputs).read_text(encoding="utf-8"))
        r, ce, cd = wacc(p)
        tg = p["terminal_growth"]
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    if "base_fcf" not in p and not p.get("fcf"):
        print("error: give base_fcf or fcf", file=sys.stderr)
        return 1
    base = value(p, r, tg)
    if base is None:
        print("error: WACC must exceed terminal growth", file=sys.stderr)
        return 1
    rnd = lambda x: None if x is None else round(x, 4)  # noqa: E731
    res = {
        "cost_of_equity": rnd(ce), "after_tax_cost_of_debt": rnd(cd), "wacc": rnd(r),
        "terminal_growth": tg, "forecast_years": len(flows(p)),
        **{k: rnd(v) for k, v in base.items()},
    }
    if p.get("price"):
        res["price"] = p["price"]
        res["upside_pct"] = rnd((base["per_share"] / p["price"] - 1) * 100)
        if p.get("growth_stages"):
            res["implied_first_stage_growth"] = rnd(implied_growth(p, r, tg, p["price"]))
    grid = {}
    for dr in (-0.01, -0.005, 0, 0.005, 0.01):
        row = {}
        for dg in (-0.01, -0.005, 0, 0.005, 0.01):
            v = value(p, r + dr, tg + dg)
            row[f"g={tg + dg:.3f}"] = rnd(v["per_share"]) if v else None
        grid[f"wacc={r + dr:.3f}"] = row
    res["sensitivity_per_share"] = grid
    text = json.dumps(res, indent=2)
    print(text)
    if a.output:
        Path(a.output).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
