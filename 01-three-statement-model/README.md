# Three-Statement Financial Model — Northstar Outdoor Gear Inc.

**Status:** Done  |  **Date:** December 2026  |  **Type:** Personal

## Summary
I built this portfolio model to demonstrate how a company's operating decisions flow seamlessly across the Income Statement, Balance Sheet, and Cash Flow Statement over a multi-year forecast. The workbook is a fully linked, non-circular three-statement Excel model covering three historical years (**FY2023A–FY2025A**) and five projected years (**FY2026E–FY2030E**) for *Northstar Outdoor Gear Inc.*, a fictional outdoor apparel and equipment brand.

## How I made this
After following YouTube tutorials from Wall Street Prep and rareliquid, I rebuilt this model from memory using generated mock data to test my understanding of how the three statements link together.

## Tools
- Microsoft Excel / LibreOffice Calc (`openpyxl` automation & formula validation)
- Python (`matplotlib` for portfolio charts)
- Markdown (project documentation & assumptions log)

## Key results
- Revenue grows from **$80,000K** in FY2023A to **$146,071K** in FY2030E, while EBITDA margin expands from **14.5%** to **21.0%**.
- Free Cash Flow reaches **$18,973K** in FY2030E, pushing Ending Cash to **$56,930K** against **$5,500K** in remaining Long-Term Debt (net cash positive).
- Automated Balance Sheet Check row equals **$0.00** across all 8 periods (FY2023A–FY2030E).

![Revenue and EBITDA Trajectory](images/revenue_and_ebitda.png)

![Free Cash Flow, Cash and Debt Trajectory](images/cash_flow_and_leverage.png)

## Files
```text
three-statement-model/
├── README.md                              # Project overview, key results, and structure
├── docs/
│   └── assumptions.md                     # Operating, working capital, CapEx, and financing drivers
├── images/
│   ├── revenue_and_ebitda.png             # Historical & projected Revenue, EBITDA, and Margin
│   └── cash_flow_and_leverage.png         # Free Cash Flow, Ending Cash, and Debt trend
└── model/
    └── three_statement_model.xlsx         # Linked Executive Summary, Assumptions, 3-Statement Model & Schedules
```

## Assumptions and limitations
- *Northstar Outdoor Gear Inc.* is a fictional company created solely for mock portfolio demonstration; all historical and forecast figures are illustrative.
- Interest expense and interest income are calculated off beginning-of-period debt and cash balances to keep the model strictly non-circular.
- Bear, Base, and Bull reference drivers are documented in `Assumptions` for manual sensitivity testing rather than connected via a live macro/scenario toggle.
- Annual periodicity only; no quarterly seasonality, stock-based compensation, lease accounting (ASC 842), or tax loss carryforwards are modeled.

## What I learned
Structuring supporting schedules (Working Capital, PP&E, and Debt) separately from the core financial statements makes auditing cross-sheet links dramatically easier and eliminates circularity headaches. I also reinforced institutional color-coding standards (blue inputs, black formulas, green links) so anyone reviewing the workbook can trace drivers at a glance.
