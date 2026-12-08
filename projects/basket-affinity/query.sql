WITH unique_items AS (SELECT DISTINCT basket, sku FROM items)
SELECT a.sku AS first, b.sku AS second, COUNT(*) AS baskets
FROM unique_items a JOIN unique_items b ON a.basket=b.basket AND a.sku<b.sku
GROUP BY a.sku,b.sku ORDER BY baskets DESC, first, second
