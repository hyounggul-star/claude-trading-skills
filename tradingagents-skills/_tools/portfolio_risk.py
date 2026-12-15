#!/usr/bin/env python3
"""Portfolio risk for the tradingagents-skills (Claude adaptation).

Replaces the TradingAgents app's portfolio_risk and optimize_portfolio tools.
Standard library only. Reads the same bar files as price_metrics.py.

Usage:
  python3 portfolio_risk.py bars.json [...] --weights QQQ=0.6,SGOV=0.4
      [--benchmark SPY] [--rf 4.3] [--optimize] [--output out.json]

Weights are by value and are normalized to sum to 1. The benchmark, if given,
is used for beta only and is not part of the portfolio unless weighted.
--optimize adds long-only minimum-variance, risk-parity and maximum-Sharpe
weights implied by the window, each measured on the same bars. These are what
the history implied, not recommendations: maximum Sharpe rests on mean returns,
which are noisy.
Figures assume constant weights rebalanced daily, on the dates all share.
"""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from price_metrics import TRADING_DAYS, beta_stats, load_file, max_drawdown, mean, pct_returns, stdev  # noqa: E402


def cov_matrix(R):
    n, T = len(R), len(R[0])
    m = [mean(r) for r in R]
    return [[sum((R[i][t] - m[i]) * (R[j][t] - m[j]) for t in range(T)) / (T - 1) for j in range(n)] for i in range(n)]


def port_var(w, C):
    return sum(w[i] * w[j] * C[i][j] for i in range(len(w)) for j in range(len(w)))


def project_simplex(v):
    u = sorted(v, reverse=True)
    css, rho = 0.0, 0
    for i, x in enumerate(u):
        css += x
        if x - (css - 1) / (i + 1) > 0:
            rho, theta = i, (css - 1) / (i + 1)
    return [max(0.0, x - theta) for x in v]


def min_variance(C, iters=5000):
    n = len(C)
    w = [1 / n] * n
    step = 1 / (2 * max(C[i][i] for i in range(n)) * n)
    for _ in range(iters):
        g = [2 * sum(C[i][j] * w[j] for j in range(n)) for i in range(n)]
        w = project_simplex([w[i] - step * g[i] for i in range(n)])
    return w


def risk_parity(C, iters=2000):
    n = len(C)
    w = [1 / math.sqrt(C[i][i]) for i in range(n)]
    for _ in range(iters):
        s = sum(w)
        w = [x / s for x in w]
        mrc = [sum(C[i][j] * w[j] for j in range(n)) for i in range(n)]
        pv = port_var(w, C)
        w = [w[i] * (pv / n / (w[i] * mrc[i])) ** 0.5 if w[i] * mrc[i] > 0 else w[i] for i in range(n)]
    s = sum(w)
    return [x / s for x in w]


def max_sharpe(C, mu, rf, iters=20000):
    n = len(C)
    w = [1 / n] * n
    ex = [m - rf for m in mu]
    step = 0.05
    best, best_w = -1e9, w
    for _ in range(iters):
        pv = port_var(w, C)
        sd = math.sqrt(pv)
        er = sum(w[i] * ex[i] for i in range(n))
        cw = [sum(C[i][j] * w[j] for j in range(n)) for i in range(n)]
        g = [ex[i] / sd - er * cw[i] / sd**3 for i in range(n)]
        w = project_simplex([w[i] + step * g[i] * sd for i in range(n)])
        s = sum(w[i] * ex[i] for i in range(n)) / math.sqrt(port_var(w, C))
        if s > best:
            best, best_w = s, w
    return best_w


