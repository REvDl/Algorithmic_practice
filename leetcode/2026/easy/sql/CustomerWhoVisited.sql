SELECT 
    v.customer_id, 
    COUNT(IF(t.visit_id IS NULL, 1, NULL)) AS count_no_trans
FROM Visits v
LEFT JOIN Transactions t ON v.visit_id = t.visit_id
GROUP BY v.customer_id
HAVING count_no_trans > 0
