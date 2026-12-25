#!/usr/bin/env bash
set -e

# Stop Snooping - Hugo Build Script
echo "=================================================="
echo "Building Stop Snooping..."
echo "=================================================="

# 1. Compile Tools Markdown from SQLite Database (auto-syncs from data/tools.sql)
if [ -f "scripts/generate_tools.py" ]; then
    echo "Step 1: Compiling tools directory from SQLite database..."
    python3 scripts/generate_tools.py
    echo ""
fi

# 2. Verify article anchor links & database invariants
if [ -f "scripts/tools_cli.py" ]; then
    echo "Step 2: Verifying tools database and article anchor links..."
    python3 scripts/tools_cli.py verify
    echo ""
fi

# 3. Compile static site with Hugo
echo "Step 3: Building static site with Hugo..."
hugo --minify

echo ""
echo "Build completed successfully. Output generated in public/"

