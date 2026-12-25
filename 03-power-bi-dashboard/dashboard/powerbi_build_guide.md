# Power BI Data Model & Layout Guide

## 1. Star-Schema Relationships

Import the CSV files from `data/` and set these **one-to-many (`1:*`) single-direction** relationships in Model View:

- `dim_date[date_key]` → `fact_sales[date_key]` *(mark `dim_date` as Date Table)*
- `dim_date[date_key]` → `fact_opex[date_key]`
- `dim_region[region_id]` → `fact_sales[region_id]`
- `dim_region[region_id]` → `fact_opex[region_id]`
- `dim_channel[channel_id]` → `fact_sales[channel_id]`
- `dim_product[product_id]` → `fact_sales[product_id]`

> **Note:** Leave `dim_channel` and `dim_product` disconnected from `fact_opex` since operating expenses are tracked at the region + department level, not per SKU.

## 2. Dashboard Page Blueprint (16:9 Canvas)

- **Top Filter Bar:** Year slicer (`2025`, `2026`), Region slicer, Channel slicer.
- **Row 1 — 5 KPI Cards:**
  1. Total Revenue (`$5.48M`, `+11.6% YoY`)
  2. Gross Margin (`49.6%`)
  3. Operating Profit / EBIT (`$901.9K`, `+25.0% YoY`)
  4. EBIT Margin (`16.5%`)
  5. Average Order Value (`$264.87`)
- **Row 2 — Left (60%):** Clustered/Line chart — **Monthly Revenue: FY2025 vs. FY2026** (shows Q4 seasonal surge to `$579.8K` in Dec).
- **Row 2 — Right (40%):** Horizontal bar chart — **FY2026 Revenue by Region** (North America `$1.93M`, Europe `$1.52M`, Asia-Pacific `$1.23M`, Middle East `$0.80M`).
- **Row 3 — Left (35%):** Donut / bar chart — **Revenue & Gross Margin by Channel** (Online Store `$2.43M`, Retail `$1.85M`, B2B Wholesale `$1.20M`).
- **Row 3 — Middle (35%):** Bar chart — **Revenue by Category** (Cookware `$1.79M`, Storage `$1.61M`, Furniture `$1.23M`, Lighting `$0.86M`).
- **Row 3 — Right (30%):** Variance table — **FY2026 OpEx Actual vs. Budget** (Payroll `+$4.1K`, Marketing `+$3.3K`, Logistics `-$1.3K`, Admin & IT `-$2.0K`).

## 3. Recommended Color Palette

- Background: `#F8FAFC` (clean light canvas) or `#0F172A` (executive dark mode)
- Primary accent: `#1E3A8A` (deep navy)
- Secondary / PY comparison: `#94A3B8` (muted slate)
- Positive variance: `#059669` (emerald)
- Unfavorable variance: `#DC2626` (crimson)
