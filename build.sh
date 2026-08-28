#!/usr/bin/env bash
set -e

# Stop Snooping - Hugo Build Script
echo "=================================================="
echo "Building Stop Snooping..."
echo "=================================================="

hugo --minify

echo ""
echo "Build completed successfully. Output generated in public/"
