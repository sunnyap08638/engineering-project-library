WITH first_pass AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY station,unit ORDER BY attempt) AS pos FROM checks
)
SELECT station,COUNT(*) AS units,SUM(passed) AS passed,ROUND(100.0*AVG(passed),2) AS yield_pct
FROM first_pass WHERE pos=1 GROUP BY station ORDER BY station
