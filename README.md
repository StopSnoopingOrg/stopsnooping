# Stop Snooping — Technical Documentation

Technical reference, architecture overview, and maintenance workflows for [Stop Snooping](https://stopsnooping.org).

---

## Tech Stack & Architecture

- **Static Site Generator**: [Hugo](https://gohugo.io/) (`>= 0.140.0`, extended)
- **Hosting Target**: [Cloudflare Pages](https://pages.cloudflare.com/)
- **Deployment Tool**: [Cloudflare Wrangler CLI](https://developers.cloudflare.com/workers/wrangler/)
- **Frontend Architecture**: 
  - Pure semantic HTML5 + single fluid CSS layout (`< 3.5KB` embedded in `layouts/_default/baseof.html`).
  - **Light & Dark Theme Engine**: Anti-flash script in `<head>`, OS `prefers-color-scheme` auto-detection, manual toggle button (☀️ / 🌙), and `localStorage` persistence.
  - **Progressive Enhancement JavaScript** (`static/js/reader-controls.js`, `~1.5KB`) for theme switching, interactive 4-tier filtering, and technical depth toggling.
- **Dependencies**: Zero npm/node_modules runtime dependencies.

---

## Maintenance Scripts

Run these helper scripts directly from the project root. You do not need to memorize any CLI commands.

| Script | Purpose | Command |
| :--- | :--- | :--- |
| **`./dev.sh`** | Starts local development server on `http://localhost:1313/` with live-reloading. | `./dev.sh` |
| **`./new_article.sh`** | Interactive wizard that creates a new article with pre-configured 4-tier and tech shortcodes. | `./new_article.sh` |
| **`./build.sh`** | Compiles and validates the static site into `public/`. | `./build.sh` |
| **`./deploy.sh`** | Automatically commits git changes, compiles the site (`hugo --minify`), and deploys directly to Cloudflare Pages via Wrangler. | `./deploy.sh` |

---

## Project Directory Structure

```
stopsnooping/
├── hugo.toml                    # Core Hugo configuration & menus (Articles, Tools, About)
├── wrangler.toml                # Cloudflare Pages deployment configuration
├── deploy.sh                    # One-command build & Wrangler deploy script
├── new_article.sh               # Interactive new article creation wizard
├── dev.sh                       # Local Hugo dev server script
├── build.sh                     # Static build validator script
├── content/
│   ├── _index.md                # Homepage content in Markdown
│   ├── about.md                 # About & Monetization disclosure
│   ├── tools/
│   │   └── _index.md            # Categorized Tools Directory (#registrars, #email-routing, etc.)
│   └── articles/
│       ├── _index.md            # Articles section index
│       └── email-privacy.md     # Article markdown files
├── layouts/
│   ├── index.html               # Homepage layout
│   ├── _default/
│   │   ├── baseof.html          # Fluid HTML shell + embedded lightweight CSS + theme toggle
│   │   ├── list.html            # Chronological list layout
│   │   └── single.html          # Article single layout + reading control bar
│   └── shortcodes/
│       ├── tier.html            # Shortcode: {{< tier num="1-4" tag="..." >}}
│       └── tech.html            # Shortcode: {{< tech >}}
├── static/
│   ├── favicon.ico              # Multi-size ICO favicon
│   ├── images/
│   │   ├── logo_text_light.png  # Header logo (Light mode)
│   │   └── logo_text_dark.png   # Header logo (Dark mode)
│   └── js/
│       └── reader-controls.js   # Progressive enhancement controller (Theme, Tiers, Tech)
└── public/                      # Compiled production static files
```

---

## Writing Articles & Linking to Tools

Every article in `content/articles/` is written in Markdown and remains **provider-agnostic**. Instead of hardcoding specific service providers in the text, use contextual anchor links to the **Tools & Recommended Providers Directory**:

- Registrar references: `[registrar of your choice](/tools/#registrars)`
- Email routing references: `[email routing provider](/tools/#email-routing)`
- Encrypted mail references: `[encrypted email provider](/tools/#encrypted-email)`
- Password managers & 2FA: `[password manager](/tools/#password-managers)`

### Custom Shortcode Reference:
1. **Tier Blocks**: `{{< tier num="3" tag="Tier 3: Advanced" >}} ... {{< /tier >}}`
2. **Technical Deep-Dives**: `{{< tech >}} ... {{< /tech >}}` (dynamically toggled by the Technical Depth switch).

---

## State Persistence & URL Sync

`static/js/reader-controls.js` manages state across:
- **Theme (`data-theme`)**: Persisted in `localStorage.getItem('stop_snooping_theme')`.
- **Tier Filter (`data-tier-filter`)**: Persisted in `localStorage` and synced with `?tier=4`.
- **Technical Mode (`.show-technical`)**: Persisted in `localStorage` and synced with `?tech=1`.

---

## Cloudflare Pages & Wrangler Deployment

### Manual Deployment via Script
```bash
./deploy.sh
```

### Cloudflare Pages Git Integration Settings
- **Framework Preset**: `Hugo`
- **Build Command**: `hugo --minify`
- **Build Output Directory**: `public`
- **Environment Variable**: `HUGO_VERSION = 0.165.0`
