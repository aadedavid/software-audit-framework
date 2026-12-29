#!/usr/bin/env bash
# init-saf.sh — Initialize SAF structure in any project
#
# Usage, from a clone of the SAF repo:
#   bash bootstrap/init-saf.sh /path/to/your/project

set -euo pipefail

PROJETO_DIR="${1:-$(pwd)}"
TARGET="$PROJETO_DIR/docs/auditorias"

# Templates and docs come from the clone this script lives in.
SOURCE="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")/.." && pwd)"
if [ ! -d "$SOURCE/templates" ] || [ ! -f "$SOURCE/docs/00-meta-framework.md" ]; then
  echo "! SAF templates not found at $SOURCE. Clone the repo and run the script from the clone:"
  echo "  git clone https://github.com/aadedavid/software-audit-framework.git"
  exit 1
fi

if [ -d "$TARGET" ]; then
  echo "! SAF already exists at $TARGET. Aborting to avoid overwrite."
  echo "  To update templates: diff -r <saf-repo>/templates/ $TARGET/templates/"
  exit 1
fi

echo "> Creating SAF structure at $TARGET..."
mkdir -p "$TARGET"/{templates,consolidado,adrs,historico,resultados}

cp "$SOURCE"/docs/0*.md "$TARGET/"
cp -r "$SOURCE/templates/"* "$TARGET/templates/"
touch "$TARGET/historico/metrics.jsonl"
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
