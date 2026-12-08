WITH paid AS (
    SELECT invoice, SUM(cents) AS cents FROM payments GROUP BY invoice
)
SELECT i.invoice, i.cents - COALESCE(p.cents, 0) AS balance
FROM invoices AS i LEFT JOIN paid AS p USING (invoice)
WHERE i.cents <> COALESCE(p.cents, 0)
ORDER BY i.invoice
