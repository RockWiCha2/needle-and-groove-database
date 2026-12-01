-- Optional proposal from portfolio section 5.2, not part of either baseline.
CREATE INDEX idx_orders_customer_id ON Orders(customer_id);
-- Compare plans before and after; measure representative workloads before adoption.
EXPLAIN QUERY PLAN SELECT * FROM Orders WHERE customer_id = 1;
