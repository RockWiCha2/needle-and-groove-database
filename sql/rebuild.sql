-- Run from the repository root against a NEW, empty database.
.bail on
PRAGMA foreign_keys = ON;
BEGIN TRANSACTION;
.read sql/01_schema.sql
.read sql/02_data.sql
.read sql/03_views.sql
.read sql/04_indexes.sql
.read sql/05_triggers.sql
COMMIT;
PRAGMA integrity_check;
PRAGMA foreign_key_check;
