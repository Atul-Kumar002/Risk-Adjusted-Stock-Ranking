import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("data/risk_metrics.csv", index_col=0)
df = df.sort_values("Sharpe Ratio", ascending=False)

plt.figure(figsize=(10,6))

plt.bar(
  df.index,
  df["Sharpe Ratio"]
)

plt.title("Sharpe Ratio Comparison (Risk-Adjsuted Returns)")
plt.xlabel("Stock")
plt.ylabel("Sharpe Ratio")
plt.grid(axis="y")
plt.tight_layout()
plt.show()