#!/usr/bin/env bash
set -e

# Stop Snooping - Static Build Validator Script
echo "=================================================="
echo "🔨 Building Stop Snooping..."
echo "=================================================="

hugo --minify

echo ""
echo "✅ Build completed successfully! Output generated in public/"
