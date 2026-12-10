SELECT u.unique_id, o.name
FROM Employees o
LEFT JOIN EmployeeUNI u ON u.id = o.id
