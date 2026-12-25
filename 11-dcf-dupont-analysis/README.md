# DCF and DuPont Analysis of Microsoft Corp. (MSFT)

**Status:** Done  |  **Date:** December 2026  |  **Type:** personal project

## Summary

Valuation of **Microsoft Corporation (MSFT)** with a 5-year unlevered DCF (sensitivity table on WACC and terminal growth) and a 3-factor **DuPont breakdown of ROE** using audited **FY2024–FY2026 Form 10-K** financials (anchored to the Dec 24, 2026 close of **$466.63**).

## Tools

Excel

## Key results

At a **9.0% WACC** and **3.5% terminal growth**, the live-formula DCF values MSFT at **$369.55/share** (**-20.8%** vs. the **$466.63** market close), driven by strong cloud margins moderating alongside AI datacenter CapEx normalizing from 34.9% toward 18% of revenue. In the **DuPont breakdown**, FY2026 ROE climbed to **30.2%** (up from 29.6% in FY2025) as net profit margin expansion (**40.3%**) more than offset lower asset turnover (**0.44x**) and lower leverage (**1.71x**).

![preview](images/preview.png)

## Files

- `model/` : live-formula DCF and DuPont Excel workbook (`MSFT_DCF_DuPont_2026.xlsx`)
- `docs/` : one-page equity valuation write-up (`MSFT_DCF_DuPont_OnePager.pdf`)
- `images/` : sensitivity table heatmap and DuPont breakdown chart (`preview.png`)

## Assumptions and limitations

- Uses **FY2024–FY2026 Form 10-K** figures (fiscal year ended June 30) and Dec 24, 2026 market price (**$466.63**, 7,430M diluted shares, 5Y beta 1.06).
- Off-balance-sheet uncommenced data center lease commitments (~$329B+ disclosed in FY2026) are excluded from headline ST+LT debt ($40.3B); lease-adjusted debt reduces net cash.
- Terminal value accounts for the majority of implied EV, making per-share value highly sensitive to WACC and terminal growth assumptions.
- Ending balances are used in the 3-factor DuPont decomposition for clean reconciliation to reported equity; educational portfolio model only (not investment advice).

## What I learned

How capital intensity shifts both valuation and ROE simultaneously: Microsoft's AI build-out cut FY2026 free cash flow despite record net income, proving why separating accounting margins (DuPont) from cash reinvestment (DCF CapEx) is essential when valuing mega-cap tech.
