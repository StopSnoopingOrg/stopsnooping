#!/usr/bin/env python3
"""
Initialize and populate data/tools.db SQLite database from existing tools and CSV.
"""
import os
import csv
import sqlite3
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DB_PATH = DATA_DIR / "tools.db"
CSV_PATH = Path("/Users/medpack/Downloads/privacy_security_products.csv")

def get_db():
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def create_schema(conn):
    cursor = conn.cursor()
    cursor.executescript("""
    CREATE TABLE IF NOT EXISTS categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        slug TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        sort_order INTEGER NOT NULL DEFAULT 0,
        description TEXT,
        active INTEGER NOT NULL DEFAULT 1,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    CREATE TABLE IF NOT EXISTS tools (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category_id INTEGER NOT NULL REFERENCES categories(id) ON DELETE CASCADE,
        name TEXT NOT NULL,
        url TEXT,
        tier TEXT NOT NULL DEFAULT 'T3',
        anonymous INTEGER NOT NULL DEFAULT 0,
        open_source INTEGER NOT NULL DEFAULT 0,
        deployment TEXT NOT NULL DEFAULT 'Cloud' CHECK(deployment IN ('Cloud', 'Hybrid', 'Self Hosted', 'Offline')),
        recommended INTEGER NOT NULL DEFAULT 0,
        affiliate INTEGER NOT NULL DEFAULT 0,
        notes TEXT,
        pricing TEXT,
        platforms TEXT,
        jurisdiction TEXT,
        type TEXT,
        sort_order INTEGER NOT NULL DEFAULT 0,
        active INTEGER NOT NULL DEFAULT 1,
        created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
        updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
    );

    CREATE INDEX IF NOT EXISTS idx_tools_category ON tools(category_id);
    CREATE INDEX IF NOT EXISTS idx_tools_active ON tools(active);
    CREATE INDEX IF NOT EXISTS idx_categories_active ON categories(active);
    """)
    conn.commit()

# Core initial categories
INITIAL_CATEGORIES = [
    ("domain-registrars", "Domain Registrars", 10),
    ("email-routing", "Email Aliasing & Catch-All Routing", 20),
    ("encrypted-email", "Encrypted Mailboxes", 30),
    ("password-managers", "Passwords & Authentication", 40),
    ("hardware-authentication", "Hardware-based Authentication", 50),
    ("vpn", "Virtual Private Networks (VPN)", 60),
    ("authenticator-2fa", "Authenticator & 2FA Apps", 70),
    ("secure-messaging", "Secure Messaging", 80),
    ("private-browsers", "Private Browsers", 90),
    ("browser-extensions", "Browser Extensions (Privacy & Security)", 100),
    ("private-search", "Private Search Engines", 110),
    ("cloud-storage", "Encrypted Cloud Storage", 120),
    ("notes-docs", "Encrypted Notes & Documents", 130),
    ("photo-storage", "Private Photo Storage", 140),
    ("private-calendars", "Private Calendars", 150),
    ("encrypted-dns", "Encrypted & Filtering DNS", 160),
    ("ad-tracker-blocking", "System-wide Ad & Tracker Blocking", 170),
    ("firewalls-network", "Firewalls & Network Monitoring", 180),
    ("file-disk-encryption", "File & Disk Encryption", 190),
    ("secure-file-sharing", "Secure File Sharing", 200),
    ("metadata-removal", "Metadata Removal & Anonymization", 210),
    ("secure-deletion", "Secure Deletion & Data Wiping", 220),
    ("encrypted-backup", "Encrypted Backup Solutions", 230),
    ("data-broker-removal", "Data Broker Removal Services", 240),
    ("breach-monitoring", "Breach & Identity Monitoring", 250),
    ("payment-masking", "Payment Masking & Virtual Cards", 260),
    ("mobile-os", "Privacy Mobile Operating Systems", 270),
    ("desktop-os", "Privacy Desktop Operating Systems", 280),
    ("router-security", "Router & Hardware Firewalls", 290),
    ("secure-email-clients", "Secure Email Clients", 300),
    ("private-maps", "Private Maps & Navigation", 310),
    ("private-health-apps", "Private Health & Fitness", 320),
    ("private-video-calls", "Private Video & Voice Calls", 330),
    ("alternative-app-stores", "Alternative App Stores & Frontends", 340),
    ("local-ai", "Local AI & Private LLMs", 350),
    ("os-security", "Operating System Security & Hardening", 360),
    ("antivirus-security", "Endpoint & Antivirus Security", 370),
    ("physical-privacy", "Physical Privacy & Hardware Accessories", 380),
]