def measure(w, syms, R, C, dates, rf_daily, bench=None):
    n, T = len(w), len(R[0])
    pr = [sum(w[i] * R[i][t] for i in range(n)) for t in range(T)]
    level = [1.0]
    for r in pr:
        level.append(level[-1] * (1 + r))
    pv = port_var(w, C)
    sd = math.sqrt(pv)
    mrc = [sum(C[i][j] * w[j] for j in range(n)) for i in range(n)]
    contrib = [w[i] * mrc[i] / pv for i in range(n)]
    srt = sorted(pr)
    k = max(1, int(T * 0.05))
    excess = [r - rf_daily for r in pr]
    ann = level[-1] ** (TRADING_DAYS / T) - 1
    dd = max_drawdown(dates, level)
    down = [min(0.0, x) for x in excess]
    dsd = math.sqrt(sum(x * x for x in down) / T)
    out = {
        "weights": {s: round(w[i], 4) for i, s in enumerate(syms)},
        "risk_contribution_pct": {s: round(contrib[i] * 100, 2) for i, s in enumerate(syms)},
        "effective_n_by_weight": round(1 / sum(x * x for x in w), 2),
        "effective_n_by_risk": round(1 / sum(c * c for c in contrib), 2),
        "annualized_return_pct": round(ann * 100, 2),
        "vol_annual_pct": round(sd * math.sqrt(TRADING_DAYS) * 100, 2),
        "var95_1d_pct": round(-srt[k - 1] * 100, 2),
        "es95_1d_pct": round(-mean(srt[:k]) * 100, 2),
        "sharpe": round(mean(excess) / stdev(excess) * math.sqrt(TRADING_DAYS), 2),
        "sortino": round(mean(excess) / dsd * math.sqrt(TRADING_DAYS), 2) if dsd else None,
        **dd,
    }
    out["calmar"] = round(ann / abs(dd["max_drawdown_pct"] / 100), 2) if dd["max_drawdown_pct"] else None
    if bench is not None:
        out.update(beta_stats(pr, bench))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--names")
    ap.add_argument("--weights", required=True)
    ap.add_argument("--benchmark")
    ap.add_argument("--rf", type=float, default=0.0)
    ap.add_argument("--optimize", action="store_true")
    ap.add_argument("--output")
    a = ap.parse_args(argv)
    names = a.names.split(",") if a.names else []
    series = {}
    try:
        for i, f in enumerate(a.files):
            series.update(load_file(Path(f), names[i] if i < len(names) else None))
        raw = dict(x.split("=") for x in a.weights.split(","))
        weights = {k.strip(): float(v) for k, v in raw.items()}
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1
    missing = [s for s in weights if s not in series]
    if missing:
        print(f"error: no bars for {missing}", file=sys.stderr)
        return 1
    syms = list(weights)
    used = syms + ([a.benchmark] if a.benchmark and a.benchmark not in syms else [])
    common = sorted(set.intersection(*(set(series[s]) for s in used)))
    if len(common) < 60:
        print(f"error: only {len(common)} shared dates; need at least 60", file=sys.stderr)
        return 1
    R = [pct_returns([series[s][d] for d in common]) for s in syms]
    bench = pct_returns([series[a.benchmark][d] for d in common]) if a.benchmark else None
    C = cov_matrix(R)
    rf_daily = (1 + a.rf / 100) ** (1 / TRADING_DAYS) - 1
    tot = sum(weights.values())
    w = [weights[s] / tot for s in syms]
    dates = common
    res = {
        "window": {"start": common[0], "end": common[-1], "sessions": len(common)},
        "rf_annual_pct": a.rf,
        "current": measure(w, syms, R, C, dates, rf_daily, bench),
        "correlation_matrix": {
            x: {y: round(C[i][j] / math.sqrt(C[i][i] * C[j][j]), 3) for j, y in enumerate(syms)} for i, x in enumerate(syms)
        },
    }
    if a.optimize:
        mu = [mean(r) for r in R]
        res["alternatives_note"] = "Weights the window implied, not recommendations."
        res["min_variance"] = measure(min_variance(C), syms, R, C, dates, rf_daily, bench)
        res["risk_parity"] = measure(risk_parity(C), syms, R, C, dates, rf_daily, bench)
        res["max_sharpe"] = measure(max_sharpe(C, mu, rf_daily), syms, R, C, dates, rf_daily, bench)
    text = json.dumps(res, indent=2)
    print(text)
    if a.output:
        Path(a.output).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
