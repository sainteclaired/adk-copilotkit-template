#!/bin/bash
set -euo pipefail

# Navigate to the Python project root (../app relative to this scripts/ folder)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../app"

# Ensure dependencies are present (safe to re-run; uv is fast when already synced)
uv sync

# Run the agent entrypoint
uv run python agent/main.py
