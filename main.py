import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create output folders
os.makedirs("outputs", exist_ok=True)
os.makedirs("images", exist_ok=True)

print("\n===== STOCK MARKET DATA ANALYZER =====\n")

# Fetch stock data
ticker = "AAPL"

df = yf.download(ticker, start="2023-01-01", end="2024-12-31")

print("\nSTOCK DATA:\n")
print(df.head())

# Save dataset
df.to_csv("outputs/stock_data.csv")

# Daily Returns
df['Daily Return'] = df['Close'].pct_change()

# Moving Averages
df['SMA20'] = df['Close'].rolling(window=20).mean()
df['SMA50'] = df['Close'].rolling(window=50).mean()

# Volatility
volatility = df['Daily Return'].std()

print("\nVolatility:", volatility)

# Highest & Lowest Prices
print("\nHighest Price:", df['High'].max())
print("Lowest Price:", df['Low'].min())

# Plot Style
sns.set_style("darkgrid")

# Closing Price Chart
plt.figure(figsize=(12,6))

plt.plot(df['Close'], label='Closing Price')

plt.title(f'{ticker} Closing Price')

plt.xlabel('Date')

plt.ylabel('Price')

plt.legend()

plt.tight_layout()

plt.savefig("images/closing_price_chart.png")

# Moving Average Chart
plt.figure(figsize=(12,6))

plt.plot(df['Close'], label='Close')

plt.plot(df['SMA20'], label='SMA20')

plt.plot(df['SMA50'], label='SMA50')

plt.title(f'{ticker} Moving Averages')

plt.xlabel('Date')

plt.ylabel('Price')

plt.legend()

plt.tight_layout()

plt.savefig("images/moving_average_chart.png")

# Daily Returns Distribution
plt.figure(figsize=(10,5))

sns.histplot(df['Daily Return'].dropna(), bins=50)

plt.title("Daily Return Distribution")

plt.tight_layout()

plt.savefig("images/daily_returns_chart.png")

# Report Generation
report = f"""
===== STOCK MARKET ANALYSIS REPORT =====

Ticker: {ticker}

Highest Price: {df['High'].max()}

Lowest Price: {df['Low'].min()}

Volatility: {volatility}

Average Closing Price: {df['Close'].mean()}
"""

with open("reports/final_report.txt", "w") as f:
    f.write(report)

print("\nAnalysis Report Generated!")

print("\nCharts Saved Successfully!")

print("\nPROJECT COMPLETED 🚀")