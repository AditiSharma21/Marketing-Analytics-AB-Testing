-- ================================
-- Cohort Analysis: Monthly Cohorts
-- ================================

WITH user_first_activity AS (
    SELECT
        user_id,
        MIN(DATE_TRUNC('month', event_date)) AS cohort_month
    FROM campaign_events
    WHERE impression = 1
    GROUP BY user_id
),

user_activity AS (
    SELECT
        e.user_id,
        DATE_TRUNC('month', e.event_date) AS activity_month,
        u.cohort_month,
        EXTRACT(
            MONTH FROM AGE(
                DATE_TRUNC('month', e.event_date),
                u.cohort_month
            )
        ) AS cohort_index,
        MAX(e.purchase) AS purchased
    FROM campaign_events e
    JOIN user_first_activity u
        ON e.user_id = u.user_id
    GROUP BY
        e.user_id,
        activity_month,
        u.cohort_month
)

SELECT
    cohort_month,
    cohort_index,
    COUNT(DISTINCT user_id) AS active_users,
    SUM(purchased) AS purchasers
FROM user_activity
GROUP BY cohort_month, cohort_index
ORDER BY cohort_month, cohort_index;
