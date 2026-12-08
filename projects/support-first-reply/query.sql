SELECT t.ticket,MIN(m.t)-t.opened AS minutes_to_reply,
       CASE WHEN COUNT(m.t)=0 THEN 'waiting' ELSE 'answered' END AS status
FROM tickets t LEFT JOIN messages m ON m.ticket=t.ticket AND m.kind='agent_reply' AND m.t>=t.opened
GROUP BY t.ticket,t.opened ORDER BY t.ticket
