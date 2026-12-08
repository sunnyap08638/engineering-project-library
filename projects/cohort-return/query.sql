SELECT m.month AS cohort, COUNT(*) AS signed_up,
       SUM(EXISTS(SELECT 1 FROM activity a WHERE a.member=m.member AND a.month=m.month+1)) AS retained
FROM members m GROUP BY m.month ORDER BY m.month
