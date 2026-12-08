SELECT a.incident AS first,b.incident AS second,MIN(a.stop,b.stop)-MAX(a.start,b.start) AS overlap
FROM incidents a JOIN incidents b ON a.service=b.service AND a.incident<b.incident
WHERE MIN(a.stop,b.stop)>MAX(a.start,b.start) ORDER BY first, second
