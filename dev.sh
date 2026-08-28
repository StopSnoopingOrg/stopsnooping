#!/usr/bin/env bash
set -e

# Stop Snooping - Local Development Server Script
echo "=================================================="
echo "⚡ Starting Stop Snooping Local Development Server"
echo "=================================================="
echo ""
echo "🌐 Local preview URL: http://localhost:1313/"
echo "💡 Press Ctrl+C to stop the server"
echo ""

hugo server -D --disableFastRender
