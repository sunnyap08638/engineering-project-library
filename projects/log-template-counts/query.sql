WITH counts AS (
    SELECT template,SUM(period='before') AS prior,SUM(period='after') AS recent
    FROM events WHERE period IN ('before','after') GROUP BY template
)
SELECT template,prior,recent,recent-prior AS increase FROM counts
WHERE recent>prior ORDER BY increase DESC,template
