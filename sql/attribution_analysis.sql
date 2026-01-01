SELECT
    campaign,
    COUNT(*) AS conversions
FROM ab_test_data
WHERE purchase = 1
GROUP BY campaign
ORDER BY conversions DESC;
