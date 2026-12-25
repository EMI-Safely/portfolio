-- Executive KPI Summary: FY2025 vs FY2026
WITH sales_yr AS (
    SELECT
        d.year,
        ROUND(SUM(s.revenue), 2) AS total_revenue,
        ROUND(SUM(s.cogs), 2) AS total_cogs,
        ROUND(SUM(s.revenue - s.cogs), 2) AS gross_profit,
        SUM(s.orders) AS total_orders,
        SUM(s.units) AS total_units
    FROM fact_sales s
    JOIN dim_date d ON s.date_key = d.date_key
    GROUP BY d.year
),
opex_yr AS (
    SELECT
        d.year,
        ROUND(SUM(o.actual_opex), 2) AS total_opex,
        ROUND(SUM(o.budget_opex), 2) AS total_budget_opex
    FROM fact_opex o
    JOIN dim_date d ON o.date_key = d.date_key
    GROUP BY d.year
)
SELECT
    s.year,
    s.total_revenue,
    s.gross_profit,
    ROUND(s.gross_profit * 100.0 / s.total_revenue, 2) AS gross_margin_pct,
    o.total_opex,
    ROUND(s.gross_profit - o.total_opex, 2) AS operating_profit_ebit,
    ROUND((s.gross_profit - o.total_opex) * 100.0 / s.total_revenue, 2) AS ebit_margin_pct,
    s.total_orders,
    ROUND(s.total_revenue / s.total_orders, 2) AS aov
FROM sales_yr s
JOIN opex_yr o ON s.year = o.year
ORDER BY s.year;
