#!/usr/bin/env python3
"""
Stop Snooping - Markdown Generator from SQLite Database
Compiles data/tools.db into content/tools/_index.md using content/tools/_index.template.md
and auto-exports data/tools.sql for version-controlled tracking.
"""
import sys
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tools.db"
SQL_PATH = DATA_DIR / "tools.sql"
TEMPLATE_PATH = BASE_DIR / "content" / "tools" / "_index.template.md"
OUTPUT_PATH = BASE_DIR / "content" / "tools" / "_index.md"

def get_db():
    if not DB_PATH.exists():
        print(f"Error: Database not found at {DB_PATH}")
        print("Run 'python3 scripts/init_tools_db.py' first.")
        sys.exit(1)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def export_sql(conn):
    """Dump SQLite database to plain SQL text file for git tracking."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(SQL_PATH, "w", encoding="utf-8") as f:
        for line in conn.iterdump():
            f.write(f"{line}\n")

def generate_markdown():
    conn = get_db()
    cursor = conn.cursor()

    if not TEMPLATE_PATH.exists():
        print(f"Error: Template not found at {TEMPLATE_PATH}")
        sys.exit(1)

    template_content = TEMPLATE_PATH.read_text(encoding="utf-8")

    # Fetch active and visible categories
    cursor.execute("""
        SELECT id, slug, name, description
        FROM categories
        WHERE active = 1 AND visible = 1
        ORDER BY sort_order ASC, name ASC
    """)
    categories = cursor.fetchall()

    sections = []
    total_tools_rendered = 0

    for cat in categories:
        cat_id = cat["id"]
        slug = cat["slug"]
        name = cat["name"]

        # Fetch active and visible tools for category
        cursor.execute("""
            SELECT name, url, tier, anonymous, open_source, deployment, platforms, recommended, notes
            FROM tools
            WHERE category_id = ? AND active = 1 AND visible = 1
            ORDER BY 
                CASE recommended WHEN 'Yes' THEN 3 WHEN '—' THEN 2 WHEN 'No' THEN 1 ELSE 0 END DESC,
                CASE tier WHEN 'T4' THEN 4 WHEN 'T3' THEN 3 WHEN 'T2' THEN 2 WHEN 'T1' THEN 1 ELSE 0 END DESC,
                sort_order ASC,
                name ASC
        """, (cat_id,))
        tools = cursor.fetchall()

        if not tools:
            continue

        total_tools_rendered += len(tools)

        # Build table rows
        rows = []
        for t in tools:
            # Provider link
            p_name = t["name"]
            url = t["url"]
            if url:
                provider_cell = f"**[{p_name}]({url})**"
            else:
                provider_cell = f"**{p_name}**"

            tier_cell = t["tier"] or "T3"
            anon_cell = "Yes" if t["anonymous"] else "—"
            os_cell = "Yes" if t["open_source"] else "—"
            deploy_cell = t["deployment"] or "Cloud"
            platform_cell = t["platforms"] or "—"

            rec_val = str(t["recommended"]).strip()
            if rec_val.lower() in ("yes", "1", "true"):
                rec_cell = '<span title="Recommended by Stop Snooping">Yes</span>'
            elif rec_val.lower() in ("no", "-1", "false"):
                rec_cell = '<span title="Not recommended by Stop Snooping">No</span>'
            else:
                rec_cell = "—"

            notes_cell = t["notes"] or "—"

            row_str = f"| {provider_cell} | {tier_cell} | {anon_cell} | {os_cell} | {deploy_cell} | {platform_cell} | {rec_cell} | {notes_cell} |"
            rows.append(row_str)

        table_header = (
            f'### <span id="{slug}">{name}</span>\n\n'
            "| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Notes |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :--- |\n" +
            "\n".join(rows)
        )
        sections.append(table_header)

    tools_markdown = "\n\n---\n\n".join(sections)

    if "<!-- TOOLS_TABLES -->" not in template_content:
        print("Error: Placeholder '<!-- TOOLS_TABLES -->' not found in template.")
        sys.exit(1)

    final_markdown = template_content.replace("<!-- TOOLS_TABLES -->", tools_markdown)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(final_markdown, encoding="utf-8")

    # Auto export SQL text dump
    export_sql(conn)
    conn.close()

    print(f"Generated {OUTPUT_PATH} ({len(sections)} categories, {total_tools_rendered} tools)")
    print(f"Exported SQL snapshot to {SQL_PATH}")

if __name__ == "__main__":
    generate_markdown()
