# Needle & Groove — SQLite Database

A relational database coursework project modelling an online record shop: customers, a music catalogue, orders, order lines and payments. This repository packages the supplied SQLite database and entity relationship diagram with reproducible SQL exports and read-only query examples.

## Academic integrity and use

This is assessed coursework associated with Cardiff University. Keep the repository **private** until you have confirmed your module's rules and obtained any required permission to publish. Public solutions may affect future assessments. This package does not establish permission to share the coursework, and no repository has been published as part of its preparation.

The original database and diagram are preserved. Export scripts, verification tooling, documentation and example queries were added during repository preparation with AI assistance; they should not be represented as part of the original assessed submission. No reuse licence is granted by this package.

## Portfolio version

For the version covering the portfolio, open **`database/NeedleAndGroove-portfolio.db`**. It contains both business-rule triggers. `database/NeedleAndGroove.db` is the unchanged original, with one trigger. Both contain the same 7 tables and 44 rows.

The updated version adds the deletion trigger described in the report but missing from the supplied database. See [coverage and provenance](docs/portfolio-coverage.md), [design and operations](docs/design-and-operations.md), and [portfolio query results](docs/query-results.md).

```sh
python3 scripts/build_portfolio.py
python3 scripts/verify_portfolio.py
sqlite3 -readonly database/NeedleAndGroove-portfolio.db < sql/portfolio_queries.sql
```

The first command rebuilds the original, applies the update and verifies `build/NeedleAndGroove-portfolio.db`. It refuses to overwrite an existing output; supply a new path as its argument to repeat. The second checks the distributed portfolio database using a disposable in-memory copy.

The optional index in `sql/optional/customer_order_index.sql` is not installed by these commands. Apply it only to an experimental copy. The original rebuild instructions below reproduce the original one-trigger database.

## Contents

```text
database/NeedleAndGroove.db   Original SQLite database
docs/erd.svg                Original ERD (filename shortened)
docs/verification.md        Inspection and reconstruction results
sql/01_schema.sql           Original table definitions
sql/02_data.sql             All original rows
sql/03_views.sql            Documents absence of views
sql/04_indexes.sql          Documents automatic indexes
sql/05_triggers.sql         Original stock-control trigger
sql/rebuild.sql             SQLite command-line rebuild entry point
sql/example_queries.sql     Added read-only query examples
scripts/rebuild.py          Rebuild and verification with Python 3
checksums.sha256            SHA-256 checksums of the original assets
```

## Quick start

Open `database/NeedleAndGroove.db` with a SQLite-compatible database viewer, or run these commands from the extracted repository directory:

```sh
sqlite3 -readonly database/NeedleAndGroove.db
```

Inside the SQLite shell:

```sql
.tables
.schema
.read sql/example_queries.sql
```

### Rebuild and verify (recommended)

Requires Python 3 with its standard `sqlite3` module; no third-party packages are needed.

```sh
python3 scripts/rebuild.py
```

This creates `build/NeedleAndGroove.db`, compares the complete schema and every row against the original, checks integrity and foreign keys, verifies the negative-stock update trigger, and executes the example queries. It refuses to overwrite an existing file. To repeat, supply a new output filename:

```sh
python3 scripts/rebuild.py build/second-copy.db
```

### Rebuild with the SQLite command-line tool

From the repository root, use a new output filename:

```sh
mkdir -p build
sqlite3 build/from-sql.db < sql/rebuild.sql
```

Expected check output is `ok`, with no foreign-key violation rows. The `.read` and `.bail` commands are SQLite shell commands, not SQL accepted by other drivers. Other clients can execute numbered files 01–05 in order within one transaction, with `PRAGMA foreign_keys = ON` set before that transaction. The Python method performs the fuller comparison.

## Data model

![Original entity relationship diagram](docs/erd.svg)

The ERD uses conceptual names and types such as `ORDER_ITEMS`, `VARCHAR`, `TIMESTAMP` and `DECIMAL`; the implemented SQLite schema uses `OrderItems`, `TEXT` and `NUMERIC`. The database and exported schema are authoritative for exact names and constraints.

| Table | Purpose | Rows |
|---|---|---:|
| Artists | Recording artists | 6 |
| Customers | Customer profiles | 5 |
| Genres | Catalogue categories | 6 |
| Records | Products and stock | 8 |
| Orders | Customer orders | 6 |
| OrderItems | Order lines and purchase prices | 8 |
| Payments | Payment records | 5 |

There are 44 rows across 7 tables. Records reference artists and genres; orders reference customers; order items link orders and records; payments reference orders. A unique payment `order_id` allows at most one payment per order, but an order may have no payment.

## Original database constraints and stored objects

- All seven tables have integer primary keys.
- Unique constraints cover customer email, genre name and payment order ID. SQLite creates three automatic indexes for these constraints; there are no custom indexes.
- Six foreign-key relationships are declared. SQLite clients must enable foreign-key enforcement per connection.
- Order item quantities must be greater than zero.
- `prevent_negative_stock` rejects updates setting stock below zero. It does **not** prevent negative stock on insertion.
- There are no stored views. The empty views export records that fact rather than adding new assessed work.

## Dataset and limitations

The supplied customer emails use `example.com`, and password values are placeholders (`hash_001` through `hash_005`), not secure password hashes. Treat this as a demonstration dataset, not a production authentication system. Confirm that all names and other content are suitable for sharing before publication.

Dates are stored as text, and monetary columns use SQLite NUMERIC affinity; this is not a fixed-decimal money implementation. Status columns are unconstrained text. Table definitions and data are unchanged. Only the separately labelled portfolio version adds the missing deletion trigger. The examples include all order statuses where noted and should not be interpreted as recognised revenue reports.

## Additional portfolio files

- `database/NeedleAndGroove-portfolio.db`: updated database with both triggers.
- `sql/portfolio_queries.sql`: the report's four queries.
- `sql/updates/01_order_history_protection.sql`: missing trigger, applied once.
- `sql/optional/customer_order_index.sql`: optional performance proposal.
- `scripts/build_portfolio.py` and `scripts/verify_portfolio.py`: reconstruction and tests.
- `tests/expected-results.json`: expected query outputs.
- `docs/query-results.md`, `docs/design-and-operations.md`, `docs/portfolio-coverage.md`: results, rationale and coverage.

## Verification and provenance

See [verification results](docs/verification.md). Reconstruction preserves logical schema and data; SQLite file bytes can differ because storage layout is not part of the comparison. `checksums.sha256` records the byte identity of the original database and ERD. The original diagram filename was `Order Management Data Model-2026-10-29-183353.svg`.
