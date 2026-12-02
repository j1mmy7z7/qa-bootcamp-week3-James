--  no two customers share an email
SELECT c.email  , COUNT(*) FROM customers c 
WHERE c.email IS NOT NUll
GROUP BY c.email  HAVING COUNT (*) > 1;
