#!/usr/bin/env bash
set -e

# Stop Snooping - Cloudflare Pages Deployment Script
# Usage: ./deploy.sh [--sync-github] [commit message]
echo "=================================================="
echo "Stop Snooping: Building & Deploying"
echo "=================================================="

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

SYNC_GITHUB=false
if [ "${1:-}" = "--sync-github" ]; then
    SYNC_GITHUB=true
    shift
fi
COMMIT_MSG="${1:-Site update $(date +'%Y-%m-%d %H:%M:%S')}"

# 1. Check Prerequisites
if ! command -v hugo &> /dev/null; then
    echo "Error: Hugo is not installed or not in PATH."
    echo "Install it with: brew install hugo"
    exit 1
fi

# 2. Build & Verify Site
echo ""
echo "Step 1: Compiling tools directory, verifying links, and building site..."
./build.sh

if [ ! -d "public" ]; then
    echo "Error: 'public/' build directory was not generated."
    exit 1
fi

# 3. Standalone Git Repo Handling (only when apps/stopsnooping itself is a git root)
if [ -d ".git" ]; then
    if [ -n "$(git status --porcelain)" ]; then
        echo ""
        echo "Step 2: Saving uncommitted changes to local standalone Git repo..."
        git add -A
        git commit -m "$COMMIT_MSG"
        echo "Committed: $COMMIT_MSG"
    fi
    if git remote | grep -q "^origin$"; then
        echo "Pushing latest commits to origin main..."
        git push origin main || echo "Notice: Git push failed, continuing deployment."
    fi
fi

# 4. Deploy via Wrangler to Cloudflare Pages
echo ""
echo "Step 3: Deploying to Cloudflare Pages via Wrangler..."
if command -v wrangler &> /dev/null; then
    wrangler pages deploy public --project-name=stopsnooping --commit-dirty=true
elif command -v npx &> /dev/null; then
    npx wrangler pages deploy public --project-name=stopsnooping --commit-dirty=true
else
    echo "Error: Neither 'wrangler' nor 'npx' found in PATH."
    echo "Please install Node.js / Wrangler to deploy."
    exit 1
fi

# 5. Optional clean mirror to public GitHub repo (StopSnoopingOrg/stopsnooping)
if [ "$SYNC_GITHUB" = true ]; then
    echo ""
    echo "Step 4: Syncing clean source snapshot to github.com/StopSnoopingOrg/stopsnooping..."
    TMP_GH="$(mktemp -d)"
    trap 'rm -rf "$TMP_GH"' EXIT
    gh repo clone StopSnoopingOrg/stopsnooping "$TMP_GH" -- --depth 1
    rsync -a --delete \
      --exclude '.git' \
      --exclude 'public' \
      --exclude 'resources' \
      --exclude 'node_modules' \
      --exclude '.wrangler' \
      --exclude '.hugo_build.lock' \
      --exclude 'data/tools.db' \
      --exclude '.DS_Store' \
      "$SCRIPT_DIR/" "$TMP_GH/"
    (
      cd "$TMP_GH"
      if [ -n "$(git status --porcelain)" ]; then
          git add -A
          git commit -m "$COMMIT_MSG"
          git push origin main
          echo "Synced to GitHub: StopSnoopingOrg/stopsnooping"
      else
          echo "GitHub mirror already up to date."
      fi
    )
fi

echo ""
echo "=================================================="
echo "Deployment Successful!"
echo "Live at: https://stopsnooping.org / https://stopsnooping.com"
echo "=================================================="
