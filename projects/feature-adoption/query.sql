WITH adoption AS (
    SELECT DISTINCT e.account,e.feature FROM events e JOIN features f USING(feature)
)
SELECT a.account,COUNT(d.feature) AS adopted,
       ROUND(100.0*COUNT(d.feature)/NULLIF((SELECT COUNT(DISTINCT feature) FROM features),0),1) AS coverage_pct
FROM accounts a LEFT JOIN adoption d USING(account) GROUP BY a.account ORDER BY a.account
