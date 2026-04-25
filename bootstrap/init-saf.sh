#!/usr/bin/env bash
# init-saf.sh — Initialize SAF structure in any project
#
# Usage: curl -fsSL https://raw.githubusercontent.com/aadedavid/software-audit-framework/main/bootstrap/init-saf.sh | bash
# Or: bash init-saf.sh (if cloned locally)

set -euo pipefail

PROJETO_DIR="${1:-$(pwd)}"
TARGET="$PROJETO_DIR/docs/audits"

if [ -d "$TARGET" ]; then
  echo "! SAF already exists at $TARGET. Aborting to avoid overwrite."
  echo "  To update templates: diff -r <saf-repo>/templates/ $TARGET/templates/"
  exit 1
fi

echo "> Creating SAF structure at $TARGET..."
mkdir -p "$TARGET"/{templates,consolidated,adrs,history,results}

# Detect template source
if [ -d "$HOME/.claude/skills/saf-templates" ]; then
  SOURCE="$HOME/.claude/skills/saf-templates"
  echo "> Using templates from Claude Code at $SOURCE"
elif [ -d "$(dirname "$0")/.." ]; then
  SOURCE="$(cd "$(dirname "$0")/.." && pwd)"
  echo "> Using local templates at $SOURCE"
else
  echo "! Templates not found. Install Claude Code or clone the SAF repo."
  exit 1
fi

cp "$SOURCE"/*.md "$TARGET/"
cp -r "$SOURCE/templates/"* "$TARGET/templates/"
touch "$TARGET/history/metrics.jsonl"
cat > "$TARGET/adrs/README.md" <<'MDEOF'
# Architecture Decision Records

Chronological log of significant architectural decisions.
Format: ADR-NNN-title.md

See https://adr.github.io for the standard format.

Useful tools: https://github.com/npryce/adr-tools
MDEOF

echo
echo "OK: SAF initialized at $TARGET"
echo
echo "Next steps:"
echo "  1. Read $TARGET/00-meta-framework.md"
echo "  2. Follow $TARGET/01-onboarding.md"
echo "  3. Run /sw-quality-assessment in Claude Code (or run manually)"
