SELECT vendor, COUNT(*) AS delivered, SUM(actual<=promised) AS on_time,
       MAX(MAX(0,actual-promised)) AS worst_late_days
FROM deliveries GROUP BY vendor ORDER BY vendor
