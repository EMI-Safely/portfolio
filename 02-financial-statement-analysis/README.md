# Financial Statement and Ratio Analysis

**Status:** Done  |  **Date:** November 2026  |  **Type:** personal project

## Summary

Ratio analysis of **PepsiCo, Inc. (PEP)** vs. **The Coca-Cola Company (KO)** across 2026 Q1–Q3 actuals (target quarter: **Q3 2026**, using Q1–Q2 for 3-quarter balance-sheet averaging) plus a small **Q4 2026E** ratio projection. Covers **21 exact ratios** spanning liquidity, activity/efficiency, leverage/solvency, profitability, and market metrics, with concise 1–2 sentence commentary on why one company leads on each metric.

## How I made this 
I built this project in November 2026 after learning financial ratios in my 3rd university semester and reinforcing the framework through Wall Street Prep, sourcing the raw numbers directly from SEC Form 10-Q filings. All formulas and comparisons are my own; AI was used only to help polish the short commentary lines on the third tab.

## Tools

Excel, Python (Matplotlib), HTML/PDF

## Key results

Coca-Cola leads on short-term liquidity (1.38x current ratio, 179.1-day defensive interval), balance-sheet conservatism (0.98x D/E vs. 1.92x), and margin quality (63.1% gross margin, 30.0% net margin, 15.0% ROA). PepsiCo turns inventory and total assets faster (7.16x and 0.91x), posts higher leverage-aided ROE (55.6%) and ROI (26.4%), covers interest more widely (17.60x TIE), and offers a stronger annualized dividend yield (4.22% vs. 2.21% at Nov 2, 2026 closes).

[images/preview.png]

## Files

- `model/` : ratio workbook (`pep_vs_ko_ratio_model.xlsx`) — live formulas across Executive Summary, Financial Inputs, and Ratio Comparison
- `docs/` : write-up report (`ratio_analysis_report.pdf`)
- `images/` : key charts (`preview.png`, `liquidity_and_leverage.png`, `profitability_and_market.png`)

## Assumptions and limitations

- Historical inputs are sourced from publicly filed SEC Form 10-Q / 8-K Ex. 99.1 releases for Q1–Q3 2026 and Nov 2, 2026 market closes (PEP $140.42, KO $95.83).
- Balance-sheet denominators for turnover and return ratios use 3-quarter averages (`AVERAGE(Q1, Q2, Q3)` for Q3'26A; `AVERAGE(Q2, Q3, Q4)` for Q4'26E).
- Quarterly flow figures (revenue, COGS, EBIT, net income) are annualized (`× 4`) for turnover and return ratios; seasonal swings can skew single-quarter annualized figures.
- Q4 2026E inputs are lightweight illustrative projections reflecting normal seasonal patterns (holiday lift for PEP snacks/beverages; seasonal step-down for KO concentrate) and are not equity research guidance.
- Acid-Test (Quick) Ratio uses the strict definition `(Cash + Short-Term Investments + Accounts Receivable) / Current Liabilities`, excluding other/prepaid current assets.

## What I learned

What the ratios say together, not one at a time: PEP and KO sell to overlapping consumers, yet their business models show up immediately in their ratios. KO's asset-light concentrate franchising produces lower asset turnover but more than double PEP's net margin, positive working capital, and lighter leverage—while PEP's direct snack-and-beverage manufacturing drives faster inventory and asset turnover, thinner margins, higher financial leverage, and a noticeably higher dividend yield. Comparing ROE alone would have misread PEP's risk profile without looking at Debt-to-Equity and Net Margin alongside it.