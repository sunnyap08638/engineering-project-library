WITH weighted AS (
    SELECT u.*, p.cents, SUM(weight) OVER (PARTITION BY pool) AS total
    FROM usage u JOIN pools p USING (pool)
), shares AS (
    SELECT *, cents*weight/total AS base, cents*weight%total AS remainder FROM weighted WHERE total>0
), ranked AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY pool ORDER BY remainder DESC,team) AS pos,
           cents-SUM(base) OVER (PARTITION BY pool) AS missing FROM shares
)
SELECT pool,team,base+(pos<=missing) AS allocated FROM ranked ORDER BY pool,team
