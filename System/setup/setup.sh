#!/usr/bin/env bash
# One-time setup for a laptop. Safe to run again.
#
# Creates the local customer-data store (POS_DATA), points git at the
# customer-data guard, and runs the doctor. It never downloads anyone else's
# data: each person fills their own store from their own tools, and none of it
# ever enters the repo.
#
# Usage, from the repo root:  bash System/setup/setup.sh
set -uo pipefail

REPO="$(cd "$(dirname "$0")/../.." && pwd)"
CONFIG="$REPO/pos.config.json"

# Read one value from pos.config.json. Prints nothing when jq, the file, or the
# key is missing, so every caller falls back to its default.
cfg() {
  command -v jq >/dev/null 2>&1 && [ -f "$CONFIG" ] || return 0
  jq -r "$1 // empty" "$CONFIG" 2>/dev/null || true
}

# Where the store lives: POS_DATA if set, then data_store in the config, then ~/POS-Data.
CONFIGURED="$(cfg '.data_store')"
CONFIGURED="${CONFIGURED/#\~/$HOME}"
POS_DATA="${POS_DATA:-${CONFIGURED:-$HOME/POS-Data}}"

echo "Setting up the local customer-data store at $POS_DATA"
for d in corpora crm accounts; do
  mkdir -p "$POS_DATA/$d"
done
[ -f "$POS_DATA/README.md" ] || cp "$REPO/System/setup/pos-data-README.md" "$POS_DATA/README.md"
chmod 700 "$POS_DATA"

# One corpora/ folder per call-recording tool listed in transcript_sources.
for s in $(cfg '.transcript_sources[]?'); do
  mkdir -p "$POS_DATA/corpora/$s"
done

# POS_DATA in the shell profile, so every script and the guard can find the store.
case "${SHELL##*/}" in
  bash) PROFILE="$HOME/.bash_profile" ;;
  *)    PROFILE="$HOME/.zshrc" ;;
esac
if ! grep -q 'export POS_DATA=' "$PROFILE" 2>/dev/null; then
  printf '\n# Product Operating System: local customer-data store, never in the repo\nexport POS_DATA="%s"\n' "$POS_DATA" >> "$PROFILE"
  echo "Added POS_DATA to $PROFILE (open a new terminal to pick it up)"
fi

# The customer-data guard.
chmod +x "$REPO/.githooks/pre-commit" 2>/dev/null || true
git -C "$REPO" config core.hooksPath .githooks
echo "Customer-data guard is on for this repo"

echo
POS_DATA="$POS_DATA" bash "$REPO/System/setup/doctor.sh"
