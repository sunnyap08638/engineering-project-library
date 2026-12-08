SELECT o.line, (
    SELECT p.cents FROM prices p WHERE p.sku=o.sku AND p.day<=o.day
    ORDER BY p.day DESC LIMIT 1
) AS price_cents
FROM orders o ORDER BY o.line
