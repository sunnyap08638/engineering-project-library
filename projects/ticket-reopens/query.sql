WITH changes AS (
    SELECT *,LAG(status) OVER (PARTITION BY ticket ORDER BY t) AS prev FROM updates
)
SELECT ticket,SUM(CASE WHEN prev='closed' AND status='open' THEN 1 ELSE 0 END) AS reopens
FROM changes GROUP BY ticket ORDER BY ticket
