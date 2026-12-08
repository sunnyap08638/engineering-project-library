WITH published AS (SELECT item,MIN(day) AS day FROM releases GROUP BY item)
SELECT p.item,r.day-p.planned AS delta_days,
       CASE WHEN r.day IS NULL THEN 'pending' WHEN r.day<p.planned THEN 'early'
            WHEN r.day=p.planned THEN 'on time' ELSE 'late' END AS status
FROM plans p LEFT JOIN published r USING(item) ORDER BY p.item
