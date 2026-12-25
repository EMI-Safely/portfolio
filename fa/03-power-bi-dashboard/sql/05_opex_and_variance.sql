-- FY2026 Operating Expenses: Actual vs Budget Variance
SELECT
    o.department,
    ROUND(SUM(o.actual_opex), 2) AS actual_opex,
    ROUND(SUM(o.budget_opex), 2) AS budget_opex,
    ROUND(SUM(o.actual_opex - o.budget_opex), 2) AS variance_usd,
    ROUND((SUM(o.actual_opex) - SUM(o.budget_opex)) * 100.0 / SUM(o.budget_opex), 2) AS variance_pct
FROM fact_opex o
JOIN dim_date d ON o.date_key = d.date_key
WHERE d.year = 2026
GROUP BY o.department
ORDER BY actual_opex DESC;
