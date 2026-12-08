WITH weeks AS (SELECT DISTINCT account,week FROM activity),
islands AS (SELECT *,week-ROW_NUMBER() OVER (PARTITION BY account ORDER BY week) AS grp FROM weeks)
SELECT account,MIN(week) AS first_week,MAX(week) AS last_week,COUNT(*) AS weeks
FROM islands GROUP BY account,grp ORDER BY account,first_week
