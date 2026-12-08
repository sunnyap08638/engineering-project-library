WITH durations AS (
    SELECT stage,LEAD(t) OVER (PARTITION BY work_order ORDER BY t)-t AS duration FROM moves
)
SELECT stage,COUNT(duration) AS observations,SUM(duration) AS total_time
FROM durations WHERE duration IS NOT NULL GROUP BY stage ORDER BY stage
