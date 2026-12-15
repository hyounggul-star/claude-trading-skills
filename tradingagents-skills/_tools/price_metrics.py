#!/usr/bin/env python3
"""Price-history metrics for the tradingagents-skills (Claude adaptation).

Replaces the TradingAgents app's returns_risk / beta compute tools.
Standard library only.

Input: one or more JSON files saved from Twelve Data get_time_series
(daily bars). Accepted shapes:
  {"values": [{"datetime": "...", "close": "..."}, ...], "meta": {"symbol": "QQQ"}}
  {"QQQ": {"values": [...]}, "SPY": {"values": [...]}}   (multi-symbol call)
  [{"datetime": "...", "close": "..."}, ...]              (symbol from --names)
CSV files with header date/datetime,close are also accepted.

Usage:
  python3 price_metrics.py bars.json [more.json ...] [--benchmark SPY]
      [--rf 4.3] [--names QQQ,SPY] [--output out.json]

--rf is the annual risk-free rate in percent (e.g. a T-bill yield).
All figures describe the window of the bars given, on the dates the
instruments share. Output is JSON on stdout (and --output if given).
"""

from __future__ import annotations

import argparse
import csv
import json
import math
import sys
from pathlib import Path

TRADING_DAYS = 252
WINDOWS = {"1w": 5, "1m": 21, "3m": 63, "6m": 126, "1y": 252}


def _rows_to_series(rows):
    out = {}
    for r in rows:
        d = r.get("datetime") or r.get("date")
        c = r.get("close")
        if d is None or c in (None, ""):
            continue
        out[str(d)[:10]] = float(c)
    return dict(sorted(out.items()))


def load_file(path: Path, fallback_name: str | None):
    text = path.read_text(encoding="utf-8")
    if path.suffix.lower() == ".csv":
        rows = list(csv.DictReader(text.splitlines()))
        return {fallback_name or path.stem: _rows_to_series(rows)}
    data = json.loads(text)
    if isinstance(data, list):
        return {fallback_name or path.stem: _rows_to_series(data)}
    if "values" in data:
        name = (data.get("meta") or {}).get("symbol") or fallback_name or path.stem
        return {name: _rows_to_series(data["values"])}
    result = {}
    for key, val in data.items():
        if isinstance(val, dict) and "values" in val:
            result[key] = _rows_to_series(val["values"])
    if not result:
        raise ValueError(f"{path}: no 'values' found")
    return result


def pct_returns(closes):
    return [closes[i] / closes[i - 1] - 1 for i in range(1, len(closes))]


def mean(xs):
    return sum(xs) / len(xs) if xs else float("nan")


def stdev(xs):
    if len(xs) < 2:
        return float("nan")
    m = mean(xs)
    return math.sqrt(sum((x - m) ** 2 for x in xs) / (len(xs) - 1))


def max_drawdown(dates, closes):
    peak_i, best = 0, (0.0, 0, 0)
    for i, c in enumerate(closes):
        if c > closes[peak_i]:
            peak_i = i
        dd = c / closes[peak_i] - 1
        if dd < best[0]:
            best = (dd, peak_i, i)
    dd, p, t = best
    recovered = None
    if dd < 0:
        for j in range(t + 1, len(closes)):
            if closes[j] >= closes[p]:
                recovered = dates[j]
                break
    return {
        "max_drawdown_pct": round(dd * 100, 2),
        "peak_date": dates[p],
        "trough_date": dates[t],
        "recovered_date": recovered,
    }


