#!/usr/bin/env python3
"""
Initialize data/tools.db from the version-controlled data/tools.sql snapshot
and regenerate content/tools/_index.md.
"""
import sqlite3
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tools.db"
SQL_PATH = DATA_DIR / "tools.sql"


def init_db():
    if not SQL_PATH.exists():
        print(f"Error: Canonical SQL snapshot not found at {SQL_PATH}")
        sys.exit(1)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    conn.executescript(SQL_PATH.read_text(encoding="utf-8"))
    conn.commit()

    vis_cat = conn.execute("SELECT COUNT(*) FROM categories WHERE visible = 1 AND active = 1").fetchone()[0]
    vis_tools = conn.execute("SELECT COUNT(*) FROM tools WHERE visible = 1 AND active = 1").fetchone()[0]
    total_tools = conn.execute("SELECT COUNT(*) FROM tools WHERE active = 1").fetchone()[0]
    conn.close()

    print(f"Initialized {DB_PATH} from {SQL_PATH}")
    print(f"Total Tools: {total_tools} | Visible Tools: {vis_tools} across {vis_cat} categories")


if __name__ == "__main__":
    init_db()