# Existing vetted tools with specific referral links and exact ratings
EXISTING_TOOLS = [
    # Domain Registrars
    {
        "category_slug": "domain-registrars",
        "name": "Porkbun",
        "url": "https://porkbun.com/?ref=stopsnooping",
        "tier": "T3",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 1,
        "affiliate": 1,
        "notes": "Free WHOIS privacy, at-cost renewals",
        "sort_order": 10,
    },
    {
        "category_slug": "domain-registrars",
        "name": "Cloudflare",
        "url": "https://www.cloudflare.com/products/registrar/",
        "tier": "T3",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 1,
        "affiliate": 0,
        "notes": "Zero markup wholesale domain pricing",
        "sort_order": 20,
    },
    {
        "category_slug": "domain-registrars",
        "name": "Namecheap",
        "url": "https://www.namecheap.com/",
        "tier": "T3",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Established registrar with free privacy",
        "sort_order": 30,
    },
    {
        "category_slug": "domain-registrars",
        "name": "Infomaniak",
        "url": "https://www.infomaniak.com/",
        "tier": "T3",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Swiss jurisdiction & EU privacy",
        "sort_order": 40,
    },
    {
        "category_slug": "domain-registrars",
        "name": "Njalla",
        "url": "https://njal.la/",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Anonymous privacy-shield proxy",
        "sort_order": 50,
    },
    # Email Aliasing
    {
        "category_slug": "email-routing",
        "name": "Cloudflare",
        "url": "https://www.cloudflare.com/products/email-routing/",
        "tier": "T3",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 1,
        "affiliate": 0,
        "notes": "Free custom domain catch-all forwarding",
        "sort_order": 10,
    },
    {
        "category_slug": "email-routing",
        "name": "SimpleLogin",
        "url": "https://simplelogin.io/?ref=stopsnooping",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 1,
        "deployment": "Hybrid",
        "recommended": 1,
        "affiliate": 1,
        "notes": "Open-source, send & receive aliases, PGP",
        "sort_order": 20,
    },
    {
        "category_slug": "email-routing",
        "name": "Addy.io",
        "url": "https://addy.io/",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 1,
        "deployment": "Hybrid",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Open-source forwarding with GPG support",
        "sort_order": 30,
    },
    {
        "category_slug": "email-routing",
        "name": "Apple Hide My Email",
        "url": "https://support.apple.com/en-us/105078",
        "tier": "T2",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Built into iOS/macOS, vendor-locked",
        "sort_order": 40,
    },
    # Encrypted Mailboxes
    {
        "category_slug": "encrypted-email",
        "name": "Proton Mail",
        "url": "https://proton.me/mail?ref=stopsnooping",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 1,
        "affiliate": 1,
        "notes": "Swiss zero-access PGP storage, custom domains",
        "sort_order": 10,
    },
    {
        "category_slug": "encrypted-email",
        "name": "Tuta",
        "url": "https://tuta.com/",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 1,
        "affiliate": 0,
        "notes": "German jurisdiction, post-quantum encryption",
        "sort_order": 20,
    },
    {
        "category_slug": "encrypted-email",
        "name": "Mailbox.org",
        "url": "https://mailbox.org/",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Independent German privacy provider",
        "sort_order": 30,
    },
    {
        "category_slug": "encrypted-email",
        "name": "Posteo",
        "url": "https://posteo.de/",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 0,
        "deployment": "Cloud",
        "recommended": 0,
        "affiliate": 0,
        "notes": "Green hosting, anonymous payment options",
        "sort_order": 40,
    },
    # Passwords & Authentication
    {
        "category_slug": "password-managers",
        "name": "Bitwarden",
        "url": "https://bitwarden.com/?ref=stopsnooping",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 1,
        "deployment": "Hybrid",
        "recommended": 1,
        "affiliate": 1,
        "notes": "Open-source, audited, zero-knowledge vault",
        "sort_order": 10,
    },
    {
        "category_slug": "password-managers",
        "name": "KeePassXC",
        "url": "https://keepassxc.org/",
        "tier": "T4",
        "anonymous": 1,
        "open_source": 1,
        "deployment": "Offline",
        "recommended": 0,
        "affiliate": 0,
        "notes": "100% offline local encrypted database",
        "sort_order": 20,
    },
    # Hardware-based Authentication
    {
        "category_slug": "hardware-authentication",
        "name": "YubiKey",
        "url": "https://www.yubico.com/",
        "tier": "T4",
        "anonymous": 0,
        "open_source": 0,
        "deployment": "Offline",
        "recommended": 0,
        "affiliate": 0,
        "notes": "FIDO2/WebAuthn hardware security keys",
        "sort_order": 10,
    }
]

