SELECT LOWER(TRIM(phrase)) AS term,COUNT(*) AS failures,COUNT(DISTINCT session) AS sessions
FROM searches WHERE results=0 AND TRIM(phrase)<>''
GROUP BY LOWER(TRIM(phrase)) ORDER BY failures DESC,term
