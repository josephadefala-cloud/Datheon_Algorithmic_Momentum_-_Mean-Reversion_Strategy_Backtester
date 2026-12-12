import os
import pandas as pd
import numpy as np

TICKERS = ["AAPL", "MSFT", "NVDA", "SPY"]
SLIPPAGE = 0.0005     # 5 bps (0.05%) bid-ask spread slippage per trade
COMMISSION = 0.0005   # 5 bps (0.05%) trading commission per trade
TRADING_DAYS = 252

def calc_metrics(returns):
    cum_ret = (1 + returns).prod() - 1
    ann_ret = (1 + cum_ret) ** (TRADING_DAYS / len(returns)) - 1
    ann_vol = returns.std() * np.sqrt(TRADING_DAYS)
    sharpe = ann_ret / ann_vol if ann_vol != 0 else 0

    equity = (1 + returns).cumprod()
    peak = equity.cummax()
    max_dd = ((equity - peak) / peak).min()
    return cum_ret, sharpe, max_dd

results = []

print(f"{'Ticker':<6} | {'Strategy':<14} | {'Net Return':>10} | {'Sharpe':>6} | {'Max DD':>8} | {'Trades':>6}")
print("-" * 66)

for ticker in TICKERS:
    df = pd.read_csv(f"data/signals/{ticker}_signals.csv", index_col=0, parse_dates=True)

    for name, pos_col, ret_col in [
        ("Momentum", "Mom_Position", "Mom_Return"),
        ("Mean-Reversion", "MR_Position", "MR_Return"),
    ]:
        # Detect position changes (entries/exits) and apply slippage + commission
        trades = df[pos_col].diff().abs().fillna(0)
        tx_cost = trades * (SLIPPAGE + COMMISSION)
        net_ret = df[ret_col] - tx_cost

        cum_ret, sharpe, max_dd = calc_metrics(net_ret)
        num_trades = int(trades.sum())

        results.append({
            "Ticker": ticker,
            "Strategy": name,
            "Net_Return_%": round(cum_ret * 100, 2),
            "Sharpe_Ratio": round(sharpe, 2),
            "Max_Drawdown_%": round(max_dd * 100, 2),
            "Total_Trades": num_trades,
        })

        print(f"{ticker:<6} | {name:<14} | {cum_ret:>9.1%} | {sharpe:>6.2f} | {max_dd:>7.1%} | {num_trades:>6}")

pd.DataFrame(results).to_csv("data/backtest_summary.csv", index=False)
print("\nTask 3 complete! Summary saved to data/backtest_summary.csv")