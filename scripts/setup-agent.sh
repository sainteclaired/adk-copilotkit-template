#!/bin/bash
set -euo pipefail

# Navigate to the Python project root (../app relative to this scripts/ folder)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR/../app"

uv sync