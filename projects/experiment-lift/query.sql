WITH rates AS (
    SELECT arm,COUNT(*) AS n,100.0*AVG(converted) AS pct FROM participants GROUP BY arm
)
SELECT r.arm,r.n,ROUND(r.pct,2) AS pct,ROUND(r.pct-c.pct,2) AS delta_points
FROM rates r LEFT JOIN rates c ON c.arm='control' ORDER BY r.arm
