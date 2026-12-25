# Management Dashboard in Power BI

**Status:** Done  |  **Date:** September 2026  |  **Type:** personal project

## Summary

Interactive KPI dashboard on operational and financial data for **Meridian Home Goods** (fictional omnichannel retailer, FY2025–FY2026, updated **mid-September 2026**), with exploratory analysis in SQL and a Power BI star-schema model.

## Tools

Power BI, SQL (SQLite), DAX

## Key results

FY2026 revenue (with mid-September update and Q4 target run-rate) reached **$5.48M** (**+11.6% YoY**) while holding gross margin steady at **49.6%**. Disciplined operating expense growth (+6.0% YoY, within ±0.8% of budget across every department) expanded EBIT margin by **+177 bps** to **16.5%** (**$901.9K**, +25.0% YoY).

![preview](images/preview.png)

## Files

- `dashboard/` : exported dashboard PDF (`meridian_dashboard_report.pdf`), DAX measures (`dax_measures.md`), and Power BI build guide (`powerbi_build_guide.md`) *(add `.pbix` locally from Power BI Desktop)*
- `sql/` : 5 exploratory SQL queries verified against the SQLite database
- `data/` : fictional star-schema CSV dataset (`dim_date`, `dim_region`, `dim_channel`, `dim_product`, `fact_sales`, `fact_opex`) + `meridian_home_goods.db`
- `images/` : dashboard screenshots (`preview.png`, `data_model.png`)

## Assumptions and limitations

- All data is fictional (`Meridian Home Goods`, 3,456 sales rows and 384 OpEx rows across 24 months, 4 regions, 3 channels, and 12 SKUs).
- Dashboard snapshot reflects **mid-September 2026** (`Oct–Dec` shown as projected target run-rate in the dashboard view).
- Operating expenses are modeled at the region and department level rather than allocated down to individual SKUs or channels.
- Because `.pbix` is a proprietary Microsoft Windows binary format, the native `.pbix` is excluded from this package; exact DAX formulas and relationship rules are provided in `dashboard/`.

## What I learned

Designing a dashboard around the questions a manager asks: top-line growth only tells half the story. Pairing revenue trends with channel gross margins (44.0% wholesale vs. 51.8% retail) and department OpEx vs. budget variance quickly shows *where* profit actually expanded and which lever to pull next.
