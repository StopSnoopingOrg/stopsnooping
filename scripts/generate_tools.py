#!/usr/bin/env python3
"""
Stop Snooping - Markdown Generator from SQLite Database
Auto-syncs data/tools.db from data/tools.sql on fresh clones, compiles
content/tools/_index.md using content/tools/_index.template.md, and
exports data/tools.sql so git always tracks the canonical text snapshot.
"""
import html
import sys
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tools.db"
SQL_PATH = DATA_DIR / "tools.sql"
TEMPLATE_PATH = BASE_DIR / "content" / "tools" / "_index.template.md"
OUTPUT_PATH = BASE_DIR / "content" / "tools" / "_index.md"


def ensure_db():
    """Ensure data/tools.db exists and is synced from data/tools.sql if missing or older."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    if not DB_PATH.exists():
        if not SQL_PATH.exists():
            print(f"Error: Neither {DB_PATH} nor {SQL_PATH} exists.")
            sys.exit(1)
        conn = sqlite3.connect(DB_PATH)
        conn.executescript(SQL_PATH.read_text(encoding="utf-8"))
        conn.commit()
        conn.close()
        print(f"Bootstrapped {DB_PATH} from {SQL_PATH}")
    elif SQL_PATH.exists() and SQL_PATH.stat().st_mtime > DB_PATH.stat().st_mtime + 1:
        DB_PATH.unlink()
        conn = sqlite3.connect(DB_PATH)
        conn.executescript(SQL_PATH.read_text(encoding="utf-8"))
        conn.commit()
        conn.close()
        print(f"Re-imported newer {SQL_PATH} into {DB_PATH}")


def get_db():
    ensure_db()
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def export_sql(conn):
    """Dump SQLite database to plain SQL text file for git tracking."""
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    with open(SQL_PATH, "w", encoding="utf-8") as f:
        for line in conn.iterdump():
            f.write(f"{line}\n")


def escape_cell(text):
    if not text:
        return "—"
    return str(text).replace("|", "\\|").strip()


def format_provider_cell(t):
    name = html.escape(t["name"])
    url = (t["url"] or "").strip()
    aff = bool(t["affiliate"])
    aff_url = (t["affiliate_url"] or "").strip() if "affiliate_url" in t.keys() else ""
    dual = bool(t["affiliate_dual_link"]) if "affiliate_dual_link" in t.keys() else False

    if aff and aff_url:
        safe_aff = html.escape(aff_url, quote=True)
        if dual and url:
            safe_url = html.escape(url, quote=True)
            return (
                f'<a href="{safe_url}" rel="noopener noreferrer"><strong>{name}</strong></a> '
                f'<a href="{safe_aff}" class="badge badge-ref" rel="sponsored noopener noreferrer" '
                f'title="Optional referral link — supports Stop Snooping at no extra cost; never affects ratings">ref</a>'
            )
        return (
            f'<a href="{safe_aff}" rel="sponsored noopener noreferrer"><strong>{name}</strong></a> '
            f'<a href="#referral-disclosure" class="badge badge-ref" '
            f'title="Referral link — supports Stop Snooping at no extra cost; never affects ratings">ref</a>'
        )
    if url:
        safe_url = html.escape(url, quote=True)
        return f'<a href="{safe_url}" rel="noopener noreferrer"><strong>{name}</strong></a>'
    return f"<strong>{name}</strong>"


def format_open_source(val):
    s = str(val or "").strip().lower()
    if s in ("full", "yes", "1", "true"):
        return "Yes"
    if s in ("client", "client-only", "partial"):
        return '<span title="Open-source client apps or firmware; backend or hardware elements are closed source">Client</span>'
    return "—"


def format_breach(t):
    breach = (t["previous_breach"] or "").strip() if "previous_breach" in t.keys() else ""
    details = (t["breach_details"] or "").strip() if "breach_details" in t.keys() else ""
    if not breach:
        return "—"
    safe_label = html.escape(breach)
    safe_tip = html.escape(details or f"Documented incident ({breach})", quote=True)
    return f'<span class="badge badge-breach" title="{safe_tip}">{safe_label} ⓘ</span>'


def generate_markdown():
    conn = get_db()
    cursor = conn.cursor()

    if not TEMPLATE_PATH.exists():
        print(f"Error: Template not found at {TEMPLATE_PATH}")
        sys.exit(1)

    template_content = TEMPLATE_PATH.read_text(encoding="utf-8")

    cursor.execute("""
        SELECT id, slug, name, description
        FROM categories
        WHERE active = 1 AND visible = 1
        ORDER BY sort_order ASC, name ASC
    """)
    categories = cursor.fetchall()

    toc_links = []
    sections = []
    total_tools_rendered = 0

    for cat in categories:
        cat_id = cat["id"]
        slug = cat["slug"]
        name = cat["name"]

        cursor.execute("""
            SELECT *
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
        toc_links.append(f'<a href="#{html.escape(slug, quote=True)}">{html.escape(name)} ({len(tools)})</a>')

        rows = []
        for t in tools:
            provider_cell = format_provider_cell(t)
            tier_val = (t["tier"] or "T3").strip()
            tier_cell = f'<span class="tier-pill tier-{html.escape(tier_val)}">{html.escape(tier_val)}</span>'
            anon_cell = "Yes" if t["anonymous"] else "—"
            os_cell = format_open_source(t["open_source"])
            deploy_cell = escape_cell(t["deployment"] or "Cloud")
            platform_cell = escape_cell(t["platforms"] or "—")

            rec_val = str(t["recommended"]).strip()
            if rec_val.lower() in ("yes", "1", "true"):
                rec_cell = '<span class="badge badge-rec-yes" title="Recommended by Stop Snooping">Yes</span>'
            elif rec_val.lower() in ("no", "-1", "false"):
                rec_cell = '<span class="badge badge-rec-no" title="Not recommended by Stop Snooping">No</span>'
            else:
                rec_cell = "—"

            breach_cell = format_breach(t)
            notes_cell = escape_cell(t["notes"] or "—")

            row_str = (
                f"| {provider_cell} | {tier_cell} | {anon_cell} | {os_cell} | "
                f"{deploy_cell} | {platform_cell} | {rec_cell} | {breach_cell} | {notes_cell} |"
            )
            rows.append(row_str)

        section_block = (
            f'### <span id="{slug}">{name}</span>\n\n'
            '<div class="tools-table-wrap">\n\n'
            "| Provider | Tier | Anonymous | Open source | Deployment | Platform | Recommended | Previous Breach | Notes |\n"
            "| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |\n"
            + "\n".join(rows)
            + "\n\n</div>"
        )
        sections.append(section_block)

    toc_html = '<nav class="tools-toc" aria-label="Tool categories">\n  ' + "\n  ".join(toc_links) + "\n</nav>"
    tools_markdown = "\n\n---\n\n".join(sections)

    if "<!-- TOOLS_TABLES -->" not in template_content:
        print("Error: Placeholder '<!-- TOOLS_TABLES -->' not found in template.")
        sys.exit(1)

    final_markdown = template_content.replace("<!-- TOOLS_TOC -->", toc_html)
    final_markdown = final_markdown.replace("<!-- TOOLS_TABLES -->", tools_markdown)

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(final_markdown, encoding="utf-8")

    export_sql(conn)
    conn.close()

    print(f"Generated {OUTPUT_PATH} ({len(sections)} categories, {total_tools_rendered} tools)")
    print(f"Exported SQL snapshot to {SQL_PATH}")


if __name__ == "__main__":
    generate_markdown()
