WITH prior AS (
    SELECT *,LAG(used) OVER w AS old_used,LAG(day) OVER w AS old_day
    FROM snapshots WINDOW w AS (PARTITION BY volume ORDER BY day)
)
SELECT volume,day,used-old_used AS delta,ROUND(1.0*(used-old_used)/(day-old_day),2) AS per_day
FROM prior WHERE old_day IS NOT NULL ORDER BY volume,day
