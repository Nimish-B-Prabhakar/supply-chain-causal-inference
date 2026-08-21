"""
Downloads price history for every ticker in the universe and saves it
as one combined long-format CSV: date, close, ticker columns, with
every ticker's rows stacked into a single table rather than separate
files per ticker.
"""

import sys
import pandas as pd
import yfinance as yf

sys.path.insert(0, "../data")
from ticker_universe import ALL_TICKERS, MARKET_INDEX, SECTOR_INDEX

START_DATE = "2023-01-01"


def fetch_one(ticker):
    df = yf.download(ticker, start=START_DATE, progress=False, auto_adjust=True)
    if df.empty:
        return None

    df = df[["Close"]].reset_index()
    df.columns = ["date", "close"]
    df["ticker"] = ticker
    return df


def main():
    all_symbols = ALL_TICKERS + [MARKET_INDEX, SECTOR_INDEX]
    frames = []

    for i, ticker in enumerate(all_symbols, 1):
        print(f"[{i}/{len(all_symbols)}] Fetching {ticker}...")
        df = fetch_one(ticker)
        if df is not None:
            frames.append(df)
        else:
            print(f"  -> no data for {ticker}, skipping")

    combined = pd.concat(frames, ignore_index=True)
    combined.to_csv("../data/raw/all_prices.csv", index=False)
    print(f"\nSaved {len(combined)} rows across {combined['ticker'].nunique()} tickers.")


if __name__ == "__main__":
    main()