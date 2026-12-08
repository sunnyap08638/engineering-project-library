SELECT s.service,COUNT(DISTINCT o.owner) AS primaries
FROM services s LEFT JOIN owners o ON o.service=s.service AND o.role='primary'
WHERE s.active=1 GROUP BY s.service HAVING COUNT(DISTINCT o.owner)<>1 ORDER BY s.service
