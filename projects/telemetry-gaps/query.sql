WITH times AS (SELECT DISTINCT device,t FROM samples),
gaps AS (SELECT device,t,LAG(t) OVER (PARTITION BY device ORDER BY t) AS prev FROM times)
SELECT device,prev AS gap_start,t AS gap_end,t-prev AS seconds
FROM gaps JOIN devices USING(device) WHERE t-prev>cadence ORDER BY device,t
