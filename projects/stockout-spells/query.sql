WITH zeroes AS (
    SELECT sku,day,day-ROW_NUMBER() OVER (PARTITION BY sku ORDER BY day) AS island FROM stocks WHERE units=0
)
SELECT sku,MIN(day) AS start_day,MAX(day) AS end_day,COUNT(*) AS days
FROM zeroes GROUP BY sku,island ORDER BY sku,start_day
