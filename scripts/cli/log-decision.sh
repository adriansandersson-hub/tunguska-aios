#!/usr/bin/env bash
# Prepend a new entry to decisions/log.md.
# Usage: ./log-decision.sh
# The script prompts for decision title, reasoning, and outcome interactively.

REPO_ROOT="$(git -C "$(dirname "$0")" rev-parse --show-toplevel 2>/dev/null)"

if [ -z "$REPO_ROOT" ]; then
    echo "Error: not inside the tunguska-aios git repo." >&2
    exit 1
fi

LOG_FILE="$REPO_ROOT/decisions/log.md"
TODAY=$(date +%Y-%m-%d)

echo ""
echo "====================================================="
echo "  TUNGUSKA SIGNAL — Log a Decision"
echo "====================================================="
echo ""

read -r -p "Decision title (short): " TITLE
read -r -p "Why this decision was made: " WHY
read -r -p "What it includes or changes: " WHAT

if [ -z "$TITLE" ] || [ -z "$WHY" ]; then
    echo "Error: title and reasoning are required." >&2
    exit 1
fi

ENTRY="## $TODAY — $TITLE

**Decision:** $TITLE

**Why:** $WHY

**What it includes:** $WHAT

---

"

HEADER=$(head -4 "$LOG_FILE")
REST=$(tail -n +5 "$LOG_FILE")

{
    echo "$HEADER"
    echo ""
    printf '%s' "$ENTRY"
    echo "$REST"
} > "$LOG_FILE.tmp" && mv "$LOG_FILE.tmp" "$LOG_FILE"

echo ""
echo "Decision logged to decisions/log.md"
echo ""
