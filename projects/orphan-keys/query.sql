SELECT c.record,c.parent FROM children c
WHERE NOT EXISTS (SELECT 1 FROM parents p WHERE p.parent=c.parent)
ORDER BY c.record,c.parent
