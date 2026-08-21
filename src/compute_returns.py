"""
Reads the raw price data and computes daily percentage returns for
every ticker, saving the result as a new file alongside the raw data.
"""

import pandas as pd


def main():
    df = pd.read_csv("../data/raw/all_prices.csv", parse_dates=["date"])
    df = df.sort_values(["ticker", "date"])

    df["return"] = df.groupby("ticker")["close"].pct_change()

    df.to_csv("../data/raw/all_returns.csv", index=False)
    print(f"Saved {len(df)} rows with returns computed for {df['ticker'].nunique()} tickers.")


if __name__ == "__main__":
    main()