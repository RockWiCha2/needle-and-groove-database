# Inspection and reconstruction verification

Verified on 1 December 2026 using Python's SQLite library and the SQLite command-line tool.

| Check | Result |
|---|---|
| Source structure | 7 tables, 44 rows, 1 trigger |
| Views / explicit indexes | 0 / 0 |
| Automatic UNIQUE indexes | 3 |
| Source integrity check | ok |
| Source foreign-key check | No violations |
| Numbered SQL reconstruction | Complete schema and every row match |
| SQLite shell reconstruction | Complete schema and every row match; integrity ok; no foreign-key violations |
| Negative-stock update | Rejected by the original trigger; test rolled back |
| Five example queries | All execute successfully |
| Source assets | Copied byte-for-byte; SHA-256 values in checksums.sha256 |

The comparison covers table definitions, constraints, trigger SQL, automatic indexes and complete row multisets. It verifies logical equivalence, not binary identity of rebuilt databases. No views or custom indexes were invented. No repository was published.

## Portfolio update verification

The updated version passes all original reconstruction checks before the deletion trigger is applied. Verification then confirms the schema differs by exactly that trigger and that all 44 rows remain unchanged. All four portfolio queries match the recorded expected results. Both triggers pass allowed/rejected operation tests with foreign keys enabled and disabled; statement-level ABORT and full transaction rollback are checked. The optional index executes successfully on a disposable copy and is absent from distributed databases. Tests do not modify distributed files.

The final ZIP was extracted, all asset checksums checked, and the portfolio database rebuilt and verified from the extracted scripts.
