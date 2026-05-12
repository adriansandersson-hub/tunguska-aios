#!/usr/bin/env bash
# Print current project status to terminal.
# Run from anywhere inside the tunguska-aios repo.

REPO_ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel 2>/dev/null)"

if [ -z "$REPO_ROOT" ]; then
    echo "Error: not inside the tunguska-aios git repo." >&2
    exit 1
fi

STATUS_FILE="$REPO_ROOT/context/current-status.md"

if [ ! -f "$STATUS_FILE" ]; then
    echo "Error: context/current-status.md not found." >&2
    exit 1
fi

echo ""
echo "====================================================="
echo "  TUNGUSKA SIGNAL — Project Status"
echo "====================================================="
echo ""
cat "$STATUS_FILE"
echo ""
echo "-----------------------------------------------------"
echo "  Last 3 decisions:"
echo "-----------------------------------------------------"
grep -m 3 "^## " "$REPO_ROOT/decisions/log.md" | sed 's/^## /  - /'
echo ""
