#!/usr/bin/env bash
set -e

# Stop Snooping - Local Development Server
echo "=================================================="
echo "Starting Stop Snooping Local Development Server"
echo "=================================================="
echo ""
echo "Local preview URL: http://localhost:1313/"
echo "Press Ctrl+C to stop the server"
echo ""

if [ -f "scripts/generate_tools.py" ]; then
    python3 scripts/generate_tools.py
    echo ""
fi

hugo server -D --disableFastRender
