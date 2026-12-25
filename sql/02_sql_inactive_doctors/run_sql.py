import sqlite3
import sys
import traceback
from pathlib import Path

SQL_ROOT = Path(__file__).resolve().parent.parent
PROB_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(SQL_ROOT.parent))
from record_helper import record_attempt

schema = (SQL_ROOT / "schema.sql").read_text(encoding="utf-8")
seed = (SQL_ROOT / "seed.sql").read_text(encoding="utf-8")
query_path = PROB_DIR / "starter.sql"
query = query_path.read_text(encoding="utf-8")

out_lines = []
err = ""
status = "OK"
try:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.executescript(schema)
    cur.executescript(seed)
    cur.execute(query)
    cols = [d[0] for d in cur.description] if cur.description else []
    rows = cur.fetchall()
    conn.close()

    if cols:
        out_lines.append(" | ".join(cols))
        out_lines.append("-" * 60)
    for r in rows:
        out_lines.append(" | ".join(str(v) for v in r))
except Exception:
    status = "ERROR"
    err = traceback.format_exc()

out_text = "\n".join(out_lines) + ("\n" if out_lines else "")
if out_text:
    print(out_text, end="")
if err:
    print(err, end="", file=sys.stderr)

record_attempt(PROB_DIR.name, query_path, out_text, err, status)
