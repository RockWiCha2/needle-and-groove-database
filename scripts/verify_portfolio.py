"""Verify on an in-memory copy; never mutate the supplied file."""
from pathlib import Path
from collections import Counter
import sqlite3, sys, json
ROOT = Path(__file__).resolve().parents[1]
path = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'database/NeedleAndGroove-portfolio.db'
def require(ok, msg):
    if not ok: raise RuntimeError(msg)
def connect_ro(p): return sqlite3.connect(p.as_uri()+'?mode=ro', uri=True)
def schema(db): return db.execute('SELECT type,name,tbl_name,sql FROM sqlite_schema ORDER BY type,name').fetchall()
with connect_ro(ROOT/'database/NeedleAndGroove.db') as original, connect_ro(path) as source:
    db = sqlite3.connect(':memory:'); source.backup(db)
    expected = sqlite3.connect(':memory:'); original.backup(expected)
    expected.executescript((ROOT/'sql/updates/01_order_history_protection.sql').read_text())
    require(schema(db)==schema(expected), 'Unexpected schema difference')
    for name, in original.execute("SELECT name FROM sqlite_schema WHERE type='table'"):
        q='SELECT * FROM "'+name.replace('"','""')+'"'
        require(Counter(db.execute(q))==Counter(original.execute(q)), 'Data mismatch: '+name)
    require(db.execute('PRAGMA integrity_check').fetchall()==[('ok',)], 'Integrity failure')
    require(not db.execute('PRAGMA foreign_key_check').fetchall(), 'Foreign key failure')
    statements=[]; buf=''
    for line in (ROOT/'sql/portfolio_queries.sql').read_text().splitlines(True):
        buf+=line
        if sqlite3.complete_statement(buf): statements.append(buf); buf=''
    results=json.loads((ROOT/'tests/expected-results.json').read_text())
    require(len(statements)==len(results)==4, 'Expected four queries')
    for sql, result in zip(statements, results):
        cur=db.execute(sql)
        require([d[0] for d in cur.description]==result['columns'], 'Column mismatch')
        require([list(row) for row in cur.fetchall()]==result['rows'], 'Query result mismatch')
    # Run both modes to establish trigger behavior independently of foreign keys.
    for enabled in (0,1):
        db.execute(f'PRAGMA foreign_keys={enabled}')
        require(db.execute('PRAGMA foreign_keys').fetchone()[0]==enabled, 'FK setting failed')
        db.execute('BEGIN')
        db.execute('UPDATE Records SET stock_quantity=5 WHERE record_id=8')
        try: db.execute('UPDATE Records SET stock_quantity=-5 WHERE record_id=8')
        except sqlite3.IntegrityError as exc: require(str(exc)=='Stock quantity cannot be negative','Wrong stock error')
        else: raise RuntimeError('Negative stock allowed')
        require(db.execute('SELECT stock_quantity FROM Records WHERE record_id=8').fetchone()==(5,), 'ABORT lost earlier valid update')
        db.execute("INSERT INTO Records VALUES (99,1,1,'Temporary Test Record',2026,19.99,5)")
        db.execute('DELETE FROM Records WHERE record_id=99')
        require(db.execute('SELECT COUNT(*) FROM Records WHERE record_id=99').fetchone()==(0,), 'Valid deletion failed')
        try: db.execute('DELETE FROM Records WHERE record_id=1')
        except sqlite3.IntegrityError as exc: require(str(exc)=='Cannot delete a record with existing orders', 'Wrong deletion error')
        else: raise RuntimeError('Ordered record deletion allowed')
        require(db.execute('SELECT COUNT(*) FROM Records WHERE record_id=1').fetchone()==(1,), 'Record removed')
        db.rollback()
        require(db.execute('SELECT stock_quantity FROM Records WHERE record_id=8').fetchone()==(0,), 'Rollback did not restore stock')
    # Optional index is validated only in this disposable copy.
    db.executescript((ROOT/'sql/optional/customer_order_index.sql').read_text())
    require(db.execute("SELECT name FROM sqlite_schema WHERE name='idx_orders_customer_id'").fetchone() is not None, 'Optional index missing')
    expected.close(); db.close()
print('PASS: unchanged 44 rows, original schema plus deletion trigger, four expected query results, valid/invalid operations with foreign keys ON and OFF, ABORT semantics, rollback, optional index.')
