WITH RECURSIVE upstream(root,node) AS (
    SELECT t.dataset,e.parent FROM targets t JOIN edges e ON e.child=t.dataset
    UNION SELECT u.root,e.parent FROM upstream u JOIN edges e ON e.child=u.node
)
SELECT root,node AS upstream FROM upstream WHERE root<>node ORDER BY root,node
