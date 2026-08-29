#!/usr/bin/env bash
set -e

# Stop Snooping - Cloudflare Pages Deployment Script
echo "=================================================="
echo "Stop Snooping: Building & Deploying"
echo "=================================================="

# 1. Check Prerequisites
if ! command -v hugo &> /dev/null; then
    echo "Error: Hugo is not installed or not in PATH."
    echo "Install it with: brew install hugo"
    exit 1
fi

# 2. Compile Tools Markdown from SQLite Database
if [ -f "scripts/generate_tools.py" ]; then
    echo ""
    echo "Step 1: Compiling tools directory from SQLite database..."
    python3 scripts/generate_tools.py
fi

# 3. Automatically Commit & Push Any Uncommitted Changes to Git
COMMIT_MSG="$1"
if [ -d ".git" ]; then
    if [ -n "$(git status --porcelain)" ]; then
        echo ""
        echo "Step 2: Saving uncommitted changes to Git..."
        git add -A
        if [ -z "$COMMIT_MSG" ]; then
            COMMIT_MSG="Site update $(date +'%Y-%m-%d %H:%M:%S')"
        fi
        git commit -m "$COMMIT_MSG"
        echo "Committed: $COMMIT_MSG"
    else
        echo ""
        echo "Step 2: Git working tree clean (no uncommitted changes)."
    fi

    if git remote | grep -q "^origin$"; then
        echo "Pushing latest commits to GitHub (origin main)..."
        git push origin main || echo "Notice: Git push failed, continuing deployment."
    fi
fi

# 4. Build Site with Hugo
echo ""
echo "Step 3: Compiling static site with Hugo..."
hugo --minify

if [ ! -d "public" ]; then
    echo "Error: 'public/' build directory was not generated."
    exit 1
fi

echo "Build complete."

# 5. Deploy via Wrangler
echo ""
echo "Step 4: Deploying to Cloudflare Pages via Wrangler..."

if command -v npx &> /dev/null; then
    npx wrangler pages deploy public --project-name=stopsnooping --commit-dirty=true
elif command -v wrangler &> /dev/null; then
    wrangler pages deploy public --project-name=stopsnooping --commit-dirty=true
else
    echo "Error: Neither 'npx' nor 'wrangler' found in PATH."
    echo "Please install Node.js / Wrangler to deploy."
    exit 1
fi

echo ""
echo "=================================================="
echo "Deployment Successful!"
echo "Live at: https://stopsnooping.org / https://stopsnooping.com"
echo "=================================================="
