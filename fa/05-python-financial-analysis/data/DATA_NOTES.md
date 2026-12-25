# Data Notes

`sample_portfolio_prices.csv` contains 504 trading days (2 years ending October 16, 2026) of **illustrative synthetic daily prices** calibrated to realistic equity, bond, and gold return/volatility/correlation profiles so the notebook runs reproducibly offline.

To use live market prices instead, install `yfinance` and replace the CSV read with:

```python
import yfinance as yf
df = yf.download(['SPY', 'AGG', 'GLD'], start='2024-10-16', end='2026-10-16')['Close']
```
