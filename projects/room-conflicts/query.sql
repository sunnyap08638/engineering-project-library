WITH boundaries AS (
    SELECT room,start AS t,attendees AS delta FROM bookings
    UNION ALL SELECT room,stop,-attendees FROM bookings
), events AS (
    SELECT room,t,SUM(delta) AS delta FROM boundaries GROUP BY room,t
), spans AS (
    SELECT room,t AS start,LEAD(t) OVER w AS stop,SUM(delta) OVER w AS occupancy
    FROM events WINDOW w AS (PARTITION BY room ORDER BY t)
)
SELECT room,start,stop,occupancy,occupancy-capacity AS excess
FROM spans JOIN rooms USING(room)
WHERE stop IS NOT NULL AND occupancy>capacity ORDER BY room,start
