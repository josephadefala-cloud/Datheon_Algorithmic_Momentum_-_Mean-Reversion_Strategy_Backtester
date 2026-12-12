# Algorithmic Momentum & Mean-Reversion Strategy Backtester

A quantitative backtesting pipeline built for the **Datheon** internship program. It ingests historical equity data, generates lookahead-bias-free trading signals, and evaluates risk-adjusted performance with realistic transaction costs.

## Completed Tasks
- **Task 1 (`task1.py`) — Historical Market Tick Ingestion & Data Sanitation:** Downloads 10 years of daily data and 730 days (Yahoo Finance API limit) of hourly data for `AAPL`, `MSFT`, `NVDA`, and `SPY`, auto-adjusted for splits/dividends, removes duplicates/nulls, and computes simple and log returns.
- **Task 2 (`task2.py`) — Momentum & Bollinger Band Mean-Reversion Rules:** Implements a 20/50-day SMA Crossover (Momentum) and a 20-day Bollinger Band Mean-Reversion strategy with strict 1-day signal shifting to prevent lookahead bias.
- **Task 3 (`task3.py`) — Institutional Execution Simulator & Risk Analytics:** Simulates 5 bps slippage and 5 bps commission per trade, calculating Net Return, Sharpe Ratio, Max Drawdown, and Trade Count.

## Backtest Results (10-Year Daily, Net of Costs)
| Ticker | Strategy | Net Return | Sharpe Ratio | Max Drawdown | Trades |
| :--- | :--- | :---: | :---: | :---: | :---: |
| AAPL | Momentum | 258.4% | 0.67 | -29.8% | 57 |
| AAPL | Mean-Reversion | 18.2% | 0.09 | -40.1% | 71 |
| MSFT | Momentum | 155.3% | 0.49 | -44.1% | 50 |
| MSFT | Mean-Reversion | 186.5% | 0.68 | -21.6% | 79 |
| NVDA | Momentum | 1247.4% | 0.81 | -63.8% | 56 |
| NVDA | Mean-Reversion | 98.4% | 0.24 | -56.3% | 79 |
| SPY | Momentum | 105.0% | 0.64 | -29.6% | 42 |
| SPY | Mean-Reversion | 53.7% | 0.33 | -29.7% | 90 |

## How to Run
```bash
pip install -r requirements.txt
python task1.py
python task2.py
python task3.py