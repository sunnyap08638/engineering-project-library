WITH progress AS (
    SELECT video,session,MAX(position) AS furthest FROM events GROUP BY video,session
)
SELECT video,COUNT(*) AS sessions,SUM(furthest*2>=duration) AS reached_half,
       SUM(furthest>=duration) AS completed FROM progress JOIN videos USING(video)
WHERE duration>0 GROUP BY video ORDER BY video
