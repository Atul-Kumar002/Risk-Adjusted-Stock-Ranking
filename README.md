📊 Risk-Adjusted Stock Ranking System

A Python-based financial analytics project that ranks stocks based on risk-adjusted performance, rather than raw returns.
The system evaluates how efficiently a stock generates returns relative to the risk taken, similar to how professional funds assess assets.

🚀 Project Motivation

Most beginner stock analyses focus only on:

Price increase

Total returns

This is misleading.

A stock that gives high returns with very high risk may be worse than a stock with moderate returns and low risk.

👉 This project answers:

Which stocks offer better returns per unit of risk?

Which stocks are stable performers?

Which stocks are high-risk traps?

🧠 What This Project Does

Fetches historical stock price data

Computes return and risk metrics

Normalizes metrics for fair comparison

Creates a risk-adjusted ranking score

Visualizes performance and risk patterns

🧮 Key Financial Metrics Used
Category	Metrics
Returns	Daily Returns, Cumulative Returns
Risk	Volatility, Maximum Drawdown
Ratios	Sharpe Ratio
Scoring	Composite Risk-Adjusted Score

Ranking Formula (conceptual):

Score = Sharpe Ratio − Volatility − |Max Drawdown|


All metrics are scaled before scoring to ensure fair comparison.

⚠️ Sortino Ratio was explored but excluded from final ranking due to insufficient downside-return consistency.

🏗️ Project Structure
Risk-Adjusted-Stock-Ranking/
│
├── analysis/          # Data fetching & metric calculations
├── data/              # Generated CSV datasets
├── risk/              # Risk metric computations
├── visuals/           # Visualization scripts
├── ml/                # Reserved for future ML extensions
├── assets/            # Images / plots (optional)
│
├── app.py             # Optional Streamlit dashboard
├── requirements.txt
└── README.md

📊 Visualizations Included

Risk-adjusted stock ranking bar chart

Sharpe ratio comparison

Maximum drawdown comparison

Correlation heatmap of returns

Cumulative returns over time

⚙️ Tech Stack

Python

Pandas, NumPy

yFinance

Matplotlib

Scikit-learn

Streamlit (optional dashboard)

▶️ How to Run the Project
1️⃣ Create Virtual Environment
python -m venv venv

2️⃣ Activate Environment (Windows)
venv\Scripts\Activate.ps1

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Run Analysis Pipeline
python analysis/fetch_data.py
python analysis/returns.py
python analysis/risk_metrics.py
python analysis/ranking.py

5️⃣ Run Visualizations
python visuals/ranking_plot.py

(Optional) Run Dashboard
streamlit run app.py

🧩 Future Enhancements

Stock clustering using unsupervised ML (K-Means)

Portfolio risk optimization

Interactive weight tuning for ranking score

Rolling-window risk analysis

Web-based dashboard deployment

The ml/ folder is intentionally included for future machine-learning extensions.

📌 Disclaimer

This project is for educational and analytical purposes only.
It does not constitute financial or investment advice.

👤 Author

Atul
Aspiring Data Analyst | Finance & Risk Analytics
