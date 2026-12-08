WITH ledger AS (
    SELECT dept,cents AS budget,0 AS spent FROM budgets
    UNION ALL SELECT dept,0,cents FROM expenses
)
SELECT dept,SUM(budget) AS budget,SUM(spent) AS spent,SUM(spent-budget) AS variance
FROM ledger GROUP BY dept ORDER BY dept
