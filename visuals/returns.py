import pandas as pd
import matplotlib.pyplot as plt

cum = pd.read_csv("data/cumulative_returns.csv", index_col=0, parse_dates=True)

plt.figure(figsize=(12,6))
for col in cum.columns:
  plt.plot(cum.index, cum[col], label=col)

plt.legend()
plt.title("Cumulative Returns (2022-2025)")
plt.ylabel("Growth")
plt.xlabel("Date")
plt.grid()
plt.show()