import pandas as pd

def calculate_returns(price_df):
    daily_returns = price_df.pct_change().dropna()
    cumulative_returns = (1 + daily_returns).cumprod()
    return daily_returns, cumulative_returns


if __name__ == "__main__":
    prices = pd.read_csv(
        "data/price_data.csv",
        index_col="Date",
        parse_dates=True
    )

    daily_returns, cumulative_returns = calculate_returns(prices)

    daily_returns.to_csv("data/daily_returns.csv")
    cumulative_returns.to_csv("data/cumulative_returns.csv")

    print("Returns calculated successfully")