# CSV category to slug mapping
CSV_CATEGORY_MAP = {
    "VPN": "vpn",
    "Password Manager": "password-managers",
    "Authenticator / 2FA": "authenticator-2fa",
    "Hardware Security Key": "hardware-authentication",
    "Encrypted Email": "encrypted-email",
    "Email Aliasing": "email-routing",
    "Secure Messaging": "secure-messaging",
    "Private Browser": "private-browsers",
    "Browser Extension (Privacy)": "browser-extensions",
    "Private Search Engine": "private-search",
    "Encrypted Cloud Storage": "cloud-storage",
    "Encrypted Notes & Docs": "notes-docs",
    "Private Photo Storage": "photo-storage",
    "Private Calendar": "private-calendars",
    "Encrypted / Filtering DNS": "encrypted-dns",
    "Ad / Tracker Blocking (System-wide)": "ad-tracker-blocking",
    "Antivirus / Anti-malware": "antivirus-security",
    "Firewall / Network Monitor": "firewalls-network",
    "Data Broker Removal": "data-broker-removal",
    "Breach & Identity Monitoring": "breach-monitoring",
    "Payment Masking": "payment-masking",
    "File & Disk Encryption": "file-disk-encryption",
    "Built-in OS Security": "os-security",
    "Secure File Sharing": "secure-file-sharing",
    "Metadata Removal": "metadata-removal",
    "Secure Deletion": "secure-deletion",
    "Encrypted Backup": "encrypted-backup",
    "Privacy Mobile OS": "mobile-os",
    "Privacy Desktop OS": "desktop-os",
    "Router & Network Security": "router-security",
    "Secure Email Client": "secure-email-clients",
    "Private Maps": "private-maps",
    "Private Health Apps": "private-health-apps",
    "Private Video Calls": "private-video-calls",
    "Alternative App Sources & Frontends": "alternative-app-stores",
    "Local AI (Private Chat)": "local-ai",
    "Physical Privacy & Hardware": "physical-privacy",
}

def infer_deployment(tool_type, platforms, notes, category_slug):
    tt = (tool_type or "").lower()
    pf = (platforms or "").lower()
    nt = (notes or "").lower()

    if "hardware" in tt or "hardware" in category_slug or "physical" in category_slug or "usb" in pf:
        return "Offline"
    if "self-host" in tt or "self-host" in nt:
        return "Hybrid" if ("service" in tt or "freemium" in nt or "cloud" in nt) else "Self Hosted"
    if "offline" in nt or "offline" in tt or "local" in nt or "p2p" in nt or "boot" in pf or "airdrop" in nt:
        return "Offline"
    if "app" in tt and not "service" in tt and not "cloud" in nt:
        if "os" in category_slug or "browser" in category_slug or "extension" in category_slug or "metadata" in category_slug or "deletion" in category_slug or "client" in category_slug:
            return "Offline"
    return "Cloud"

def infer_tier(name, open_source, anonymous, deployment, notes, category_slug):
    nt = (notes or "").lower()
    nm = (name or "").lower()
    
    # Not recommended / exposed
    if "settlement" in nt or "kapens" in nt or "data-selling" in nt or "banned" in nt:
        return "T1"
    # Basic / mainstream
    if "vendor-locked" in nt or "telemetry" in nt or "google" in nm or "apple" in nm or "microsoft" in nm or "whatsapp" in nm or "meta" in nt or "zoom" in nm or "basic" in nt or "free tier (no data cap)" in nt:
        return "T2"
    # High security / privacy maximalist
    if anonymous or "tor" in nt or "onion" in nt or "zero-access" in nt or "e2e" in nt or "audited" in nt or "de-googled" in nt or "amnesic" in nt:
        return "T4"
    if open_source and (deployment == "Offline" or deployment == "Self Hosted"):
        return "T4"
    return "T3"

