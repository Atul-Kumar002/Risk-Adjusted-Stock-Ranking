import pandas as pd
import matplotlib.pyplot as plt

risk = pd.read_csv("data/risk_metrics.csv", index_col=0)

plt.figure(figsize=(10,5))
plt.bar(risk.index, risk["Volatility"])
plt.title("Stock Volatility Comparison")
plt.ylabel("Volatility")
plt.grid(axis="y")
plt.show()