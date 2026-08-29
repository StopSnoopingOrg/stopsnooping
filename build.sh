#!/usr/bin/env bash
set -e

# Stop Snooping - Hugo Build Script
echo "=================================================="
echo "Building Stop Snooping..."
echo "=================================================="

# 1. Compile Tools Markdown from SQLite Database
if [ -f "scripts/generate_tools.py" ]; then
    echo "Step 1: Compiling tools directory from SQLite database..."
    python3 scripts/generate_tools.py
    echo ""
fi

# 2. Compile static site with Hugo
echo "Step 2: Building static site with Hugo..."
hugo --minify

echo ""
echo "Build completed successfully. Output generated in public/"

