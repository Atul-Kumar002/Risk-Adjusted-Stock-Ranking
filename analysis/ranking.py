import pandas as pd
from sklearn.preprocessing import MinMaxScaler

if __name__=="__main__":
  df=pd.read_csv("data/risk_metrics.csv", index_col=0)

  metrics = df[["Volatility", "Max Drawdown", "Sharpe Ratio"]]

  scaler = MinMaxScaler()

  scaled = pd.DataFrame(
    scaler.fit_transform(metrics), 
    columns=metrics.columns,
    index=metrics.index
  )

  scaled["Score"]=(
    scaled["Sharpe Ratio"]-0.5*scaled["Volatility"]-scaled["Max Drawdown"].abs()
  )

  ranked = scaled.sort_values("Score", ascending=False)
  ranked.to_csv("data/stock_ranking.csv")

  print("Stock ranking created successfully")
  print(ranked)