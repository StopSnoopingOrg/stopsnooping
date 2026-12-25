#!/usr/bin/env python3
"""
Stop Snooping - Tools Database Management CLI
Inspect, manage, toggle visibility, set approved referral links, record incident
disclosures, verify article anchor links, and export/import data/tools.sql.
"""
import argparse
import datetime
import re
import sqlite3
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tools.db"
SQL_PATH = DATA_DIR / "tools.sql"
ARTICLES_DIR = BASE_DIR / "content" / "articles"


def ensure_db():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DB_PATH.exists():
        if not SQL_PATH.exists():
            print(f"Error: Neither {DB_PATH} nor {SQL_PATH} exists.")
            sys.exit(1)
        conn = sqlite3.connect(DB_PATH)
        conn.executescript(SQL_PATH.read_text(encoding="utf-8"))
        conn.commit()
        conn.close()


def get_db():
    ensure_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def regenerate():
    import generate_tools
    generate_tools.generate_markdown()


def cmd_stats(args):
    conn = get_db()
    c = conn.cursor()

    cat_count = c.execute("SELECT COUNT(*) FROM categories WHERE active = 1").fetchone()[0]
    vis_cat_count = c.execute("SELECT COUNT(*) FROM categories WHERE active = 1 AND visible = 1").fetchone()[0]
    tool_count = c.execute("SELECT COUNT(*) FROM tools WHERE active = 1").fetchone()[0]
    vis_tool_count = c.execute("SELECT COUNT(*) FROM tools WHERE active = 1 AND visible = 1").fetchone()[0]
    rec_yes_count = c.execute("SELECT COUNT(*) FROM tools WHERE recommended = 'Yes' AND active = 1").fetchone()[0]
    rec_no_count = c.execute("SELECT COUNT(*) FROM tools WHERE recommended = 'No' AND active = 1").fetchone()[0]
    aff_count = c.execute("SELECT COUNT(*) FROM tools WHERE affiliate = 1 AND active = 1").fetchone()[0]
    breach_count = c.execute(
        "SELECT COUNT(*) FROM tools WHERE previous_breach IS NOT NULL AND TRIM(previous_breach) != '' AND active = 1"
    ).fetchone()[0]
    os_full = c.execute("SELECT COUNT(*) FROM tools WHERE open_source = 'Full' AND active = 1").fetchone()[0]
    os_client = c.execute("SELECT COUNT(*) FROM tools WHERE open_source = 'Client' AND active = 1").fetchone()[0]
    anon_count = c.execute("SELECT COUNT(*) FROM tools WHERE anonymous = 1 AND active = 1").fetchone()[0]

    print("==================================================")
    print(" Stop Snooping Tools Database - Statistics")
    print("==================================================")
    print(f"Total Categories:       {cat_count} ({vis_cat_count} visible on /tools/)")
    print(f"Total Tools in DB:      {tool_count} ({vis_tool_count} visible on /tools/)")
    print(f"Recommended (Yes):      {rec_yes_count}")
    print(f"Not Recommended (No):   {rec_no_count}")
    print(f"Active Affiliate Links: {aff_count}")
    print(f"Documented Breaches:    {breach_count}")
    print(f"Open Source (Full):     {os_full}  |  (Client-only): {os_client}")
    print(f"Anonymous Signup/Use:   {anon_count}")
    print("--------------------------------------------------")
    print("Breakdown by Tier (Active Tools):")
    for row in c.execute("""
        SELECT tier, COUNT(*) as cnt
        FROM tools
        WHERE active = 1
        GROUP BY tier
        ORDER BY CASE tier WHEN 'T4' THEN 4 WHEN 'T3' THEN 3 WHEN 'T2' THEN 2 WHEN 'T1' THEN 1 ELSE 0 END DESC
    """):
        print(f"  {row['tier']}: {row['cnt']} tools")

    print("--------------------------------------------------")
    print("Breakdown by Deployment:")
    for row in c.execute("""
        SELECT deployment, COUNT(*) as cnt
        FROM tools
        WHERE active = 1
        GROUP BY deployment
        ORDER BY cnt DESC
    """):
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
        print("-" * 100)
        for t in c.execute("""
            SELECT *
            FROM tools
            WHERE category_id = ? AND active = 1
            ORDER BY
                CASE recommended WHEN 'Yes' THEN 3 WHEN '—' THEN 2 WHEN 'No' THEN 1 ELSE 0 END DESC,
                CASE tier WHEN 'T4' THEN 4 WHEN 'T3' THEN 3 WHEN 'T2' THEN 2 WHEN 'T1' THEN 1 ELSE 0 END DESC,
                sort_order ASC,
                name ASC
        """, (cat["id"],)):
            rec_tag = f" [Rec: {t['recommended']}]" if t["recommended"] != "—" else ""
            aff_tag = f" [Ref:{t['affiliate_network'] or 'on'}]" if t["affiliate"] else ""
            anon_tag = " [Anon]" if t["anonymous"] else ""
            os_tag = f" [OSS:{t['open_source']}]" if t["open_source"] != "No" else ""
            breach_tag = f" [Breach:{t['previous_breach']}]" if t["previous_breach"] else ""
            vis_tag = "" if t["visible"] else " (hidden)"
            plat = f"({t['platforms']})" if t["platforms"] else ""
            print(f"#{t['id']:<3} {t['name']:<26} {t['tier']:<4} {t['deployment']:<11} {plat:<22}{rec_tag}{aff_tag}{anon_tag}{os_tag}{breach_tag}{vis_tag}")
            if t["url"]:
                print(f"     URL: {t['url']}")
            if t["affiliate_url"]:
                print(f"     REF: {t['affiliate_url']}")
            if t["breach_details"]:
                print(f"     INC: {t['breach_details']}")
        print("-" * 100)
    else:
        print("\nAll Categories in Database:")
        print("-" * 86)
        for r in c.execute("""
            SELECT c.id, c.slug, c.name, c.visible, COUNT(t.id) as tool_count
            FROM categories c
            LEFT JOIN tools t ON t.category_id = c.id AND t.active = 1
            WHERE c.active = 1
            GROUP BY c.id
            ORDER BY c.visible DESC, c.sort_order ASC, c.name ASC
        """):
            vis = "VISIBLE" if r["visible"] else "HIDDEN "
            print(f"[{vis}] [{r['id']:>2}] {r['slug']:<26} {r['name']:<38} ({r['tool_count']} tools)")
        print("-" * 86)
    conn.close()


