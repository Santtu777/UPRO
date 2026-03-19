# UPRO 200-SMA Strategy Backtest

Backtests a trading strategy that holds UPRO (3x leveraged S&P 500 ETF) only when the S&P 500 is above its 200-day simple moving average, and compares it against a buy-and-hold UPRO baseline.

## Strategy

- **Signal**: Hold UPRO when S&P 500 (`^GSPC`) is above its 200-day SMA; move to cash otherwise
- **Benchmark**: Buy & hold UPRO

## Backtest Results (2010–2025)

| Metric | Buy & Hold UPRO | 200-SMA Strategy |
|---|---|---|
| Total Return | 5617.86% | 1690.49% |
| Annual Return | 28.85% | 19.81% |
| Volatility | 51.54% | 33.48% |
| Sharpe Ratio | 0.56 | 0.59 |
| Max Drawdown | -76.82% | -50.02% |
| Time in Market | 100% | 78.9% |
| # Signals | — | 91 |

The strategy significantly reduces drawdown (-50% vs -77%) and volatility at the cost of lower total returns, with a marginally better Sharpe ratio.

## Metrics Reported

- Total return
- Annualized return
- Annualized volatility
- Sharpe ratio
- Maximum drawdown
- Number of buy/sell signals
- Time in market

## Setup

```bash
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

Outputs a performance summary to the console and displays a chart with S&P 500 SMA crossover signals and cumulative return comparison.
