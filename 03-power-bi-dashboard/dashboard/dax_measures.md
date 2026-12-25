# Power BI DAX Measures — Meridian Home Goods

Load all 6 CSV files from `data/` into Power BI Desktop, create a dedicated `_Measures` table, and paste these measures verbatim.

## Core Financial Measures

```dax
Total Revenue =
SUM ( fact_sales[revenue] )

Total COGS =
SUM ( fact_sales[cogs] )

Gross Profit =
[Total Revenue] - [Total COGS]

Gross Margin % =
DIVIDE ( [Gross Profit], [Total Revenue], 0 )

Total OpEx =
SUM ( fact_opex[actual_opex] )

Budget OpEx =
SUM ( fact_opex[budget_opex] )

OpEx Variance $ =
[Total OpEx] - [Budget OpEx]

OpEx Variance % =
DIVIDE ( [OpEx Variance $], [Budget OpEx], 0 )

Operating Profit (EBIT) =
[Gross Profit] - [Total OpEx]

EBIT Margin % =
DIVIDE ( [Operating Profit (EBIT)], [Total Revenue], 0 )
```

## Operational & YoY Measures

```dax
Total Orders =
SUM ( fact_sales[orders] )

Total Units =
SUM ( fact_sales[units] )

AOV =
DIVIDE ( [Total Revenue], [Total Orders], 0 )

Revenue PY =
CALCULATE ( [Total Revenue], SAMEPERIODLASTYEAR ( dim_date[date_key] ) )

Revenue YoY % =
DIVIDE ( [Total Revenue] - [Revenue PY], [Revenue PY], 0 )

EBIT PY =
CALCULATE ( [Operating Profit (EBIT)], SAMEPERIODLASTYEAR ( dim_date[date_key] ) )

EBIT YoY % =
DIVIDE ( [Operating Profit (EBIT)] - [EBIT PY], [EBIT PY], 0 )
```

## Verified FY2026 Check Values (Cross-Check vs. SQL)

| Measure | FY2025 | FY2026 | YoY Change |
| :--- | :---: | :---: | :---: |
| Total Revenue | $4,912,298 | $5,480,750 | +11.6% |
| Gross Profit | $2,436,608 | $2,719,504 | +11.6% |
| Gross Margin % | 49.6% | 49.6% | +2 bps |
| Total OpEx | $1,715,222 | $1,817,637 | +6.0% |
| Operating Profit (EBIT) | $721,386 | $901,867 | +25.0% |
| EBIT Margin % | 14.7% | 16.5% | +177 bps |
| Total Orders | 18,535 | 20,692 | +11.6% |
| AOV | $265.03 | $264.87 | -0.1% |
