# Portfolio coverage and provenance

Compared with the user-supplied CM2102 portfolio (31 pages). The report, screenshots, assessment cover and student identifier are not redistributed. This repository presents the technical work with regenerated query results.

| Portfolio section | Repository evidence |
|---|---|
| 1.1 Overview | README.md |
| 1.2 Schema, attributes and ERD | sql/01_schema.sql, docs/erd.svg |
| 1.2.3 Relationships and normalisation | docs/design-and-operations.md |
| 1.3 Example data | sql/02_data.sql, both databases (44 unchanged rows) |
| 1.4 Business rules | docs/design-and-operations.md, trigger scripts |
| 2.1–2.3 Creation and insertion | sql/01_schema.sql through 05_triggers.sql; scripts/rebuild.py |
| 2.4 Verification | Reconstruction checks, catalogue query and integrity checks |
| 3.1–3.4 Four queries | sql/portfolio_queries.sql, docs/query-results.md |
| 4.1 Stock trigger | sql/05_triggers.sql |
| 4.2 Deletion trigger | sql/updates/01_order_history_protection.sql; updated database only |
| 4.3 Tests and transaction behavior | scripts/verify_portfolio.py, docs/design-and-operations.md |
| 5.1 Concurrency | docs/design-and-operations.md |
| 5.2 Performance and scalability | docs/design-and-operations.md; optional index script |

## Changes from the first package

The original database remains byte-for-byte unchanged. The portfolio version adds exactly one schema object: the deletion trigger from section 4.2. No table definitions or data rows change. Record 8 retains the original stock of zero; the portfolio's stock of five is reproduced only during the rolled-back test. Both versions have no views and no custom indexes. The three UNIQUE indexes remain automatic.

The four portfolio queries and missing trigger were transcribed from the report. Documentation, automated tests and packaging were prepared with AI assistance; they are not original assessment evidence. The optional index is a proposal from the report, not a previously installed object. Original screenshots are replaced with reproducible checks and result tables, not presented as recovered submission evidence.
