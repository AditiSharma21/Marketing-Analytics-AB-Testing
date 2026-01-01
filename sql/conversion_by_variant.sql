SELECT
    variant,
    COUNT(*) AS users,
    SUM(purchase) AS conversions,
    ROUND(AVG(purchase) * 100, 2) AS conversion_rate
FROM ab_test_data
GROUP BY variant;
