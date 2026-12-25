# Stop Snooping — Technical Documentation & Developer Guide

Technical reference, architecture overview, and database workflows for [Stop Snooping](https://stopsnooping.org).

---

## 1. Project Overview & Mission

**Stop Snooping** is an independent, ad-free, tracker-free digital privacy and security initiative. We provide practical, provider-agnostic advice structured around a 4-tier model to help people understand trade-offs between convenience and security.

- **Website**: [https://stopsnooping.org](https://stopsnooping.org) / [https://stopsnooping.com](https://stopsnooping.com)
- **GitHub**: [https://github.com/StopSnoopingOrg/stopsnooping](https://github.com/StopSnoopingOrg/stopsnooping)
- **Organization**: [https://github.com/StopSnoopingOrg](https://github.com/StopSnoopingOrg)
- **Contact**: [contact@stopsnooping.org](mailto:contact@stopsnooping.org)

---

## 2. The 4-Tier Privacy & Security Matrix

All articles and comparison matrices evaluate options across 4 standardized tiers:

| Tier | Level | Description | Recommendation |
| :---: | :--- | :--- | :--- |
| **T1** | **Exposed** | Default settings, unencrypted channels, or high-risk tracking practices. | Avoid / Not Recommended |
| **T2** | **Basic** | Better than default, but relies on vendor-locked ecosystems or partial encryption. | Baseline only |
| **T3** | **Advanced** | Strong privacy, audited architecture, robust encryption, and high usability. | **Recommended for most** |
| **T4** | **Secure** | Zero-access encryption, open source, anonymous signup/payment, maximum compartmentalization. | Best for high threat models |

---

## 3. Tech Stack & Frontend Architecture

- **Static Site Generator**: [Hugo](https://gohugo.io/) (`>= 0.140.0`, extended edition)
- **Database Engine**: [SQLite 3](https://www.sqlite.org/) (`data/tools.db` + `data/tools.sql`)
- **Hosting Target**: [Cloudflare Pages](https://pages.cloudflare.com/)
- **Deployment**: [Cloudflare Wrangler CLI](https://developers.cloudflare.com/workers/wrangler/)
- **Zero Runtime Dependencies**: No npm packages, frameworks, or trackers.
- **Embedded Fluid CSS**: Minimal styling (`< 4KB`) embedded in `layouts/_default/baseof.html`.
- **Theme Engine**: System preference auto-detection (`prefers-color-scheme`), anti-flash inline script, manual toggle (☀️ / 🌙), and `localStorage` persistence.
- **Reader Controls**: Progressive enhancement JS (`static/js/reader-controls.js`) for dynamic Tier filtering and Technical Depth toggling.

---

## 4. SQLite Tools Database & Generation Engine

Comparison tables on the [Tools Page](https://stopsnooping.org/tools/) are powered by an SQLite database (`data/tools.db`, auto-bootstrapped from the version-controlled `data/tools.sql` snapshot) containing 300+ audited tools across 41 categories.

### Database Schema
- **`categories`**: `id`, `slug`, `name`, `sort_order`, `description`, `visible` (0/1), `active` (0/1).
- **`tools`**: `id`, `category_id`, `name`, `url`, `tier` (`T1`–`T4`), `anonymous` (0/1), `open_source` (`Full`, `Client`, `No`), `deployment` (`Cloud`, `Hybrid`, `Self Hosted`, `Offline`), `platforms`, `recommended` (`Yes`, `No`, `—`), `affiliate` (0/1), `affiliate_url`, `affiliate_network`, `affiliate_dual_link` (0/1), `affiliate_verified_at`, `previous_breach`, `breach_details`, `notes`, `pricing`, `jurisdiction`, `type`, `last_audited_at`, `sort_order`, `visible` (0/1), `active` (0/1).

### Markdown Generator (`scripts/generate_tools.py`)
- Auto-imports `data/tools.sql` into `data/tools.db` on fresh clones if missing or newer.
- Compiles the category TOC, disclosure callout, and Markdown comparison tables (including `Previous Breach` badges and `rel="sponsored"` referral badges) into `content/tools/_index.md` using `content/tools/_index.template.md`.
- Auto-exports `data/tools.sql` snapshot on every generation run.

### Tools CLI Management (`scripts/tools_cli.py`)
Run helper CLI commands to manage the database:

```bash
# View database statistics (visible vs hidden count, tier, breach, & affiliate breakdown)
python3 scripts/tools_cli.py stats

# List categories and tool counts
python3 scripts/tools_cli.py list

# List all tools in a category
python3 scripts/tools_cli.py list vpn

# Make a category visible on the website
python3 scripts/tools_cli.py show vpn

# Hide a category from the website
python3 scripts/tools_cli.py hide vpn

# Add an approved referral link (use --dual-link for ad-blocker-blocked networks)
python3 scripts/tools_cli.py set-affiliate "NextDNS" "https://nextdns.io/?from=..." --network Direct

# Record a verified previous security/privacy incident
python3 scripts/tools_cli.py set-breach "Example" "2025" "Concise factual summary and remediation."

# Verify DB invariants and all /tools/#anchor links inside published articles
python3 scripts/tools_cli.py verify

# Export / Import SQLite database from data/tools.sql
python3 scripts/tools_cli.py export
python3 scripts/tools_cli.py import
```

---

## 5. Developer Workflows & Scripts

Run these helper scripts from the repository root:

| Script | Command | Purpose |
| :--- | :--- | :--- |
| **`dev.sh`** | `./dev.sh` | Compiles tools from DB and starts local Hugo dev server on `http://localhost:1313/`. |
| **`build.sh`** | `./build.sh` | Compiles tools from DB and verifies Hugo static build in `public/`. |
| **`deploy.sh`** | `./deploy.sh [message]` | Compiles tools, auto-commits git changes, pushes to GitHub (`origin main`), builds minified site, and deploys to Cloudflare Pages. |
| **`new_article.sh`** | `./new_article.sh` | Interactive CLI wizard to scaffold a new article with pre-configured tier and technical shortcodes. |

---

## 6. Directory Structure

```
stopsnooping/
├── hugo.toml                    # Hugo site configuration & menus
├── wrangler.toml                # Cloudflare Pages configuration
├── build.sh                     # Build validation script
├── deploy.sh                    # Full commit + git push + Cloudflare deploy script
├── dev.sh                       # Local live-reload development server
├── new_article.sh               # New article scaffolding wizard
├── data/
│   ├── tools.db                 # SQLite binary database (240+ tools)
│   └── tools.sql                # Version-controlled SQL text dump
├── scripts/
│   ├── generate_tools.py        # Compiles SQLite DB into content/tools/_index.md
│   ├── init_tools_db.py         # Initializer & CSV importer
│   └── tools_cli.py             # CLI database management & category visibility tool
├── content/
│   ├── _index.md                # Homepage content
│   ├── about.md                 # About page & transparency policy
│   ├── tools/
│   │   ├── _index.template.md   # Base template for tools page
│   │   └── _index.md            # Auto-generated tools directory page
│   └── articles/
│       ├── _index.md            # Articles list index
│       ├── email-privacy.md     # Email Privacy Guide
│       └── password-management.md # Password Management Guide
├── layouts/
│   ├── index.html               # Homepage layout
│   ├── _default/
│   │   ├── baseof.html          # Base HTML skeleton + embedded CSS + theme engine
│   │   ├── list.html            # Article listing layout
│   │   └── single.html          # Single article layout + interactive reading controls
│   └── shortcodes/
│       ├── tier.html            # Shortcode: {{< tier num="1-4" tag="..." >}}
│       └── tech.html            # Shortcode: {{< tech >}}
├── static/
│   ├── favicon.ico              # Multi-resolution favicon
│   ├── images/                  # Brand logos & assets
│   └── js/
│       └── reader-controls.js   # Theme toggling & Tier/Tech reader filter engine
└── public/                      # Compiled production static output
```

---

## 7. Writing Articles & Guidelines

Every article in `content/articles/` is written in Markdown and remains **strictly provider-agnostic**.

- Instead of hardcoding providers directly into article prose, link to the relevant section anchor on the Tools page:
  - `[custom domain registrar](/tools/#domain-registrars)`
  - `[email aliasing service](/tools/#email-routing)`
  - `[encrypted email provider](/tools/#encrypted-email)`
  - `[password manager](/tools/#password-managers)`
  - `[hardware security key](/tools/#hardware-authentication)`
- Use shortcodes for tier evaluations:
  ```markdown
  {{< tier num="3" tag="Tier 3: Advanced" >}}
  Your actionable tier guidance here.
  {{< /tier >}}
  ```
- Use the diagram shortcode for theme-aware inline SVG figures (stored in `assets/diagrams/`):
  ```markdown
  {{< diagram src="example-flow.svg" caption="Accessible caption explaining the visual." >}}
  ```
- Use the technical shortcode for deep-dive sections:
  ```markdown
  {{< tech >}}
  Deep technical explanation (hidden by default unless user toggles Technical Depth).
  {{< /tech >}}
  ```
