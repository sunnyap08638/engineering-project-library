WITH waiting AS (
    SELECT *,ROW_NUMBER() OVER (PARTITION BY title ORDER BY t,hold) AS position FROM holds
)
SELECT title,hold,position,position<=available AS ready
FROM waiting JOIN titles USING(title) ORDER BY title,position
