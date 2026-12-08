WITH previous AS (SELECT *,LAG(reading) OVER (PARTITION BY meter ORDER BY t) AS old FROM readings)
SELECT meter,t,CASE WHEN reading<old THEN reading ELSE reading-old END AS observed_units,
       reading<old AS reset FROM previous WHERE old IS NOT NULL ORDER BY meter,t