def cmd_show(args):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE categories SET visible = 1 WHERE slug = ? OR id = ?", (args.category, args.category))
    c.execute("UPDATE tools SET visible = 1 WHERE category_id IN (SELECT id FROM categories WHERE slug = ? OR id = ?)", (args.category, args.category))
    conn.commit()
    conn.close()
    print(f"Category '{args.category}' and its tools are now VISIBLE on /tools/.")
    regenerate()


def cmd_hide(args):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE categories SET visible = 0 WHERE slug = ? OR id = ?", (args.category, args.category))
    c.execute("UPDATE tools SET visible = 0 WHERE category_id IN (SELECT id FROM categories WHERE slug = ? OR id = ?)", (args.category, args.category))
    conn.commit()
    conn.close()
    print(f"Category '{args.category}' and its tools are now HIDDEN from /tools/.")
    regenerate()


def cmd_set_affiliate(args):
    if not args.affiliate_url.startswith("https://"):
        print("Error: affiliate_url must use https://")
        sys.exit(1)
    conn = get_db()
    c = conn.cursor()
    today = datetime.date.today().isoformat()
    c.execute(
        """
        UPDATE tools
        SET affiliate = 1,
            affiliate_url = ?,
            affiliate_network = ?,
            affiliate_dual_link = ?,
            affiliate_verified_at = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE LOWER(name) = LOWER(?) AND active = 1
        """,
        (args.affiliate_url, args.network, 1 if args.dual_link else 0, today, args.name),
    )
    if c.rowcount == 0:
        print(f"Error: Tool '{args.name}' not found.")
        conn.close()
        sys.exit(1)
    conn.commit()
    conn.close()
    print(f"Updated affiliate link for '{args.name}' ({c.rowcount} row(s)).")
    regenerate()


def cmd_clear_affiliate(args):
    conn = get_db()
    c = conn.cursor()
    c.execute(
        """
        UPDATE tools
        SET affiliate = 0,
            affiliate_url = NULL,
            affiliate_network = NULL,
            affiliate_dual_link = 0,
            affiliate_verified_at = NULL,
            updated_at = CURRENT_TIMESTAMP
        WHERE LOWER(name) = LOWER(?) AND active = 1
        """,
        (args.name,),
    )
    if c.rowcount == 0:
        print(f"Error: Tool '{args.name}' not found.")
        conn.close()
        sys.exit(1)
    conn.commit()
    conn.close()
    print(f"Cleared affiliate link for '{args.name}'.")
    regenerate()


def cmd_set_breach(args):
    conn = get_db()
    c = conn.cursor()
    today = datetime.date.today().isoformat()
    c.execute(
        """
        UPDATE tools
        SET previous_breach = ?,
            breach_details = ?,
            last_audited_at = ?,
            updated_at = CURRENT_TIMESTAMP
        WHERE LOWER(name) = LOWER(?) AND active = 1
        """,
        (args.label or None, args.details or None, today, args.name),
    )
    if c.rowcount == 0:
        print(f"Error: Tool '{args.name}' not found.")
        conn.close()
        sys.exit(1)
    conn.commit()
    conn.close()
    print(f"Updated breach disclosure for '{args.name}'.")
    regenerate()


