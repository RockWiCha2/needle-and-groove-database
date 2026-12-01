-- Added portfolio examples; these were not stored in the original database.
-- 1. Catalogue with artist and genre.
SELECT r.title, a.artist_name, g.genre_name, r.price, r.stock_quantity
FROM Records r JOIN Artists a ON a.artist_id = r.artist_id
JOIN Genres g ON g.genre_id = r.genre_id ORDER BY r.title;

-- 2. Order totals use the price captured at purchase, not current catalogue prices.
SELECT o.order_id, o.order_status, ROUND(SUM(i.quantity * i.unit_price), 2) AS order_total
FROM Orders o JOIN OrderItems i ON i.order_id = o.order_id
GROUP BY o.order_id, o.order_status ORDER BY o.order_id;

-- 3. Orders without a payment record (order 5 in the supplied data).
SELECT o.order_id, o.order_status FROM Orders o
LEFT JOIN Payments p ON p.order_id = o.order_id
WHERE p.payment_id IS NULL ORDER BY o.order_id;

-- 4. Units ordered by artist (includes all order statuses).
SELECT a.artist_name, SUM(i.quantity) AS units_ordered
FROM OrderItems i JOIN Records r ON r.record_id = i.record_id
JOIN Artists a ON a.artist_id = r.artist_id
GROUP BY a.artist_id, a.artist_name ORDER BY units_ordered DESC, a.artist_name;

-- 5. Out-of-stock records.
SELECT record_id, title FROM Records WHERE stock_quantity = 0 ORDER BY record_id;
