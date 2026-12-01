# Design and operational considerations

Adapted from portfolio sections 1, 4 and 5. This documents the design and its limitations, not a claim that a production application has been implemented.

## Relationships and normalisation

Customers have many orders. Orders have many order items, and records can appear in many order items; OrderItems resolves the many-to-many relationship. Artists and genres each have many records. Each order has zero or one payment, enforced by the unique payment order ID.

The portfolio describes a 3NF design. In 1NF, each column contains an individual value and rows have keys, without repeating lists of products. For 2NF, non-key attributes depend on the whole key; the implemented primary keys are single columns. For 3NF, descriptive facts are held with their entity: artist name/country in Artists, customer details in Customers and genre name in Genres. These choices reduce duplication and update anomalies. A full formal normalisation proof would also consider all candidate keys and functional dependencies, not just the selected primary keys.

OrderItems.unit_price stores the price agreed at purchase, rather than deriving historic totals from the current Records.price. Payments.order_id permits at most one payment, not multiple instalments. The schema does not enforce at least one item per order.

## Business rules and tests

1. Stock cannot be updated to a negative number. `prevent_negative_stock` rejects that statement. It does not validate INSERTs or automatically reduce stock when an order is placed.
2. An ordered record cannot be deleted. `prevent_ordered_record_deletion` checks OrderItems before deletion. This trigger is documented in the portfolio but absent from the original supplied database. The updated database adds it without changing rows.

The verification script allows a stock update to 5, rejects an update to -5, and verifies that 5 remains. It inserts and deletes an unreferenced temporary record, then rejects deletion of ordered record 1. It repeats with foreign keys off and on so the deletion trigger is independently demonstrated. All mutations occur in memory and are rolled back.

`RAISE(ABORT)` reverses the failing statement, not every preceding successful statement in the transaction. Explicit ROLLBACK restores earlier changes too. These distinct behaviors are tested. Foreign-key enforcement must still be enabled for every application connection; this one trigger is not a replacement for all foreign keys.

## Concurrency and transactions

Two shoppers may attempt to buy the final copy. An application should treat stock validation, stock reduction and local order/payment-record changes as an atomic transaction, with rollback on failure. SQLite permits one writer at a time. `BEGIN IMMEDIATE` obtains a write reservation before reading stock, helping avoid a read-then-write race when used consistently. Applications must also handle lock contention, retries and insufficient-stock outcomes.

Illustrative sequence: begin immediate; check availability; update stock conditionally; verify the update affected a row; create the order and its items; record the appropriate local payment state; commit. The repository does not implement checkout. An external payment-provider operation cannot be rolled back by SQLite and needs its own failure/reconciliation handling.

## Performance and scalability

The portfolio proposes `idx_orders_customer_id` on Orders(customer_id). It is supplied separately in `sql/optional/customer_order_index.sql` and is not installed in either distributed database. Other candidates include OrderItems.record_id for record lookups and deletion checks. Assess representative queries with EXPLAIN QUERY PLAN and measured timings before adding indexes. Indexes consume storage and add work to inserts, updates and deletes; the tiny dataset does not establish a measurable performance benefit.

Pagination can limit returned results. A server database such as PostgreSQL may be appropriate when concurrent-write demand grows. This is a future consideration, not an implemented migration.

## Data limitations

Dates are ISO-style text; monetary NUMERIC values do not guarantee exact fixed-decimal arithmetic. Integer minor units are a possible future alternative. Status fields are unconstrained text, and password values are demonstration placeholders. The original schema is preserved rather than silently changing these coursework choices.
