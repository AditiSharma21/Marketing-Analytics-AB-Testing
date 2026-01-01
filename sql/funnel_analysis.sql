SELECT
    SUM(impression) AS impressions,
    SUM(click) AS clicks,
    SUM(purchase) AS purchases,
    ROUND(SUM(click)::numeric / SUM(impression) * 100, 2) AS ctr,
    ROUND(SUM(purchase)::numeric / SUM(click) * 100, 2) AS conversion_rate
FROM ab_test_data;
