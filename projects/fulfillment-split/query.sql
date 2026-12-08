SELECT l.line, l.ordered - COALESCE(SUM(s.shipped),0) AS remaining
FROM lines l LEFT JOIN shipments s USING (line)
GROUP BY l.line, l.ordered HAVING remaining>0 ORDER BY l.line
