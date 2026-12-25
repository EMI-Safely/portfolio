-- FY2026 Category and Top SKU Profitability
SELECT
    p.category,
    p.product_name,
    ROUND(SUM(s.revenue), 2) AS revenue,
    ROUND(SUM(s.revenue - s.cogs), 2) AS gross_profit,
    ROUND(SUM(s.revenue - s.cogs) * 100.0 / SUM(s.revenue), 2) AS gross_margin_pct,
    SUM(s.units) AS units_sold
FROM fact_sales s
JOIN dim_date d ON s.date_key = d.date_key
JOIN dim_product p ON s.product_id = p.product_id
WHERE d.year = 2026
GROUP BY p.category, p.product_name
ORDER BY revenue DESC;
