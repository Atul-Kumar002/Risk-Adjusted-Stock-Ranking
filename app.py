import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Page config
st.set_page_config(
    page_title="Risk-Adjusted Stock Ranking",
    layout="wide"
)

st.title("📊 Risk-Adjusted Stock Ranking Dashboard")
st.markdown(
    "This dashboard ranks stocks based on **risk-adjusted performance** using "
    "Sharpe Ratio, Volatility, and Maximum Drawdown."
)

# Load data
ranking = pd.read_csv("data/stock_ranking.csv", index_col=0)
risk = pd.read_csv("data/risk_metrics.csv", index_col=0)
cum_returns = pd.read_csv(
    "data/cumulative_returns.csv",
    index_col=0,
    parse_dates=True
)

# Section 1: Ranking Table
st.subheader("🏆 Risk-Adjusted Stock Ranking")
st.dataframe(ranking)

# Section 2: Ranking Bar Chart
st.subheader("📊 Ranking Score Comparison")

fig1, ax1 = plt.subplots(figsize=(8, 4))
ax1.bar(ranking.index, ranking["Score"])
ax1.set_ylabel("Score")
ax1.set_xlabel("Stock")
ax1.grid(axis="y")
st.pyplot(fig1)

# Section 3: Risk Metrics Table
st.subheader("⚖ Risk Metrics")
st.dataframe(risk)

# Section 4: Heatmap
st.subheader("🔥 Risk Metrics Heatmap")

heatmap_data = risk[["Volatility", "Sharpe Ratio", "Max Drawdown"]]

fig2, ax2 = plt.subplots(figsize=(6, 4))
sns.heatmap(
    heatmap_data,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    linewidths=0.5,
    ax=ax2
)
st.pyplot(fig2)

# Section 5: Cumulative Returns
st.subheader("📈 Cumulative Returns Over Time")
st.line_chart(cum_returns)

st.markdown("---")
st.markdown("Built with Python • Pandas • Scikit-Learn • Streamlit")
