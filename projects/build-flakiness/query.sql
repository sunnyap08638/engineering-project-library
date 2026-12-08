SELECT build,testcase,COUNT(*) AS attempts
FROM runs GROUP BY build,testcase
HAVING SUM(outcome='pass')>0 AND SUM(outcome='fail')>0
ORDER BY build,testcase
