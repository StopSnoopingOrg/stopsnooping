#!/usr/bin/env bash
set -e

# Stop Snooping - One-Click Cloudflare Pages Deployment Script
echo "=================================================="
echo "🚀 Stop Snooping: Building & Deploying"
echo "=================================================="

# 1. Check Hugo
if ! command -v hugo &> /dev/null; then
    echo "❌ Error: Hugo is not installed or not in PATH."
    echo "   Install it with: brew install hugo"
    exit 1
fi

# 2. Build Site
echo ""
echo "📦 Step 1: Compiling static site with Hugo..."
hugo --minify

if [ ! -d "public" ]; then
    echo "❌ Error: 'public/' build directory was not generated."
    exit 1
fi

echo "✅ Build complete."

# 3. Deploy via Wrangler
echo ""
echo "☁️  Step 2: Deploying to Cloudflare Pages via Wrangler..."

if command -v npx &> /dev/null; then
    npx wrangler pages deploy public --project-name=stopsnooping "$@"
elif command -v wrangler &> /dev/null; then
    wrangler pages deploy public --project-name=stopsnooping "$@"
else
    echo "❌ Error: Neither 'npx' nor 'wrangler' found in PATH."
    echo "   Please install Node.js / Wrangler to deploy."
    exit 1
fi

echo ""
echo "=================================================="
echo "🎉 Deployment Successful!"
echo "   Live at: https://stopsnooping.com / https://stopsnooping.pages.dev"
echo "=================================================="
