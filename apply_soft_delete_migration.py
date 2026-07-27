# -*- coding: utf-8 -*-
"""Apply soft-delete migration + verify editable DB tables."""
from pathlib import Path
from urllib.parse import quote
import sys

try:
    import psycopg2
except ImportError:
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "psycopg2-binary", "-q"])
    import psycopg2

ROOT = Path(__file__).parent


def normalize_dsn(raw: str) -> str:
    raw = (raw or "").strip()
    if "?" in raw:
        base, query = raw.split("?", 1)
        parts = [p for p in query.split("&") if not p.lower().startswith("pgbouncer=")]
        raw = base + (("?" + "&".join(parts)) if parts else "")
    scheme, rest = raw.split("://", 1)
    creds, hostpart = rest.rsplit("@", 1)
    user, password = creds.split(":", 1) if ":" in creds else (creds, "")
    return f"{scheme}://{user}:{quote(password, safe='')}@{hostpart}"


def main():
    env = {}
    for line in (ROOT / ".env").read_text(encoding="utf-8").splitlines():
        if "=" in line and not line.strip().startswith("#"):
            k, v = line.split("=", 1)
            env[k.strip()] = v.strip().strip('"').strip("'")
    db = normalize_dsn(env.get("DIRECT_URL") or env.get("DATABASE_URL") or "")
    sql = (ROOT / "supabase_soft_delete.sql").read_text(encoding="utf-8")
    conn = psycopg2.connect(db)
    cur = conn.cursor()
    cur.execute(sql)
    conn.commit()

    checks = [
        ("checklist", "SELECT count(*) FROM checklist"),
        ("tasks", "SELECT count(*) FROM tasks WHERE deleted_at IS NULL"),
        ("tasks_recycled", "SELECT count(*) FROM tasks WHERE deleted_at IS NOT NULL"),
        ("marketing_keywords", "SELECT count(*) FROM marketing_keywords WHERE deleted_at IS NULL"),
        ("costing_scenarios", "SELECT count(*) FROM costing_scenarios"),
        ("costing_items", "SELECT count(*) FROM costing_items WHERE deleted_at IS NULL"),
    ]
    print("=== DB VERIFY ===")
    for name, q in checks:
        try:
            cur.execute(q)
            print(f"{name}: {cur.fetchone()[0]}")
        except Exception as e:
            print(f"{name}: ERROR {e}")
            conn.rollback()

    cur.execute(
        "SELECT column_name FROM information_schema.columns "
        "WHERE table_name = 'tasks' AND column_name = 'deleted_at'"
    )
    print("tasks.deleted_at:", "YES" if cur.fetchone() else "NO")
    cur.close()
    conn.close()
    print("MIGRATION_OK")


if __name__ == "__main__":
    main()
