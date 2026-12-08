WITH ranked AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY endpoint ORDER BY ms) AS pos,
           COUNT(*) OVER (PARTITION BY endpoint) AS n FROM requests
)
SELECT endpoint, MAX(CASE WHEN pos=(n+1)/2 THEN ms END) AS p50,
       MAX(CASE WHEN pos=(95*n+99)/100 THEN ms END) AS p95
FROM ranked GROUP BY endpoint ORDER BY endpoint
