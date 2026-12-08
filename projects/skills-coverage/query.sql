SELECT r.skill,r.minimum,COUNT(DISTINCT p.person) AS covered,
       MAX(0,r.minimum-COUNT(DISTINCT p.person)) AS gap
FROM requirements r LEFT JOIN roster p USING(skill) GROUP BY r.skill,r.minimum ORDER BY gap DESC,r.skill
