# 1. Import libraries
# import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt

# 2. Download historical stock data
# Example: Apple Inc. (AAPL)
stock = 'AAPL'
# data = yf.download(stock, start='2022-01-01', end='2023-12-31')

# 3. Inspect the data
# print(data.head())
# print(data.info())

# 4. Plot closing price over time
plt.figure(figsize=(12,6))
# plt.plot(data['Close'], label='Closing Price')
plt.title(f'{stock} Closing Price Over Time')
plt.xlabel('Date')
plt.ylabel('Price ($)')
plt.legend()
plt.show()

# 5. Compute moving averages
# data['MA20'] = data['Close'].rolling(window=20).mean()  # 20-day MA
# data['MA50'] = data['Close'].rolling(window=50).mean()  # 50-day MA

# 6. Plot closing price with moving averages
plt.figure(figsize=(12,6))
# plt.plot(data['Close'], label='Closing Price')
# plt.plot(data['MA20'], label='20-Day MA', linestyle='--')
# plt.plot(data['MA50'], label='50-Day MA', linestyle='--')
plt.title(f'{stock} Closing Price with Moving Averages')
plt.xlabel('Date')
plt.ylabel('Price ($)')
plt.legend()
plt.show()

# 7. Optional: Basic Forecasting with last N days (simple example)
# last_20_days_avg = data['Close'][-20:].mean()
# print(f"Simple forecast (average of last 20 days): ${last_20_days_avg:.2f}")