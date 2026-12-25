-- Monthly Revenue Trend: FY2025 vs FY2026 with YoY Growth %
WITH m AS (
    SELECT
        d.month_num,
        d.month_name,
        ROUND(SUM(CASE WHEN d.year = 2025 THEN s.revenue ELSE 0 END), 2) AS rev_2025,
        ROUND(SUM(CASE WHEN d.year = 2026 THEN s.revenue ELSE 0 END), 2) AS rev_2026
    FROM fact_sales s
    JOIN dim_date d ON s.date_key = d.date_key
    GROUP BY d.month_num, d.month_name
)
SELECT
    month_num,
    month_name,
    rev_2025,
    rev_2026,
    ROUND((rev_2026 - rev_2025) * 100.0 / rev_2025, 2) AS yoy_growth_pct
FROM m
ORDER BY month_num;
