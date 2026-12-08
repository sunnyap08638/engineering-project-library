SELECT journal,SUM(debit) AS debits,SUM(credit) AS credits,SUM(debit-credit) AS difference
FROM postings GROUP BY journal HAVING SUM(debit)<>SUM(credit) ORDER BY journal
