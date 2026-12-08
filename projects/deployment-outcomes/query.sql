SELECT service, COUNT(*) AS attempts,
       ROUND(100.0*SUM(outcome='failed')/COUNT(*),1) AS failure_pct,
       AVG(CASE WHEN outcome='ok' THEN minutes END) AS success_minutes
FROM deploys GROUP BY service ORDER BY service
