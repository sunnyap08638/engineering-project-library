WITH postings AS (
    SELECT origin AS site,sku,-units AS change FROM moves
    UNION ALL SELECT destination,sku,units FROM moves
)
SELECT site,sku,SUM(change) AS net FROM postings GROUP BY site,sku ORDER BY site,sku
