WITH latest AS (SELECT asset,MAX(hours) AS last_hours FROM service GROUP BY asset)
SELECT a.asset,a.hours-COALESCE(l.last_hours,0)-a.interval AS overdue_hours
FROM assets a LEFT JOIN latest l USING(asset)
WHERE a.hours-COALESCE(l.last_hours,0)>=a.interval ORDER BY overdue_hours DESC,a.asset
