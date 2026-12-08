SELECT l.learner,c.course FROM learners l CROSS JOIN courses c
WHERE NOT EXISTS (SELECT 1 FROM passed p WHERE p.learner=l.learner AND p.course=c.course)
AND NOT EXISTS (
    SELECT 1 FROM requires r WHERE r.course=c.course AND NOT EXISTS (
        SELECT 1 FROM passed p WHERE p.learner=l.learner AND p.course=r.prereq
    )
) ORDER BY l.learner,c.course
