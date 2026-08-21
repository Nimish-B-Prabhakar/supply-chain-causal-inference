import sys
import time
sys.path.insert(0, "../data")
from ticker_universe import TICKER_UNIVERSE, ALL_TICKERS, MARKET_INDEX, SECTOR_INDEX

import yfinance as yf

MIN_TRADING_DAYS = 500  # roughly 2 years -- comfortably covers a
                          # 200-day estimation window plus buffer

def check_ticker(ticker):
    try:
        data = yf.download(ticker, period="3y", progress=False, auto_adjust=True)
        if data.empty:
            return "EMPTY", 0
        n_days = len(data)
        if n_days < MIN_TRADING_DAYS:
            return "SHORT_HISTORY", n_days
        return "OK", n_days
    except Exception as e:
        return f"ERROR: {e}", 0
    
def main():
    results = {}
    all_symbols = ALL_TICKERS + [MARKET_INDEX, SECTOR_INDEX]

    print(f"Checking {len(all_symbols)} symbols...\n")

    for i, ticker in enumerate(all_symbols, 1):
        status, n_days = check_ticker(ticker)
        results[ticker] = (status, n_days)
        flag = "" if status == "OK" else "  <-- FLAG"
        print(f"[{i}/{len(all_symbols)}] {ticker:8s} {status:20s} {n_days} days{flag}")
        time.sleep(0.3)  # be polite to the API
    
    print("\n" + "=" * 50)
    problems = {t: r for t, r in results.items() if r[0] != "OK"}
    if not problems:
        print("All tickers OK. Universe is ready for Month 2.")
    else:
        print(f"{len(problems)} ticker(s) need attention:")
        for t, (status, n) in problems.items():
            # find which role bucket(s) this ticker is in
            roles = [k for k, v in TICKER_UNIVERSE.items() if t in v]
            print(f"  {t} ({', '.join(roles) if roles else 'index'}): {status}")        



if __name__ == "__main__":
    main()            