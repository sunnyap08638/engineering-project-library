WITH RECURSIVE needed(part,units) AS (
    SELECT assembly,qty FROM orders
    UNION ALL SELECT c.component,n.units*c.qty FROM needed n JOIN components c ON c.assembly=n.part
)
SELECT part,SUM(units) AS units FROM needed n
WHERE NOT EXISTS (SELECT 1 FROM components c WHERE c.assembly=n.part)
GROUP BY part ORDER BY part