def infer_anonymous(notes, name, url):
    nt = (notes or "").lower()
    nm = (name or "").lower()
    if "anonymous" in nt or "cash" in nt or "monero" in nt or "no account required" in nt or "no user identifiers" in nt or "onion" in nt or "tor" in nt or "p2p" in nt or "offline" in nt or "no signup" in nt:
        return 1
    return 0

def init_db():
    conn = get_db()
    create_schema(conn)
    cursor = conn.cursor()

    # 1. Insert Categories
    category_id_map = {}
    for slug, name, sort_order in INITIAL_CATEGORIES:
        cursor.execute("""
            INSERT INTO categories (slug, name, sort_order)
            VALUES (?, ?, ?)
            ON CONFLICT(slug) DO UPDATE SET name=excluded.name, sort_order=excluded.sort_order
        """, (slug, name, sort_order))
        cursor.execute("SELECT id FROM categories WHERE slug = ?", (slug,))
        category_id_map[slug] = cursor.fetchone()[0]

    # 2. Insert Existing Vetted Tools (High Priority)
    existing_tool_names = set()
    for tool in EXISTING_TOOLS:
        cat_id = category_id_map[tool["category_slug"]]
        cursor.execute("""
            INSERT INTO tools (
                category_id, name, url, tier, anonymous, open_source,
                deployment, recommended, affiliate, notes, sort_order, active
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 1)
        """, (
            cat_id, tool["name"], tool["url"], tool["tier"], tool["anonymous"],
            tool["open_source"], tool["deployment"], tool["recommended"],
            tool["affiliate"], tool["notes"], tool["sort_order"]
        ))
        existing_tool_names.add(tool["name"].lower())

    # 3. Read and Insert CSV Tools
    if CSV_PATH.exists():
        with open(CSV_PATH, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            sort_order_counter = 100
            for row in reader:
                csv_cat = row.get("Category", "").strip()
                name = row.get("Name", "").strip()
                if not name or not csv_cat:
                    continue

                slug = CSV_CATEGORY_MAP.get(csv_cat)
                if not slug or slug not in category_id_map:
                    continue

                cat_id = category_id_map[slug]

                # Check if this exact tool is already loaded from EXISTING_TOOLS
                if name.lower() in existing_tool_names:
                    continue

                url = row.get("Website", "").strip()
                if url and not url.startswith("http://") and not url.startswith("https://"):
                    url = f"https://{url}"

                os_val = 1 if row.get("Open Source", "").strip().lower() == "yes" else 0
                tool_type = row.get("Type", "").strip()
                pricing = row.get("Pricing", "").strip()
                platforms = row.get("Platforms", "").strip()
                jurisdiction = row.get("HQ / Jurisdiction", "").strip()
                notes = row.get("Notes", "").strip()

                deployment = infer_deployment(tool_type, platforms, notes, slug)
                anonymous = infer_anonymous(notes, name, url)
                tier = infer_tier(name, os_val, anonymous, deployment, notes, slug)

                # Recommended heuristics for top community picks
                recommended = 0
                if name in ["Mullvad", "Signal", "IVPN", "Ente Auth", "Aegis Authenticator", "Tor Browser", "uBlock Origin", "Kagi", "Standard Notes", "Immich", "Pi-hole", "GrapheneOS", "Tails", "Qubes OS", "VeraCrypt", "Cryptomator", "Little Snitch", "Have I Been Pwned", "Privacy.com", "Syncthing"]:
                    recommended = 1

                cursor.execute("""
                    INSERT INTO tools (
                        category_id, name, url, tier, anonymous, open_source,
                        deployment, recommended, affiliate, notes, pricing,
                        platforms, jurisdiction, type, sort_order, active
                    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, 0, ?, ?, ?, ?, ?, ?, 1)
                """, (
                    cat_id, name, url, tier, anonymous, os_val,
                    deployment, recommended, notes, pricing,
                    platforms, jurisdiction, tool_type, sort_order_counter
                ))
                sort_order_counter += 10

    conn.commit()
    cursor.execute("SELECT COUNT(*) FROM categories")
    cat_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM tools")
    tool_count = cursor.fetchone()[0]
    cursor.execute("SELECT COUNT(*) FROM tools WHERE affiliate = 1")
    affiliate_count = cursor.fetchone()[0]

    print(f"Successfully initialized {DB_PATH}")
    print(f"Categories: {cat_count} | Total Tools: {tool_count} | Affiliate Links: {affiliate_count}")
    conn.close()

if __name__ == "__main__":
    init_db()
