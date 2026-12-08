WITH marked AS (
    SELECT *,LAG(value) OVER (PARTITION BY entity ORDER BY t) AS old FROM history
), changes AS (SELECT * FROM marked WHERE value IS NOT old)
SELECT entity,value,t AS valid_from,LEAD(t) OVER (PARTITION BY entity ORDER BY t) AS valid_until
FROM changes ORDER BY entity,t
