WITH views AS (
    SELECT session, MIN(t) AS viewed FROM events WHERE stage='view' GROUP BY session
), carts AS (
    SELECT v.session, MIN(e.t) AS cart FROM views v
    LEFT JOIN events e ON e.session=v.session AND e.stage='cart' AND e.t>v.viewed
    GROUP BY v.session
)
SELECT COUNT(*) AS viewed, COUNT(cart) AS carted,
       SUM(EXISTS(SELECT 1 FROM events e WHERE e.session=c.session AND e.stage='pay' AND e.t>c.cart)) AS paid
FROM carts c HAVING COUNT(*)>0
