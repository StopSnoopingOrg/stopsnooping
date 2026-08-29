#!/usr/bin/env python3
"""
Stop Snooping - Tools Database Management CLI
Helper utility for inspecting, managing, and exporting tools in data/tools.db.
"""
import sys
import argparse
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tools.db"
SQL_PATH = DATA_DIR / "tools.sql"

def get_db():
    if not DB_PATH.exists():
        print(f"Error: Database not found at {DB_PATH}")
        print("Run 'python3 scripts/init_tools_db.py' first.")
        sys.exit(1)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def cmd_stats(args):
    conn = get_db()
    c = conn.cursor()

    c.execute("SELECT COUNT(*) FROM categories WHERE active = 1")
    cat_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE active = 1")
    tool_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE recommended = 1 AND active = 1")
    rec_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE affiliate = 1 AND active = 1")
    aff_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE open_source = 1 AND active = 1")
    os_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE anonymous = 1 AND active = 1")
    anon_count = c.fetchone()[0]

    print("==================================================")
    print(" Stop Snooping Tools Database - Statistics")
    print("==================================================")
    print(f"Active Categories:     {cat_count}")
    print(f"Total Active Tools:    {tool_count}")
    print(f"Recommended Tools:     {rec_count}")
    print(f"Affiliate / Ref Links: {aff_count}")
    print(f"Open Source Tools:     {os_count}")
    print(f"Anonymous Signup/Pay:  {anon_count}")
    print("--------------------------------------------------")
    print("Breakdown by Tier:")
    c.execute("""
        SELECT tier, COUNT(*) as cnt
        FROM tools
        WHERE active = 1
        GROUP BY tier
        ORDER BY CASE tier WHEN 'T4' THEN 4 WHEN 'T3' THEN 3 WHEN 'T2' THEN 2 WHEN 'T1' THEN 1 ELSE 0 END DESC
    """)
    for row in c.fetchall():
        print(f"  {row['tier']}: {row['cnt']} tools")

    print("--------------------------------------------------")
    print("Breakdown by Deployment:")
    c.execute("""
        SELECT deployment, COUNT(*) as cnt
        FROM tools
        WHERE active = 1
        GROUP BY deployment
        ORDER BY cnt DESC
    """)
    for row in c.fetchall():
        print(f"  {row['deployment']}: {row['cnt']} tools")
    print("==================================================")
    conn.close()

def cmd_list(args):
    conn = get_db()
    c = conn.cursor()

    if args.category:
        c.execute("SELECT id, name, slug FROM categories WHERE slug = ? OR id = ?", (args.category, args.category))
        cat = c.fetchone()
        if not cat:
            print(f"Category '{args.category}' not found.")
            sys.exit(1)

        print(f"\nTools in category: {cat['name']} ({cat['slug']})")
        print("-" * 80)
        c.execute("""
            SELECT id, name, tier, deployment, anonymous, open_source, recommended, affiliate, url
            FROM tools
            WHERE category_id = ? AND active = 1
            ORDER BY recommended DESC, tier DESC, name ASC
        """, (cat["id"],))
        tools = c.fetchall()
        for t in tools:
            rec_tag = " [★ Rec]" if t["recommended"] else ""
            aff_tag = " [Ref]" if t["affiliate"] else ""
            anon_tag = " [Anon]" if t["anonymous"] else ""
            os_tag = " [OS]" if t["open_source"] else ""
            print(f"#{t['id']} {t['name']:<24} {t['tier']:<4} {t['deployment']:<10}{rec_tag}{aff_tag}{anon_tag}{os_tag}")
            if t["url"]:
                print(f"    URL: {t['url']}")
        print("-" * 80)
    else:
        print("\nAll Categories:")
        print("-" * 70)
        c.execute("""
            SELECT c.id, c.slug, c.name, COUNT(t.id) as tool_count
            FROM categories c
            LEFT JOIN tools t ON t.category_id = c.id AND t.active = 1
            WHERE c.active = 1
            GROUP BY c.id
            ORDER BY c.sort_order ASC, c.name ASC
        """)
        for r in c.fetchall():
            print(f"[{r['id']:>2}] {r['slug']:<28} {r['name']:<32} ({r['tool_count']} tools)")
        print("-" * 70)
        print("To view tools in a category: python3 scripts/tools_cli.py list <slug_or_id>")
    conn.close()

def cmd_export(args):
    conn = get_db()
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(SQL_PATH, "w", encoding="utf-8") as f:
        for line in conn.iterdump():
            f.write(f"{line}\n")
    conn.close()
    print(f"Database exported successfully to {SQL_PATH}")

def cmd_import(args):
    sql_file = Path(args.file) if args.file else SQL_PATH
    if not sql_file.exists():
        print(f"Error: SQL file not found at {sql_file}")
        sys.exit(1)

    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if DB_PATH.exists():
        DB_PATH.unlink()

    conn = sqlite3.connect(DB_PATH)
    with open(sql_file, "r", encoding="utf-8") as f:
        conn.executescript(f.read())
    conn.close()
    print(f"Database imported successfully from {sql_file}")

def main():
    parser = argparse.ArgumentParser(description="Stop Snooping Tools Database CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    # stats
    subparsers.add_parser("stats", help="Show database overview statistics")

    # list
    p_list = subparsers.add_parser("list", help="List categories or tools")
    p_list.add_argument("category", nargs="?", help="Category slug or ID to list tools for")

    # export
    subparsers.add_parser("export", help="Export SQLite DB to data/tools.sql")

    # import
    p_imp = subparsers.add_parser("import", help="Import SQLite DB from data/tools.sql")
    p_imp.add_argument("file", nargs="?", help="Path to SQL file to import (default: data/tools.sql)")

    # generate
    subparsers.add_parser("generate", help="Generate content/tools/_index.md from database")

    args = parser.parse_args()

    if args.command == "stats":
        cmd_stats(args)
    elif args.command == "list":
        cmd_list(args)
    elif args.command == "export":
        cmd_export(args)
    elif args.command == "import":
        cmd_import(args)
    elif args.command == "generate":
        import generate_tools
        generate_tools.generate_markdown()
    else:
        cmd_stats(args)

if __name__ == "__main__":
    main()
