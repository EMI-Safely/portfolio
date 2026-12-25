# Financial Data Analysis with Python

**Status:** Done  |  **Date:** October 2026  |  **Type:** personal project

## Summary

Processing financial data with NumPy and pandas, plotting with Matplotlib, and **10,000-path Monte Carlo simulation** (Geometric Brownian Motion) of a diversified **$100,000** three-asset portfolio (`60% US Equities / 25% US Bonds / 15% Gold`) over a 1-year (252-trading-day) horizon, plus assumption sensitivity analysis.

## Tools

Python, pandas, NumPy, Matplotlib, Jupyter

## how i did it

Having read the *Python for Finance* book, I learned how to build a Monte Carlo simulation and made this as a test for myself after watching a follow-along YouTube tutorial.

## Key results

Using 504 trading days of sample daily prices (empirical portfolio $\mu = 7.3%$, $\sigma = 10.4%$), the base-case 10,000-path simulation projects a median 1-year value of **$107,097** (5th–95th percentile range: **$90,065** to **$127,800**), **95% VaR** of **$9,935** (CVaR: **$13,835**), and a **25.2%** probability of ending below $100,000.

![preview](images/preview.png)

## Files

- `notebooks/` : `monte_carlo_simulation.ipynb` — full analysis notebook with pre-rendered outputs
- `data/` : `sample_portfolio_prices.csv` (504 trading days, offline-reproducible) + `DATA_NOTES.md` (how to swap in live `yfinance` data)
- `images/` : key charts (`preview.png`, `correlation_and_returns.png`, `sensitivity_analysis.png`)

## Run it

```bash
pip install -r requirements.txt
jupyter notebook
```

## Assumptions and limitations

- Sample prices in `data/sample_portfolio_prices.csv` are synthetic daily closes calibrated to realistic equity, bond, and gold risk/return profiles so the notebook runs completely offline without API keys.
- Geometric Brownian Motion assumes constant drift ($\mu$), constant volatility ($\sigma$), and normally distributed log returns—real markets exhibit fat tails, volatility clustering, and sudden drawdowns.
- No taxes, transaction fees, rebalancing drift, or dividend reinvestment adjustments are modeled.

## What I learned

How simulation results change with the assumptions: raising volatility by **+30%** widens downside risk substantially (95% VaR rises from **$9,935** to **$14,804**), while lowering drift by **-4%** sharply raises the probability of finishing negative (from **25.2%** to **38.8%**).
