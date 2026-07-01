#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
HERMES_HOME="${HERMES_HOME:-$HOME/.hermes}"
FORCE=0

if [[ "${1:-}" == "--force" ]]; then
  FORCE=1
fi

mkdir -p "$HERMES_HOME/skills/productivity"
cp -R "$ROOT"/skills/productivity/hermes-chief-* "$HERMES_HOME/skills/productivity/"

echo "Installed HermesChief skills to $HERMES_HOME/skills/productivity"

WORKSPACE_TARGET="$HERMES_HOME/workspace/chief-of-staff"
if [[ -e "$WORKSPACE_TARGET" && "$FORCE" != "1" ]]; then
  echo "Workspace already exists: $WORKSPACE_TARGET"
  echo "Leaving it untouched. Re-run with --force to overwrite from templates."
else
  mkdir -p "$HERMES_HOME/workspace"
  rm -rf "$WORKSPACE_TARGET"
  cp -R "$ROOT/templates/workspace/chief-of-staff" "$WORKSPACE_TARGET"
  echo "Installed workspace template to $WORKSPACE_TARGET"
fi

echo
echo "Next steps:"
echo "1. Customize $WORKSPACE_TARGET/tools.md"
echo "2. Customize $WORKSPACE_TARGET/priority-map.md"
echo "3. Create cron jobs from $ROOT/cron/jobs.template.json"
echo "4. Restart Hermes or run /reload-skills if your surface supports it"
