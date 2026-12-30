#!/usr/bin/env sh
# Thin wrapper. The real build is scripts/build.py (works on Windows, macOS, Linux).
cd "$(dirname "$0")/.." && exec python3 scripts/build.py "$@"
