"""Rebuild the original, apply the portfolio trigger, and verify the result."""
from pathlib import Path
import subprocess
import sys
import sqlite3
ROOT = Path(__file__).resolve().parents[1]
target = Path(sys.argv[1]).resolve() if len(sys.argv)>1 else ROOT/'build/NeedleAndGroove-portfolio.db'
subprocess.run([sys.executable, str(ROOT/'scripts/rebuild.py'), str(target)], check=True)
with sqlite3.connect(target) as db:
    db.executescript('BEGIN;\n'+(ROOT/'sql/updates/01_order_history_protection.sql').read_text()+'\nCOMMIT;')
subprocess.run([sys.executable, str(ROOT/'scripts/verify_portfolio.py'), str(target)], check=True)