def metrics_for(dates, closes, rf_daily):
    rets = pct_returns(closes)
    out = {"start": dates[0], "end": dates[-1], "sessions": len(closes), "last_close": closes[-1]}
    out["returns_pct"] = {
        k: round((closes[-1] / closes[-1 - n] - 1) * 100, 2) for k, n in WINDOWS.items() if len(closes) > n
    }
    vol = stdev(rets) * math.sqrt(TRADING_DAYS)
    out["vol_annual_pct"] = round(vol * 100, 2)
    if len(rets) >= 20:
        out["vol_last20_annual_pct"] = round(stdev(rets[-20:]) * math.sqrt(TRADING_DAYS) * 100, 2)
    out.update(max_drawdown(dates, closes))
    srt = sorted(rets)
    k = max(1, int(len(srt) * 0.05))
    out["var95_1d_pct"] = round(-srt[k - 1] * 100, 2)
    out["es95_1d_pct"] = round(-mean(srt[:k]) * 100, 2)
    excess = [r - rf_daily for r in rets]
    ann_ret = (closes[-1] / closes[0]) ** (TRADING_DAYS / max(1, len(rets))) - 1
    out["annualized_return_pct"] = round(ann_ret * 100, 2)
    sd = stdev(excess)
    out["sharpe"] = round(mean(excess) / sd * math.sqrt(TRADING_DAYS), 2) if sd > 0 else None
    downside = [min(0.0, x) for x in excess]
    dsd = math.sqrt(sum(x * x for x in downside) / len(downside)) if downside else 0
    out["sortino"] = round(mean(excess) / dsd * math.sqrt(TRADING_DAYS), 2) if dsd > 0 else None
    mdd = abs(out["max_drawdown_pct"]) / 100
    out["calmar"] = round(ann_ret / mdd, 2) if mdd > 0 else None
    for n in (50, 200):
        if len(closes) >= n:
            ma = mean(closes[-n:])
            out[f"ma{n}"] = round(ma, 4)
            out[f"vs_ma{n}_pct"] = round((closes[-1] / ma - 1) * 100, 2)
    window = closes[-TRADING_DAYS:]
    out["high_52w"], out["low_52w"] = max(window), min(window)
    return out, rets


def beta_stats(rets, bench):
    n = len(rets)
    mx, my = mean(bench), mean(rets)
    cov = sum((b - mx) * (r - my) for b, r in zip(bench, rets)) / (n - 1)
    var = stdev(bench) ** 2
    beta = cov / var
    alpha = my - beta * mx
    resid = [r - alpha - beta * b for r, b in zip(rets, bench)]
    se = math.sqrt(sum(e * e for e in resid) / (n - 2) / (var * (n - 1)))
    corr = cov / (stdev(bench) * stdev(rets))
    return {"beta": round(beta, 3), "beta_se": round(se, 3), "correlation": round(corr, 3)}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("files", nargs="+")
    p.add_argument("--names", help="comma-separated symbols for files without a symbol")
    p.add_argument("--benchmark", help="symbol to compute beta against, e.g. SPY")
    p.add_argument("--rf", type=float, default=0.0, help="annual risk-free rate in percent")
    p.add_argument("--output")
    a = p.parse_args(argv)

    names = a.names.split(",") if a.names else []
    series = {}
    try:
        for i, f in enumerate(a.files):
            series.update(load_file(Path(f), names[i] if i < len(names) else None))
    except (OSError, ValueError, KeyError) as e:
        print(f"error: {e}", file=sys.stderr)
        return 1

    common = sorted(set.intersection(*(set(s) for s in series.values())))
    if len(common) < 30:
        print(f"error: only {len(common)} shared dates; need at least 30", file=sys.stderr)
        return 1
    rf_daily = (1 + a.rf / 100) ** (1 / TRADING_DAYS) - 1
    result = {"common_window": {"start": common[0], "end": common[-1], "sessions": len(common)}, "rf_annual_pct": a.rf, "instruments": {}}
    all_rets = {}
    for sym, s in series.items():
        closes = [s[d] for d in common]
        m, rets = metrics_for(common, closes, rf_daily)
        result["instruments"][sym] = m
        all_rets[sym] = rets
    if a.benchmark:
        if a.benchmark not in all_rets:
            print(f"error: benchmark {a.benchmark} not among inputs", file=sys.stderr)
            return 1
        for sym, rets in all_rets.items():
            if sym != a.benchmark:
                result["instruments"][sym].update(beta_stats(rets, all_rets[a.benchmark]))
    syms = list(all_rets)
    if len(syms) > 1:
        result["correlation_matrix"] = {
            x: {y: (1.0 if x == y else beta_stats(all_rets[x], all_rets[y])["correlation"]) for y in syms} for x in syms
        }
    text = json.dumps(result, ensure_ascii=False, indent=2)
    print(text)
    if a.output:
        Path(a.output).write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
