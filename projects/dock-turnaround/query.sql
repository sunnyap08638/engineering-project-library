SELECT dock,COUNT(*) AS visits,ROUND(AVG(load_start-arrival),2) AS wait,
       ROUND(AVG(departure-load_start),2) AS loading,ROUND(AVG(departure-arrival),2) AS turnaround
FROM visits WHERE arrival<=load_start AND load_start<=departure
GROUP BY dock ORDER BY turnaround DESC,dock
