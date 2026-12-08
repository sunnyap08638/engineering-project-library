WITH bins AS (SELECT queue,t,SUM(delta) AS change FROM events GROUP BY queue,t),
depths AS (SELECT queue,t,SUM(change) OVER (PARTITION BY queue ORDER BY t) AS depth FROM bins)
SELECT queue,t,depth,MAX(depth) OVER (PARTITION BY queue ORDER BY t) AS peak
FROM depths ORDER BY queue,t
