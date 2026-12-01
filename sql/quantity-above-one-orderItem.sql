 
-- Every order item has a quantity of at least 1.

SELECT * FROM order_items oi  
WHERE oi.quantity < 1;
