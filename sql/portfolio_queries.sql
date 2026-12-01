-- Queries transcribed from portfolio sections 3.1–3.4.

-- Customer purchase history
SELECT Customers.first_name || ' ' || Customers.last_name AS customer_name,
    COUNT(DISTINCT Orders.order_id) AS total_orders,
    ROUND(SUM(OrderItems.quantity * OrderItems.unit_price), 2) AS total_spent
FROM Customers
INNER JOIN Orders ON Customers.customer_id = Orders.customer_id
INNER JOIN OrderItems ON Orders.order_id = OrderItems.order_id
INNER JOIN Payments ON Orders.order_id = Payments.order_id
WHERE Payments.payment_status = 'Completed'
GROUP BY Customers.customer_id
ORDER BY total_spent DESC;

-- Customers without orders
SELECT Customers.customer_id, Customers.first_name, Customers.last_name, Customers.email
FROM Customers LEFT JOIN Orders ON Customers.customer_id = Orders.customer_id
WHERE Orders.order_id IS NULL;

-- Records above average price
SELECT Records.title, Artists.artist_name, Records.price
FROM Records INNER JOIN Artists ON Records.artist_id = Artists.artist_id
WHERE Records.price > (SELECT AVG(price) FROM Records)
ORDER BY Records.price DESC;

-- Best-selling records
SELECT Records.title, Artists.artist_name, SUM(OrderItems.quantity) AS copies_sold
FROM Records
INNER JOIN Artists ON Records.artist_id = Artists.artist_id
INNER JOIN OrderItems ON Records.record_id = OrderItems.record_id
INNER JOIN Orders ON OrderItems.order_id = Orders.order_id
INNER JOIN Payments ON Orders.order_id = Payments.order_id
WHERE Payments.payment_status = 'Completed'
GROUP BY Records.record_id, Records.title, Artists.artist_name
ORDER BY copies_sold DESC, Records.title ASC;