def cmd_verify(args):
    """Verify DB invariants and check all /tools/#anchor links inside non-draft articles."""
    conn = get_db()
    c = conn.cursor()
    errors = []

    visible_slugs = {
        r["slug"] for r in c.execute("SELECT slug FROM categories WHERE active = 1 AND visible = 1")
    }
    all_slugs = {
        r["slug"] for r in c.execute("SELECT slug FROM categories WHERE active = 1")
    }

    # Check affiliate invariants
    for r in c.execute("SELECT name, url, affiliate, affiliate_url FROM tools WHERE active = 1"):
        if r["affiliate"] and not (r["affiliate_url"] or "").startswith("https://"):
            errors.append(f"Tool '{r['name']}' has affiliate=1 without valid https:// affiliate_url")
        if r["url"] and "?ref=stopsnooping" in r["url"]:
            errors.append(f"Tool '{r['name']}' still contains placeholder ?ref=stopsnooping in canonical url")

    # Check /tools/#slug anchors across articles
    anchor_re = re.compile(r"/tools/#([a-z0-9-]+)")
    if ARTICLES_DIR.exists():
        for md_file in sorted(ARTICLES_DIR.glob("*.md")):
            if md_file.name == "_index.md":
                continue
            text = md_file.read_text(encoding="utf-8")
            is_draft = bool(re.search(r"^draft:\s*true\s*$", text, re.MULTILINE))
            for match in anchor_re.finditer(text):
                slug = match.group(1)
                if slug not in all_slugs:
                    errors.append(f"{md_file.name}: broken anchor /tools/#{slug} (category does not exist)")
                elif not is_draft and slug not in visible_slugs:
                    errors.append(f"{md_file.name}: published article links to hidden category /tools/#{slug}")

    conn.close()

    if errors:
        print("Verification FAILED:")
        for e in errors:
            print(f"  - {e}")
        sys.exit(1)
    print(f"Verification passed ({len(visible_slugs)} visible categories, all article /tools/# anchors valid).")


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
    conn.executescript(sql_file.read_text(encoding="utf-8"))
    conn.commit()
    conn.close()
    print(f"Database imported successfully from {sql_file}")


def main():
    parser = argparse.ArgumentParser(description="Stop Snooping Tools Database CLI")
    subparsers = parser.add_subparsers(dest="command", help="Command to run")

    subparsers.add_parser("stats", help="Show database overview statistics")

    p_list = subparsers.add_parser("list", help="List categories or tools")
    p_list.add_argument("category", nargs="?", help="Category slug or ID to list tools for")

    p_show = subparsers.add_parser("show", help="Make a category visible on the website")
    p_show.add_argument("category", help="Category slug or ID to show")

    p_hide = subparsers.add_parser("hide", help="Hide a category from the website")
    p_hide.add_argument("category", help="Category slug or ID to hide")

    p_aff = subparsers.add_parser("set-affiliate", help="Set an approved official referral URL for a tool")
    p_aff.add_argument("name", help="Exact tool name")
    p_aff.add_argument("affiliate_url", help="Approved HTTPS referral URL")
    p_aff.add_argument("--network", default="Direct", help="Affiliate program or network name")
    p_aff.add_argument("--dual-link", action="store_true", help="Keep canonical link on name and render separate (ref) link")

    p_caff = subparsers.add_parser("clear-affiliate", help="Remove referral link from a tool")
    p_caff.add_argument("name", help="Exact tool name")

    p_br = subparsers.add_parser("set-breach", help="Record or clear a verified security/privacy incident")
    p_br.add_argument("name", help="Exact tool name")
    p_br.add_argument("label", help="Short label (e.g. '2024', '2022, 2024', or '' to clear)")
    p_br.add_argument("details", help="Concise factual summary of incident and remediation")

    subparsers.add_parser("verify", help="Verify DB invariants and article /tools/# anchor links")
    subparsers.add_parser("export", help="Export SQLite DB to data/tools.sql")

    p_imp = subparsers.add_parser("import", help="Import SQLite DB from data/tools.sql")
    p_imp.add_argument("file", nargs="?", help="Path to SQL file to import (default: data/tools.sql)")

    subparsers.add_parser("generate", help="Generate content/tools/_index.md from database")

    args = parser.parse_args()
    handlers = {
        "stats": cmd_stats,
        "list": cmd_list,
        "show": cmd_show,
        "hide": cmd_hide,
        "set-affiliate": cmd_set_affiliate,
        "clear-affiliate": cmd_clear_affiliate,
        "set-breach": cmd_set_breach,
        "verify": cmd_verify,
        "export": cmd_export,
        "import": cmd_import,
        "generate": lambda _: regenerate(),
    }
    handlers.get(args.command, cmd_stats)(args)


if __name__ == "__main__":
    main()
