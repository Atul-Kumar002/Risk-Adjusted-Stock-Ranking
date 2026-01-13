import pandas as pd
import numpy as np

Trading_Days = 252

def calculate_volatility(daily_returns):
  return daily_returns.std()*np.sqrt(Trading_Days)

def calcualte_max_drawdown(cumulative_returns):
  rolling_max=cumulative_returns.cummax()
  drawdown=(cumulative_returns/rolling_max)-1
  return drawdown.min()

def calcualte_sharpe_ratio(daily_returns, risk_free_rate=0):
  excess_returns=daily_returns-risk_free_rate/Trading_Days
  return (excess_returns.mean()/daily_returns.std())*np.sqrt(Trading_Days)

def calculate_sortino_ratio(daily_returns, risk_free_rate=0.0):
  downside_returns = daily_returns[daily_returns<0]
  downside_std=downside_returns.std()
  return(
    (daily_returns.mean()-risk_free_rate/Trading_Days)/downside_std
  )*np.sqrt(Trading_Days)

  return sortino.replace([np.inf, -np.inf], np.nan)

if __name__=="__main__":
  daily_returns = pd.read_csv("data/cumulative_returns.csv", index_col="Date", parse_dates=True)

  cumulative_returns = pd.read_csv("data/cumulative_returns.csv", index_col="Date", parse_dates=True)

  risk_metrics= pd.DataFrame({
    "Volatility":calculate_volatility(daily_returns),
    "Max Drawdown": calcualte_max_drawdown(cumulative_returns),
    "Sharpe Ratio": calcualte_sharpe_ratio(daily_returns),
    "Sortino Ratio": calculate_sortino_ratio(daily_returns)
  })

  risk_metrics.to_csv("data/risk_metrics.csv")
  print("Risk metrics calculated successfully")
  