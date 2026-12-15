---
name: technical-analysis
description: One instrument's trend, momentum, volatility and price levels from its technical indicators and price history, read as evidence about price behavior rather than as signals. Use it when the user asks about a chart, the trend, support and resistance, whether something looks overbought or oversold, or for indicators such as RSI, MACD or moving averages.
metadata:
  group: Markets
  source: TauricResearch/TradingAgents specs/skills (Apache-2.0), adapted for Claude
---

<!-- Modified from the TradingAgents original: tool names replaced with Claude tools (see ../TOOLS.md). -->

A technical analysis reads how an instrument's price has behaved: the trend and its strength, momentum, volatility and the levels where price has turned. It is good when indicators that measure different things are weighed together and each reading is explained by its definition, so the reader sees evidence about price behavior and can judge it.

## Data in Claude

1. Get a year of daily bars with Twelve Data `get_time_series` (interval 1day, outputsize 260) and save the JSON to a file.
2. Get the latest readings with `get_technical_indicator`: RSI (14), MACD (12/26/9), SMA 50 and SMA 200, BBANDS (20, 2), ATR (14), STOCH, ADX (14), and OBV where volume exists. Set outputsize to 60 or more when a reading's movement over time matters.
3. Run `python3 -I ../_tools/price_metrics.py <bars file>` for returns over windows, volatility, drawdown, the close against the 50- and 200-day averages, and the 52-week high and low.
4. Use Python on the saved bars for crossings and levels.

## Method

The indicators of the latest completed session give the quick picture of where things stand now. Anything over time comes from the indicator history and the bars: how RSI or ADX has moved over a window and in which direction, when the close crossed a moving average or the 50-day crossed the 200-day, when MACD crossed its signal or RSI went beyond 70 or 30, each with its date. The same bars show the highs and lows and the levels where price turned, with Python working out ranges and distances over slices of the closes exactly (the last 50 closes, say), and the metrics script gives the returns over windows, volatility and drawdown that put the indicators in scale.

Indicators are transformations of past prices, so they describe what has happened; agreement between trend, momentum and volume carries more weight than any one reading. The customary thresholds (Wilder's RSI 30 and 70) mean most beside the trend, since in a strong trend RSI can stay beyond them for weeks. A level is a price where trading turned before, best stated with the dates it held. A crossing is an event on a date, evidence about price behavior rather than a signal; on a year of bars the 200-day average has values for its last 50 or so sessions only, so crossings are dated within that span. What the price does next is an inference, marked as one.
