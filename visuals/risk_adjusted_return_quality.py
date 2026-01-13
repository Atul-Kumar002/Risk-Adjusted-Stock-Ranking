import pandas as pd
import matplotlib.pyplot as plt

df= pd.read_csv("data/risk_metrics.csv", index_col=0)
plt.figure(figsize=(10,5))
plt.scatter(
  df["Volatility"],
  df["Sharpe Ratio"],
  s=120,
  alpha=0.8
)

for stock in df.index:
  plt.annotate(
    stock,
    (df.loc[stock, "Volatility"], df.loc[stock, "Sharpe Ratio"]),
    xytext=(5,5),
    textcoords="offset points"
  )

plt.xlabel("Volatility (Risk)")
plt.ylabel("Sharpe Ratio (Risk-Adjusted Return)")
plt.title("Risk-Adjusted Return Quality")
plt.grid(True)
plt.tight_layout()
plt.show()