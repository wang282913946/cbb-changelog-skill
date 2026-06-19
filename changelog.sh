#!/bin/bash
# CHANGELOG Generator — bash wrapper
# Usage: bash changelog.sh [--output CHANGELOG.md] [--since-tag TAG]

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PYTHON="${PYTHON:-python3}"

$PYTHON "$SCRIPT_DIR/changelog_skill.py" "$@"
