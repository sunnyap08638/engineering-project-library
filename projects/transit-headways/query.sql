WITH gaps AS (SELECT route,t,t-LAG(t) OVER (PARTITION BY route ORDER BY t) AS headway FROM departures)
SELECT route,t,headway,
       CASE WHEN 2*headway<target THEN 'bunched' WHEN 2*headway>3*target THEN 'gap' ELSE 'normal' END AS status
FROM gaps JOIN routes USING(route) WHERE headway IS NOT NULL ORDER BY route,t
