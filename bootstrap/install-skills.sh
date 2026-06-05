#!/usr/bin/env bash
# install-skills.sh - SAF Claude Code skill installer
#
# Usage:
#   bash bootstrap/install-skills.sh           # install, skip existing
#   bash bootstrap/install-skills.sh --force   # install, overwrite existing
#
# Installs the 10 SAF skills to ~/.claude/skills/

set -euo pipefail

REPO_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
SKILLS_SRC="${REPO_ROOT}/skills"
SKILLS_DST="${HOME}/.claude/skills"
FORCE=0

# ---------------------------------------------------------------------------
# Argument parsing
# ---------------------------------------------------------------------------

for arg in "$@"; do
  case $arg in
    --force)
      FORCE=1
      ;;
    -h|--help)
      echo "Usage: $0 [--force]"
      echo ""
      echo "Options:"
      echo "  --force   Overwrite skills that are already installed"
      echo "  -h, --help  Show this help message"
      exit 0
      ;;
    *)
      echo "Error: Unknown argument: $arg"
      echo "Run '$0 --help' for usage."
      exit 1
      ;;
  esac
done

# ---------------------------------------------------------------------------
# Validation
# ---------------------------------------------------------------------------

if [ ! -d "$SKILLS_SRC" ]; then
  echo "Error: skills/ folder not found at $SKILLS_SRC"
  echo "Are you running this from a clean clone of the SAF repo?"
  echo "Expected layout: software-audit-framework/skills/<skill-name>/SKILL.md"
  exit 1
fi

if [ ! -d "${HOME}/.claude" ]; then
  echo "Error: ~/.claude/ does not exist."
  echo "Install Claude Code first: https://docs.claude.com/en/docs/claude-code/overview"
  echo "After installing Claude Code, re-run this script."
  exit 1
fi

mkdir -p "$SKILLS_DST"

# ---------------------------------------------------------------------------
# Install loop
# ---------------------------------------------------------------------------

installed=0
skipped=0
errors=0

echo "Installing SAF skills from: $SKILLS_SRC"
echo "Destination: $SKILLS_DST"
echo ""

for skill_dir in "$SKILLS_SRC"/*/; do
  # Skip if the glob matched nothing (empty skills/ folder)
  [ -d "$skill_dir" ] || continue

  skill_name="$(basename "$skill_dir")"
  dest="${SKILLS_DST}/${skill_name}"

  if [ -d "$dest" ] && [ "$FORCE" -eq 0 ]; then
    echo "  [SKIP]    $skill_name (already installed; use --force to overwrite)"
    skipped=$((skipped + 1))
    continue
  fi

  if cp -r "$skill_dir" "$dest" 2>/dev/null; then
    if [ -d "$dest" ] && [ "$FORCE" -eq 1 ]; then
      echo "  [UPDATED] $skill_name"
    else
      echo "  [OK]      $skill_name"
    fi
    installed=$((installed + 1))
  else
    echo "  [ERROR]   $skill_name - failed to copy (check permissions on $SKILLS_DST)"
    errors=$((errors + 1))
  fi
done

# ---------------------------------------------------------------------------
# Summary
# ---------------------------------------------------------------------------

echo ""
echo "Installation complete."
echo "  $installed skills installed"
echo "  $skipped skills skipped (already present; use --force to overwrite)"
echo "  $errors errors"

if [ "$errors" -gt 0 ]; then
  echo ""
  echo "Some skills failed to install. Check that you have write permission to:"
  echo "  $SKILLS_DST"
  exit 1
fi

echo ""
echo "Next steps:"
echo "  1. Initialize SAF in your target project:"
echo "     bash ${REPO_ROOT}/bootstrap/init-saf.sh /path/to/your/project"
echo "  2. In Claude Code, invoke the master orchestrator:"
echo "     /sw-quality-assessment"
echo "  3. Or invoke a specific audit:"
echo "     /audit-quality, /audit-security, /audit-traceability, etc."
