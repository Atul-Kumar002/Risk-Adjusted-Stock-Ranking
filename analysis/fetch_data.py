import yfinance as yf
import pandas as pd

def fetch_prices(tickers, start_date, end_date):
    data = yf.download(
        tickers,
        start=start_date,
        end=end_date,
        auto_adjust=False,
        progress=False,
        threads=False
    )

    adj_close = data["Adj Close"]
    adj_close.to_csv("data/price_data.csv", index=True, mode="w")
    return adj_close


if __name__ == "__main__":
    stocks = ["AAPL", "MSFT", "AMZN", "GOOGL", "META", "TSLA", "NVDA"]
    fetch_prices(stocks, "2022-01-01", "2025-01-01")
