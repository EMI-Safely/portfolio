-- FY2026 Revenue, Gross Margin, and Share by Region and Channel
WITH reg_tot AS (
    SELECT
        r.region_name,
        c.channel_name,
        ROUND(SUM(s.revenue), 2) AS revenue,
        ROUND(SUM(s.revenue - s.cogs), 2) AS gross_profit,
        SUM(s.units) AS units
    FROM fact_sales s
    JOIN dim_date d ON s.date_key = d.date_key
    JOIN dim_region r ON s.region_id = r.region_id
    JOIN dim_channel c ON s.channel_id = c.channel_id
    WHERE d.year = 2026
    GROUP BY r.region_name, c.channel_name
)
SELECT
    region_name,
    channel_name,
    revenue,
    ROUND(gross_profit * 100.0 / revenue, 2) AS gross_margin_pct,
    units,
    ROUND(revenue * 100.0 / (SELECT SUM(revenue) FROM reg_tot), 2) AS pct_of_total
FROM reg_tot
ORDER BY revenue DESC;
