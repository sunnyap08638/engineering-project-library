WITH unique_events AS (SELECT DISTINCT stream,seq FROM events),
previous AS (SELECT *,LAG(seq) OVER (PARTITION BY stream ORDER BY seq) AS prev FROM unique_events)
SELECT stream,prev+1 AS first_missing,seq-1 AS last_missing,seq-prev-1 AS count
FROM previous WHERE seq>prev+1 ORDER BY stream,seq
