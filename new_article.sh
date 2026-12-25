#!/usr/bin/env bash
set -e

# Stop Snooping - New Article Wizard
echo "=================================================="
echo "Stop Snooping: New Article Wizard"
echo "=================================================="

# 1. Prompt for Article Title
read -rp "Enter Article Title (e.g., Password Security 101): " TITLE
if [ -z "$TITLE" ]; then
    echo "Error: Title cannot be empty."
    exit 1
fi

# 2. Derive Slug / Filename
DEFAULT_SLUG=$(echo "$TITLE" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g' | sed -E 's/^-+|-+$//g')
read -rp "Enter URL Slug / Filename [${DEFAULT_SLUG}]: " SLUG
SLUG="${SLUG:-$DEFAULT_SLUG}"

FILE_PATH="content/articles/${SLUG}.md"

if [ -f "$FILE_PATH" ]; then
    echo "Error: File already exists at $FILE_PATH"
    exit 1
fi

# 3. Prompt for Summary
read -rp "Enter a concise 1-2 sentence summary: " SUMMARY

# 4. Prompt for Category
echo ""
echo "Select Category:"
echo "  1) email"
echo "  2) privacy"
echo "  3) security"
echo "  4) auth"
echo "  5) custom"
read -rp "Choice [1-5]: " CAT_CHOICE

case "$CAT_CHOICE" in
    1) CATEGORY="email" ;;
    2) CATEGORY="privacy" ;;
    3) CATEGORY="security" ;;
    4) CATEGORY="auth" ;;
    5) read -rp "Enter custom category tag: " CATEGORY ;;
    *) CATEGORY="privacy" ;;
esac

CURRENT_DATE=$(date +"%Y-%m-%d")

# 5. Generate Scaffolding with 4-Tier Blueprint
cat <<EOF > "$FILE_PATH"
---
title: "${TITLE}"
date: ${CURRENT_DATE}
lastmod: ${CURRENT_DATE}
summary: "${SUMMARY}"
categories: ["${CATEGORY}"]
draft: true
---

Brief introduction explaining why this topic matters and what risks users face in the real world.

{{< diagram src="${SLUG}-hero.svg" caption="Visual overview of the topic across our 4 tiers." >}}

*Use the reading controls above to filter by your privacy tier or toggle technical details.*

---

{{< tier num="1" tag="Tier 1: Exposed" >}}
### Current Default / Bad Practice

Explanation of what most people do by default and why it fails.

- **Why it fails**: Zero blast radius protection.
- **Verdict**: **Not Recommended**.

{{< tech >}}
**Attack Vector Details**:
Technical explanation of how adversaries or scrapers exploit this flaw.
{{< /tech >}}
{{< /tier >}}

---

{{< tier num="2" tag="Tier 2: Basic" >}}
### Low-Friction Fixes

Explanation of basic mitigations, built-in features, and their limitations.

- **Trade-offs**: Works in simple scenarios, but lacks independent sovereignty.
- **Verdict**: Better than nothing, but easily bypassed.
{{< /tier >}}

---

{{< tier num="3" tag="Tier 3: Advanced" >}}
### The Recommended Standard

Explanation of the sweet spot combining strong security and everyday convenience.

**How to implement:**
1. Step one...
2. Step two...
3. Step three...

{{< tech >}}
#### Technical Specifications & Setup Details:
Detailed protocols, configuration tables, or CLI commands.
{{< /tech >}}

**Verdict**: The recommended standard for 95% of users.
{{< /tier >}}

---

{{< tier num="4" tag="Tier 4: Secure" >}}
### Zero-Knowledge & Cryptographic Isolation

Maximum defense implementation for privacy maximalists and high-threat environments.

- **Key principles**: End-to-end encryption, local key derivation, zero third-party trust.

{{< tech >}}
#### Advanced Cryptographic / System Architecture:
Deep dive into threat modeling, encryption algorithms, and air-gapped workflows.
{{< /tech >}}

**Verdict**: Maximum privacy.
{{< /tier >}}

---

### Action Checklist

1. **Step 1**: Quick action item...
2. **Step 2**: Recommended tool...

---

*See our [Tools & Recommended Providers Directory](/tools/) for vetted tools across all privacy tiers.*
EOF

echo ""
echo "=================================================="
echo "Article successfully created!"
echo "File: $FILE_PATH"
echo "=================================================="
echo "Start editing your article, then run ./dev.sh to preview it live at http://localhost:1313/"
