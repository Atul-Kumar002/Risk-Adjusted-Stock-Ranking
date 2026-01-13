import pandas as pd
import matplotlib.pyplot as plt

df=pd.read_csv("data/risk_metrics.csv", index_col=0)

plt.figure(figsize=(10,6))
plt.bar(
  df.index,
  df["Max Drawdown"]
)
plt.title("Maximum Drawdown Comparison")
plt.xlabel("Stock")
plt.ylabel("Max Drawdown")

plt.grid(axis="y")
plt.tight_layout()
plt.show()