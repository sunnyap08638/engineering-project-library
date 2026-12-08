SELECT c.conversion,(
    SELECT channel FROM touches t WHERE t.visitor=c.visitor AND t.t BETWEEN c.t-c.lookback AND c.t
    ORDER BY t.t DESC,t.id LIMIT 1
) AS channel FROM conversions c ORDER BY c.conversion
