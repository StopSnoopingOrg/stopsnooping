#!/usr/bin/env python3
"""
Stop Snooping - Tools Database Management CLI
Helper utility for inspecting, managing, toggling visibility, and exporting tools in data/tools.db.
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

    c.execute("SELECT COUNT(*) FROM categories WHERE active = 1 AND visible = 1")
    vis_cat_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE active = 1")
    tool_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE active = 1 AND visible = 1")
    vis_tool_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE recommended = 'Yes' AND active = 1")
    rec_yes_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE recommended = 'No' AND active = 1")
    rec_no_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE affiliate = 1 AND active = 1")
    aff_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE open_source = 1 AND active = 1")
    os_count = c.fetchone()[0]

    c.execute("SELECT COUNT(*) FROM tools WHERE anonymous = 1 AND active = 1")
    anon_count = c.fetchone()[0]

    print("==================================================")
    print(" Stop Snooping Tools Database - Statistics")
    print("==================================================")
    print(f"Total Categories:      {cat_count} ({vis_cat_count} visible on /tools/)")
    print(f"Total Tools in DB:     {tool_count} ({vis_tool_count} visible on /tools/)")
    print(f"Recommended (Yes):     {rec_yes_count}")
    print(f"Not Recommended (No):  {rec_no_count}")
    print(f"Affiliate / Ref Links: {aff_count}")
    print(f"Open Source Tools:     {os_count}")
    print(f"Anonymous Signup/Pay:  {anon_count}")
    print("--------------------------------------------------")
    print("Breakdown by Tier (Active Tools):")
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
        c.execute("SELECT id, name, slug, visible FROM categories WHERE slug = ? OR id = ?", (args.category, args.category))
        cat = c.fetchone()
        if not cat:
            print(f"Category '{args.category}' not found.")
            sys.exit(1)

        vis_str = " [Visible on site]" if cat["visible"] else " [Hidden from site]"
        print(f"\nTools in category: {cat['name']} ({cat['slug']}){vis_str}")
        print("-" * 88)
        c.execute("""
            SELECT id, name, tier, deployment, platforms, anonymous, open_source, recommended, affiliate, visible, url
            FROM tools
            WHERE category_id = ? AND active = 1
            ORDER BY 
                CASE recommended WHEN 'Yes' THEN 3 WHEN '—' THEN 2 WHEN 'No' THEN 1 ELSE 0 END DESC,
                CASE tier WHEN 'T4' THEN 4 WHEN 'T3' THEN 3 WHEN 'T2' THEN 2 WHEN 'T1' THEN 1 ELSE 0 END DESC,
                name ASC
        """, (cat["id"],))
        tools = c.fetchall()
        for t in tools:
            rec_tag = f" [Rec: {t['recommended']}]" if t["recommended"] != "—" else ""
            aff_tag = " [Ref]" if t["affiliate"] else ""
            anon_tag = " [Anon]" if t["anonymous"] else ""
            os_tag = " [OS]" if t["open_source"] else ""
            vis_tag = "" if t["visible"] else " (hidden)"
            plat = f"({t['platforms']})" if t['platforms'] else ""
            print(f"#{t['id']:<3} {t['name']:<24} {t['tier']:<4} {t['deployment']:<10} {plat:<20}{rec_tag}{aff_tag}{anon_tag}{os_tag}{vis_tag}")
            if t["url"]:
                print(f"     URL: {t['url']}")
        print("-" * 88)
    else:
        print("\nAll Categories in Database:")
        print("-" * 80)
        c.execute("""
            SELECT c.id, c.slug, c.name, c.visible, COUNT(t.id) as tool_count
            FROM categories c
            LEFT JOIN tools t ON t.category_id = c.id AND t.active = 1
            WHERE c.active = 1
            GROUP BY c.id
            ORDER BY c.visible DESC, c.sort_order ASC, c.name ASC
        """)
        for r in c.fetchall():
            vis = "VISIBLE" if r["visible"] else "HIDDEN "
            print(f"[{vis}] [{r['id']:>2}] {r['slug']:<28} {r['name']:<32} ({r['tool_count']} tools)")
        print("-" * 80)
        print("Usage:")
        print("  python3 scripts/tools_cli.py list <slug_or_id>  # View tools in category")
        print("  python3 scripts/tools_cli.py show <slug_or_id>  # Make category visible")
        print("  python3 scripts/tools_cli.py hide <slug_or_id>  # Hide category from site")
    conn.close()

def cmd_show(args):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE categories SET visible = 1 WHERE slug = ? OR id = ?", (args.category, args.category))
    c.execute("UPDATE tools SET visible = 1 WHERE category_id IN (SELECT id FROM categories WHERE slug = ? OR id = ?)", (args.category, args.category))
    conn.commit()
    conn.close()
    print(f"Category '{args.category}' and its tools are now VISIBLE on /tools/.")
    import generate_tools
    generate_tools.generate_markdown()

def cmd_hide(args):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE categories SET visible = 0 WHERE slug = ? OR id = ?", (args.category, args.category))
    c.execute("UPDATE tools SET visible = 0 WHERE category_id IN (SELECT id FROM categories WHERE slug = ? OR id = ?)", (args.category, args.category))
    conn.commit()
    conn.close()
    print(f"Category '{args.category}' and its tools are now HIDDEN from /tools/.")
    import generate_tools
    generate_tools.generate_markdown()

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

    # show
    p_show = subparsers.add_parser("show", help="Make a category visible on the website")
    p_show.add_argument("category", help="Category slug or ID to show")

    # hide
    p_hide = subparsers.add_parser("hide", help="Hide a category from the website")
    p_hide.add_argument("category", help="Category slug or ID to hide")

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
    elif args.command == "show":
        cmd_show(args)
    elif args.command == "hide":
        cmd_hide(args)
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
