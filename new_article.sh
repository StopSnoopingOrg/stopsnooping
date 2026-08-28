#!/usr/bin/env bash
set -e

# Stop Snooping - Interactive Article Creation Wizard
echo "=================================================="
echo "✍️  Stop Snooping: New Article Wizard"
echo "=================================================="
echo ""

# 1. Prompt for Title
read -r -p "Enter Article Title (e.g. Password Managers & Passkeys): " TITLE
if [ -z "$TITLE" ]; then
    echo "❌ Error: Title cannot be empty."
    exit 1
fi

# 2. Derive Slug from Title
DEFAULT_SLUG=$(echo "$TITLE" | tr '[:upper:]' '[:lower:]' | sed -E 's/[^a-z0-9]+/-/g' | sed -E 's/^-+|-+$//g')
read -r -p "Enter Filename Slug [default: $DEFAULT_SLUG]: " CUSTOM_SLUG
SLUG="${CUSTOM_SLUG:-$DEFAULT_SLUG}"

FILE_PATH="content/articles/${SLUG}.md"

# Check if file already exists
if [ -f "$FILE_PATH" ]; then
    echo "❌ Error: File already exists at $FILE_PATH"
    exit 1
fi

# 3. Prompt for Category
echo ""
echo "Select Category:"
echo "  1) email"
echo "  2) auth (Passwords, 2FA, Passkeys)"
echo "  3) browsing (Browser hardening, DNS)"
echo "  4) devices (OS, Mobile, Hardware)"
echo "  5) storage (Cloud, Backups, Encryption)"
read -r -p "Choose category [1-5, default: 2]: " CAT_CHOICE

case $CAT_CHOICE in
    1) CATEGORY="email" ;;
    2|"") CATEGORY="auth" ;;
    3) CATEGORY="browsing" ;;
    4) CATEGORY="devices" ;;
    5) CATEGORY="storage" ;;
    *) CATEGORY="general" ;;
esac

# 4. Prompt for Summary
echo ""
read -r -p "Enter Brief Summary (1-2 sentences): " SUMMARY
if [ -z "$SUMMARY" ]; then
    SUMMARY="A comprehensive 4-tier privacy guide for ${TITLE}."
fi

# 5. Current Date
CURRENT_DATE=$(date +"%Y-%m-%d")

# 6. Generate the Markdown File with 4-Tier & Tech Shortcode Boilerplate
cat <<EOF > "$FILE_PATH"
---
title: "${TITLE}"
date: ${CURRENT_DATE}
summary: "${SUMMARY}"
categories: ["${CATEGORY}"]
---

Brief introduction explaining why this topic matters and what risks users face in the real world.

*Use the reading controls above to filter by your privacy tier or toggle technical details.*

---

{{< tier num="1" tag="Tier 1: Exposed (Don't Do This)" >}}
### Current Default / Bad Practice

Explanation of what most people do by default and why it fails.

- **Why it fails**: Zero blast radius protection.
- **Verdict**: 🔴 **Not Recommended**.

{{< tech >}}
**Attack Vector Details**:
Technical explanation of how adversaries or scrapers exploit this flaw.
{{< /tech >}}
{{< /tier >}}

---

{{< tier num="2" tag="Tier 2: Better Than Nothing (Masked)" >}}
### Low-Friction Fixes

Explanation of basic mitigations, built-in features, and their limitations.

- **Trade-offs**: Works in simple scenarios, but lacks independent sovereignty.
- **Verdict**: 🟡 Better than nothing, but easily bypassed.
{{< /tier >}}

---

{{< tier num="3" tag="Tier 3: Privacy with Convenience (Recommended)" >}}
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

**Verdict**: 🟢 The recommended standard for 95% of users.
{{< /tier >}}

---

{{< tier num="4" tag="Tier 4: Maximum Privacy (Sovereign / Hardened)" >}}
### Zero-Knowledge & Cryptographic Isolation

Maximum defense implementation for privacy maximalists and high-threat environments.

- **Key principles**: End-to-end encryption, local key derivation, zero third-party trust.

{{< tech >}}
#### Advanced Cryptographic / System Architecture:
Deep dive into threat modeling, encryption algorithms, and air-gapped workflows.
{{< /tech >}}

**Verdict**: 🟣 Maximum defense.
{{< /tier >}}

---

### Action Checklist

1. **Step 1**: Quick action item...
2. **Step 2**: Recommended tool...

---

*Transparency Note: Some links in this guide are affiliate links that help support Stop Snooping at zero additional cost to you.*
EOF

echo ""
echo "=================================================="
echo "✅ Article successfully created!"
echo "📄 File: $FILE_PATH"
echo ""
echo "👉 Start editing your article, then run ./dev.sh to preview it live at http://localhost:1313/"
echo "=================================================="
