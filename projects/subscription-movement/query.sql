WITH prior AS (
    SELECT *,LAG(cents,1,0) OVER (PARTITION BY account ORDER BY period) AS old FROM balances
)
SELECT account,period,cents-old AS change,
       CASE WHEN cents=0 THEN 'churn' WHEN old=0 THEN 'new' WHEN cents>old THEN 'expansion' ELSE 'contraction' END AS movement
FROM prior WHERE cents<>old ORDER BY account,period
