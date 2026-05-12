#!/usr/bin/env bash
# Print the session-start prompt with today's date injected.
# Copy the output and paste into Codex or any AI assistant to begin a session.

REPO_ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel 2>/dev/null)"

if [ -z "$REPO_ROOT" ]; then
    echo "Error: not inside the tunguska-aios git repo." >&2
    exit 1
fi

TODAY=$(date +%Y-%m-%d)

echo ""
echo "====================================================="
echo "  TUNGUSKA SIGNAL — Session Start  ($TODAY)"
echo "====================================================="
echo ""
cat "$REPO_ROOT/prompts/session-start.md"
echo ""
echo "====================================================="
echo "  Copy the prompt above into your AI session."
echo "  Add @ file references after pasting."
echo "====================================================="
echo ""
