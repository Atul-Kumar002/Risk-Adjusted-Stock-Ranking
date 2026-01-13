import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df=pd.read_csv("data/risk_metrics.csv")
heatmap_data=df[["Volatility", "Sharpe Ratio", "Max Drawdown"]]

plt.figure(figsize=(10,6))
sns.heatmap(
  heatmap_data,
  annot=True,
  fmt=".2f",
  cmap="coolwarm",
  linewidths=0.5
)
plt.title("Risk Metrics Heatmap")
plt.tight_layout()
plt.show()