"""Rebuild and verify using Python 3's standard library. Run from any directory."""
from pathlib import Path
from collections import Counter
import sqlite3
import sys

ROOT = Path(__file__).resolve().parents[1]
target = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / 'build/NeedleAndGroove.db'
target.parent.mkdir(parents=True, exist_ok=True)
# Exclusive creation prevents accidental replacement of an existing database.
with target.open('xb'):
    pass
original = sqlite3.connect((ROOT / 'database/NeedleAndGroove.db').as_uri() + '?mode=ro', uri=True)
rebuilt = sqlite3.connect(target)
def require(condition, message):
    if not condition:
        raise RuntimeError(message)
def schema(db):
    return db.execute('SELECT type, name, tbl_name, sql FROM sqlite_schema ORDER BY type, name').fetchall()
try:
    sql = '\n'.join(p.read_text(encoding='utf-8') for p in sorted((ROOT / 'sql').glob('0*.sql')))
    rebuilt.executescript('PRAGMA foreign_keys=ON; BEGIN TRANSACTION;\n' + sql + '\nCOMMIT;')
    require(schema(original) == schema(rebuilt), 'Schema mismatch')
    count = 0
    for name, in original.execute("SELECT name FROM sqlite_schema WHERE type='table'"):
        quoted = '"' + name.replace('"', '""') + '"'
        before = original.execute('SELECT * FROM ' + quoted).fetchall()
        after = rebuilt.execute('SELECT * FROM ' + quoted).fetchall()
        require(Counter(before) == Counter(after), 'Data mismatch: ' + name)
        count += len(after)
    for db in (original, rebuilt):
        require(db.execute('PRAGMA integrity_check').fetchall() == [('ok',)], 'Integrity check failed')
        require(not db.execute('PRAGMA foreign_key_check').fetchall(), 'Foreign key check failed')
    # Trigger behavior is checked in a transaction that is rolled back.
    try:
        rebuilt.execute('UPDATE Records SET stock_quantity=-1 WHERE record_id=1')
    except sqlite3.IntegrityError as exc:
        require('Stock quantity cannot be negative' in str(exc), 'Unexpected trigger error')
    else:
        raise RuntimeError('Negative-stock update was not rejected')
    finally:
        rebuilt.rollback()
    query = ''
    for line in (ROOT / 'sql/example_queries.sql').read_text().splitlines(True):
        query += line
        if sqlite3.complete_statement(query):
            rebuilt.execute(query).fetchall()
            query = ''
    print(f'PASS: schema, {count} rows, integrity, foreign keys, trigger and example queries. Output: {target}')
finally:
    original.close()
    rebuilt.close()
