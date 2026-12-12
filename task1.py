import os
import yfinance as yf
import numpy as np

# Tickers to backtest
TICKERS = ["AAPL", "MSFT", "NVDA", "SPY"]

# Create clean subfolders
os.makedirs("data/daily", exist_ok=True)
os.makedirs("data/hourly", exist_ok=True)

def fetch_and_clean(ticker, period, interval, save_path):
    # multi_level_index=False fixes the Pandas4Warning
    df = yf.download(
        ticker,
        period=period,
        interval=interval,
        auto_adjust=True,
        multi_level_index=False,
        progress=False
    )

    # Sanitize: drop missing rows and duplicate timestamps
    df = df.dropna()
    df = df[~df.index.duplicated(keep="first")]

    # Compute simple and log returns
    df["Simple_Return"] = df["Close"].pct_change()
    df["Log_Return"] = np.log(df["Close"] / df["Close"].shift(1))
    df = df.dropna()

    df.to_csv(save_path)
    print(f"Saved {len(df)} rows -> {save_path}")

for ticker in TICKERS:
    # 10 years of daily data
    fetch_and_clean(ticker, period="10y", interval="1d", save_path=f"data/daily/{ticker}_daily.csv")
    # Max available hourly data (Yahoo Finance limits 1h data to 730 days)
    fetch_and_clean(ticker, period="730d", interval="1h", save_path=f"data/hourly/{ticker}_hourly.csv")

print("\nTask 1 complete! All daily and hourly datasets are cleaned and saved.")