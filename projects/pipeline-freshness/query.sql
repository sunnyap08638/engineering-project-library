WITH latest AS (SELECT dataset,MAX(t) AS t FROM runs WHERE outcome='ok' GROUP BY dataset)
SELECT d.dataset,d.as_of-l.t AS age,
       CASE WHEN l.t IS NULL THEN 'missing' WHEN d.as_of-l.t>d.max_age THEN 'stale' ELSE 'fresh' END AS status
FROM datasets d LEFT JOIN latest l USING(dataset) ORDER BY d.dataset
