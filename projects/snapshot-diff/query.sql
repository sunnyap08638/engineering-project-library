WITH keys AS (SELECT key FROM prior UNION SELECT key FROM current)
SELECT k.key,p.value AS before,c.value AS after,
       CASE WHEN p.key IS NULL THEN 'insert' WHEN c.key IS NULL THEN 'delete' ELSE 'update' END AS action
FROM keys k LEFT JOIN prior p USING(key) LEFT JOIN current c USING(key)
WHERE p.value IS NOT c.value ORDER BY k.key
