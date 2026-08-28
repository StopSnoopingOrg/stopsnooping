# Stop Snooping — Technical Documentation

Technical reference, architecture overview, and maintenance workflows for [stopsnooping.com](https://stopsnooping.com).

---

## 🛠️ Tech Stack & Architecture

- **Static Site Generator**: [Hugo](https://gohugo.io/) (`>= 0.140.0`, extended)
- **Hosting Target**: [Cloudflare Pages](https://pages.cloudflare.com/)
- **Deployment Tool**: [Cloudflare Wrangler CLI](https://developers.cloudflare.com/workers/wrangler/)
- **Frontend Architecture**: 
  - Pure semantic HTML5 + single fluid CSS layout (`< 3KB` embedded in `layouts/_default/baseof.html`).
  - Native dark/light mode via CSS `prefers-color-scheme`.
  - Progressive enhancement JavaScript (`static/js/reader-controls.js`, `~1KB`) for interactive Tier 4 filtering and technical depth toggle.
- **Dependencies**: Zero npm/node_modules runtime dependencies.

---

## ⚡ Quick Maintenance Scripts

Run these helper scripts directly from the project root. You do not need to memorize any CLI commands.

| Script | Purpose | Command |
| :--- | :--- | :--- |
| **`./dev.sh`** | Starts local development server on `http://localhost:1313/` with live-reloading. | `./dev.sh` |
| **`./new_article.sh`** | Interactive wizard that creates a new article with pre-configured 4-tier and tech shortcodes. | `./new_article.sh` |
| **`./build.sh`** | Compiles and validates the static site into `public/`. | `./build.sh` |
| **`./deploy.sh`** | Compiles the site (`hugo --minify`) and deploys directly to Cloudflare Pages via Wrangler. | `./deploy.sh` |

---

## 📁 Project Directory Structure

```
stopsnooping/
├── hugo.toml                    # Core Hugo configuration & menus
├── wrangler.toml                # Cloudflare Pages deployment configuration
├── deploy.sh                    # One-command build & Wrangler deploy script
├── new_article.sh               # Interactive new article creation wizard
├── dev.sh                       # Local Hugo dev server script
├── build.sh                     # Static build validator script
├── content/
│   ├── _index.md                # Homepage content
│   ├── about.md                 # About & Monetization disclosure
│   └── articles/
│       ├── _index.md            # Articles section index
│       └── email-privacy.md     # Article markdown files
├── layouts/
│   ├── index.html               # Homepage layout
│   ├── _default/
│   │   ├── baseof.html          # Fluid HTML shell + embedded lightweight CSS
│   │   ├── list.html            # Chronological list layout
│   │   └── single.html          # Article single layout + reading control bar
│   └── shortcodes/
│       ├── tier.html            # Shortcode: {{< tier num="1-4" tag="..." >}}
│       └── tech.html            # Shortcode: {{< tech >}}
├── static/
│   └── js/
│       └── reader-controls.js   # Progressive enhancement controller
└── public/                      # Compiled production static files (git-ignored)
```

---

## 📝 Writing Articles & Shortcode Reference

Every article in `content/articles/` is written in Markdown and supports two custom Hugo shortcodes:

### 1. The `tier` Shortcode
Wraps advice inside a styled, filterable tier container (`1`, `2`, `3`, or `4`):

```markdown
{{< tier num="3" tag="Tier 3: Privacy with Convenience" >}}
### Your Title Here
Content for Tier 3...
{{< /tier >}}
```

### 2. The `tech` Shortcode
Wraps deep-dive specifications (raw DNS tables, RFC syntax, encryption mechanics) that are dynamically toggled by the **Technical Depth** checkbox:

```markdown
{{< tech >}}
#### Technical DNS Specification:
- **MX**: `route1.mx.cloudflare.net` (Priority 45)
- **SPF**: `v=spf1 include:_spf.mx.cloudflare.net ~all`
- **DMARC**: `v=DMARC1; p=reject; sp=reject; adkim=r; aspf=r;`
{{< /tech >}}
```

---

## 🎛️ Interactive Reader Controls (State & URL Sync)

`static/js/reader-controls.js` controls the DOM state via CSS classes and data attributes:

- **Tier Filtering**: Setting a tier (`1`, `2`, `3`, `4`) applies `data-tier-filter="<num>"` to `<body>`, isolating that tier and hiding others. Selecting `all` removes the attribute.
- **Technical Toggle**: Toggling the checkbox toggles `.show-technical` on `<body>`, which unhides `.tech-block` elements.
- **Persistence**: Saved to `localStorage` under `stop_snooping_tier` and `stop_snooping_tech`.
- **URL Parameters**: Syncs with browser history via `?tier=4&tech=1` for shareable links.

---

## ☁️ Cloudflare Pages & Wrangler Deployment

### Manual Deployment via Script
```bash
./deploy.sh
```
This executes:
1. `hugo --minify`
2. `npx wrangler pages deploy public --project-name=stopsnooping`

### Cloudflare Pages Git Integration Settings
If connecting via the Cloudflare Pages Dashboard / Git integration:
- **Framework Preset**: `Hugo`
- **Build Command**: `hugo --minify`
- **Build Output Directory**: `public`
- **Environment Variable**: `HUGO_VERSION = 0.165.0`
