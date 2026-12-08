WITH RECURSIVE paths(origin,part) AS (
    SELECT assembly,component FROM components
    UNION SELECT p.origin,c.component FROM paths p JOIN components c ON c.assembly=p.part
)
SELECT 'cyclic assembly graph' FROM paths WHERE origin=part LIMIT 1
