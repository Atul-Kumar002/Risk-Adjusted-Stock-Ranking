import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/stock_ranking.csv", index_col=0)

plt.figure(figsize=(10,6))
plt.bar(df.index, df["Score"])
plt.title("Risk Adjusted Stock Ranking")
plt.ylabel("Score")
plt.xlabel("Stock")
plt.grid(axis="y")
plt.tight_layout()
plt.show()