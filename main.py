import yfinance as yf
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

tickers = ['^GSPC', 'UPRO']
data = yf.download(tickers, start='2010-01-01', end='2025-12-31')

close_prices = data['Close']
close_prices['200sma'] = close_prices['^GSPC'].rolling(window=200).mean()

df = close_prices.copy()

df['price_above_sma'] = df['^GSPC'] > df['200sma']
df['cross_above'] = (df['price_above_sma'] == True) & (df['price_above_sma'].shift(1) == False)
df['cross_below'] = (df['price_above_sma'] == False) & (df['price_above_sma'].shift(1) == True)

df['position'] = df['price_above_sma'].astype(int)
df['upro_returns'] = df['UPRO'].pct_change()
df['strategy_returns'] = df['upro_returns'] * df['position'].shift(1)

df['upro_cumulative'] = (1 + df['upro_returns']).cumprod()
df['strategy_cumulative'] = (1 + df['strategy_returns']).cumprod()

total_return_bh = (df['upro_cumulative'].iloc[-1] - 1) * 100
total_return_strategy = (df['strategy_cumulative'].iloc[-1] - 1) * 100

years = len(df) / 252
annual_return_bh = (df['upro_cumulative'].iloc[-1] ** (1/years) - 1) * 100
annual_return_strategy = (df['strategy_cumulative'].iloc[-1] ** (1/years) - 1) * 100

vol_bh = df['upro_returns'].std() * np.sqrt(252) * 100
vol_strategy = df['strategy_returns'].std() * np.sqrt(252) * 100

sharpe_bh = (annual_return_bh / vol_bh) if vol_bh > 0 else 0
sharpe_strategy = (annual_return_strategy / vol_strategy) if vol_strategy > 0 else 0

def max_drawdown(cumulative_returns):
    running_max = cumulative_returns.expanding().max()
    drawdown = (cumulative_returns - running_max) / running_max
    return drawdown.min() * 100

max_dd_bh = max_drawdown(df['upro_cumulative'])
max_dd_strategy = max_drawdown(df['strategy_cumulative'])

print("=" * 60)
print("BACKTEST RESULTS: UPRO with S&P 500 200-SMA Strategy")
print("=" * 60)
print(f"\nBuy & Hold UPRO:")
print(f"  Total Return: {total_return_bh:.2f}%")
print(f"  Annual Return: {annual_return_bh:.2f}%")
print(f"  Volatility: {vol_bh:.2f}%")
print(f"  Sharpe Ratio: {sharpe_bh:.2f}")
print(f"  Max Drawdown: {max_dd_bh:.2f}%")

print(f"\n200-SMA Strategy:")
print(f"  Total Return: {total_return_strategy:.2f}%")
print(f"  Annual Return: {annual_return_strategy:.2f}%")
print(f"  Volatility: {vol_strategy:.2f}%")
print(f"  Sharpe Ratio: {sharpe_strategy:.2f}")
print(f"  Max Drawdown: {max_dd_strategy:.2f}%")

num_trades = df['cross_above'].sum() + df['cross_below'].sum()
print(f"\nNumber of signals: {num_trades}")
print(f"Time in market: {df['position'].mean()*100:.1f}%")

print("\nCrossover Events:")
print(df[df['cross_above'] | df['cross_below']][['UPRO', '^GSPC', '200sma', 'cross_above', 'cross_below']].tail(10))

fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10))

ax1.plot(df.index, df['^GSPC'], label='S&P 500', linewidth=1)
ax1.plot(df.index, df['200sma'], label='200-day SMA', linewidth=2, alpha=0.7)
ax1.scatter(df[df['cross_above']].index, df[df['cross_above']]['^GSPC'], 
            color='green', marker='^', s=100, label='Buy Signal', zorder=5)
ax1.scatter(df[df['cross_below']].index, df[df['cross_below']]['^GSPC'], 
            color='red', marker='v', s=100, label='Sell Signal', zorder=5)
ax1.set_ylabel('Price')
ax1.set_title('S&P 500 with 200-day SMA Crossovers')
ax1.legend()
ax1.grid(True, alpha=0.3)

ax2.plot(df.index, df['upro_cumulative'], label='Buy & Hold UPRO', linewidth=2)
ax2.plot(df.index, df['strategy_cumulative'], label='200-SMA Strategy', linewidth=2)
ax2.set_ylabel('Cumulative Return')
ax2.set_xlabel('Date')
ax2.set_title('Strategy Performance Comparison')
ax2.legend()
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()