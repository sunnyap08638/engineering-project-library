WITH ranked AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY entity ORDER BY priority,t DESC,record) AS pos FROM records
)
SELECT entity,record,value FROM ranked WHERE pos=1 ORDER BY entity
