WITH pairs AS (
    SELECT learner,MAX(CASE WHEN phase='pre' THEN score END) AS pre,
           MAX(CASE WHEN phase='post' THEN score END) AS post FROM scores GROUP BY learner
)
SELECT learner,pre,post,post-pre AS gain FROM pairs WHERE pre IS NOT NULL AND post IS NOT NULL ORDER BY learner
