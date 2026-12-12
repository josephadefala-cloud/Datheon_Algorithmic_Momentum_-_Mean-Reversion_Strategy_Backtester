import os
import pandas as pd
import numpy as np

TICKERS = ["AAPL", "MSFT", "NVDA", "SPY"]
os.makedirs("data/signals", exist_ok=True)

print(f"{'Ticker':<8} | {'Buy & Hold':>12} | {'Momentum':>12} | {'Mean-Reversion':>15}")
print("-" * 56)

for ticker in TICKERS:
    df = pd.read_csv(f"data/daily/{ticker}_daily.csv", index_col=0, parse_dates=True)

    # --- 1. Indicators ---
    df["SMA_20"] = df["Close"].rolling(window=20).mean()
    df["SMA_50"] = df["Close"].rolling(window=50).mean()
    df["STD_20"] = df["Close"].rolling(window=20).std()
    df["Upper_Band"] = df["SMA_20"] + (2 * df["STD_20"])
    df["Lower_Band"] = df["SMA_20"] - (2 * df["STD_20"])

    # --- 2. Momentum Rule (20/50 Moving Average Crossover) ---
    # 1 = Long when 20-day SMA > 50-day SMA, 0 = Cash
    df["Mom_Signal"] = np.where(df["SMA_20"] > df["SMA_50"], 1, 0)

    # --- 3. Bollinger Band Mean-Reversion Rule ---
    # Buy (1) when price dips below Lower Band; exit to Cash (0) when it reverts to SMA_20
    df["MR_Signal"] = np.nan
    df.loc[df["Close"] < df["Lower_Band"], "MR_Signal"] = 1
    df.loc[df["Close"] >= df["SMA_20"], "MR_Signal"] = 0
    df["MR_Signal"] = df["MR_Signal"].ffill().fillna(0)

    # --- 4. Strict Lookahead Bias Prevention ---
    # Shift signals by 1 day so today's signal executes on tomorrow's return
    df["Mom_Position"] = df["Mom_Signal"].shift(1).fillna(0)
    df["MR_Position"] = df["MR_Signal"].shift(1).fillna(0)

    # --- 5. Strategy Returns ---
    df["Mom_Return"] = df["Mom_Position"] * df["Simple_Return"]
    df["MR_Return"] = df["MR_Position"] * df["Simple_Return"]

    # Save signals & returns for Task 3
    df.to_csv(f"data/signals/{ticker}_signals.csv")

    # Print 10-year cumulative return comparison
    bh_ret = (1 + df["Simple_Return"]).prod() - 1
    mom_ret = (1 + df["Mom_Return"]).prod() - 1
    mr_ret = (1 + df["MR_Return"]).prod() - 1
    print(f"{ticker:<8} | {bh_ret:>11.1%} | {mom_ret:>11.1%} | {mr_ret:>14.1%}")

print("\nTask 2 complete! Signals saved to data/signals/")