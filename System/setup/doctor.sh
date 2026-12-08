#!/usr/bin/env bash
# Checks everything the repo needs on this laptop and prints the fix for
# anything missing. Changes nothing. Usage: bash System/setup/doctor.sh
set -uo pipefail

REPO="$(cd "$(dirname "$0")/../.." && pwd)"
CONFIG="$REPO/pos.config.json"
FAIL=0
PENDING=""
ok()   { printf '  ok    %s\n' "$1"; }
miss() { printf '  FIX   %s\n        %s\n' "$1" "$2"; FAIL=1; }
opt()  { printf '  --    %s\n        %s\n' "$1" "$2"; }
has()  { command -v "$1" >/dev/null 2>&1; }

# Read one value from pos.config.json; prints nothing when anything is missing.
cfg() {
  has jq && [ -f "$CONFIG" ] || return 0
  jq -r "$1 // empty" "$CONFIG" 2>/dev/null || true
}

CONFIGURED="$(cfg '.data_store')"
CONFIGURED="${CONFIGURED/#\~/$HOME}"
POS_DATA="${POS_DATA:-${CONFIGURED:-$HOME/POS-Data}}"

echo "Tools"
has git     && ok "git"     || miss "git missing" "install git (macOS: xcode-select --install)"
has python3 && ok "python3" || miss "python3 missing" "install Python 3 (macOS: xcode-select --install)"
has jq      && ok "jq"      || miss "jq missing" "install jq (macOS: brew install jq; Linux: your package manager)"
# The GitHub CLI is needed only at setup step 9, which puts the repo on a
# private GitHub repo. Nothing before that step uses it, so it never blocks.
if has gh; then
  gh auth status >/dev/null 2>&1 && ok "GitHub CLI signed in" \
    || opt "GitHub CLI not signed in (needed at setup step 9)" "at step 9, type  ! gh auth login  in the Claude Code prompt; it asks questions and opens a browser, so you run it yourself"
else
  opt "GitHub CLI not installed (needed at setup step 9)" "before step 9, install gh (https://cli.github.com; macOS: brew install gh)"
fi
has claude  && ok "Claude Code" || miss "Claude Code missing" "install it from https://claude.com/claude-code"

echo
echo "This repo"
if [ ! -f "$CONFIG" ]; then
  miss "no pos.config.json at the repo root" "create it at the repo root with the keys the README lists, filling in owner and company"
elif has jq; then
  jq empty "$CONFIG" >/dev/null 2>&1 && ok "pos.config.json is valid JSON" \
    || miss "pos.config.json is not valid JSON" "run: jq . pos.config.json   to see where it breaks"
elif has python3; then
  python3 -m json.tool "$CONFIG" >/dev/null 2>&1 && ok "pos.config.json is valid JSON" \
    || miss "pos.config.json is not valid JSON" "run: python3 -m json.tool pos.config.json   to see where it breaks"
fi
# Commits need a name and email. Setup step 2 sets them for this repo only.
if [ -n "$(git -C "$REPO" config user.name)" ] && [ -n "$(git -C "$REPO" config user.email)" ]; then
  ok "git knows who you are ($(git -C "$REPO" config user.name))"
else
  miss "git has no name or email for your commits" \
       "run /pos:setup 2, or from the repo root: git config user.name \"Your Name\" && git config user.email \"you@example.com\""
fi
[ "$(git -C "$REPO" config core.hooksPath)" = ".githooks" ] && ok "customer-data guard is on" \
  || miss "customer-data guard is off" "run: bash System/setup/setup.sh"
[ -x "$REPO/.githooks/pre-commit" ] && ok "guard script is executable" \
  || miss "guard script is not executable" "run: chmod +x .githooks/pre-commit"
[ -n "$(cfg '.company.internal_email_domains[0]?')" ] && ok "internal email domains set" \
  || opt "no internal email domains in pos.config.json" "add company.internal_email_domains, or the guard treats your colleagues' addresses as external"
[ -d "$POS_DATA" ] && ok "local data store at $POS_DATA" \
  || miss "no local data store" "run: bash System/setup/setup.sh"

# origin must be the owner's own repo, never the public starter this was cloned
# from. The starter is named after the plugin marketplace repo in
# .claude/settings.json, without its -kernel suffix.
STARTER=""
if has jq && [ -f "$REPO/.claude/settings.json" ]; then
  KERNEL="$(jq -r '.extraKnownMarketplaces[]?.source.repo // empty' "$REPO/.claude/settings.json" 2>/dev/null | head -n1)"
  case "$KERNEL" in *-kernel) STARTER="${KERNEL%-kernel}" ;; esac
fi
ORIGIN="$(git -C "$REPO" remote get-url origin 2>/dev/null || true)"
# Setup records a deferred step 9 as skipped in .pos/setup-state.json.
STATE="$REPO/.pos/setup-state.json"
REPO_DEFERRED=""
if [ -f "$STATE" ] && has jq; then
  [ "$(jq -r '.steps["9-repo"].status // empty' "$STATE" 2>/dev/null)" = "skipped" ] && REPO_DEFERRED=1
elif [ -f "$STATE" ] && has python3; then
  [ "$(python3 -c 'import json,sys; print(json.load(open(sys.argv[1])).get("steps",{}).get("9-repo",{}).get("status",""))' "$STATE" 2>/dev/null)" = "skipped" ] && REPO_DEFERRED=1
fi
if [ -z "$ORIGIN" ] && [ -n "$REPO_DEFERRED" ]; then
  printf '  TODO  %s\n        %s\n' "setup step 9 was put off, so this repo lives only on this laptop" \
    "run /pos:setup 9 to put it on a private GitHub repo"
  PENDING=1
elif [ -z "$ORIGIN" ]; then
  opt "no origin remote, so this repo lives only on this laptop" "run /pos:setup 9 to create a private GitHub repo"
elif [ -n "$STARTER" ] && printf '%s' "$ORIGIN" | grep -qiE "github\.com[:/]$STARTER(\.git)?/?$"; then
  miss "origin is the public starter ($STARTER), and Context/ holds internal strategy" \
       "run /pos:setup 9, or: git remote rename origin upstream && gh repo create <name> --private --source . --remote origin --push"
else
  ok "origin is not the public starter ($ORIGIN)"
fi

echo
echo "Customer names for the guard (optional until you hold customer data)"
[ -s "$POS_DATA/crm/account-names.txt" ] && ok "customer name list at $POS_DATA/crm/account-names.txt" \
  || opt "no customer name list, so the guard cannot check for account names" \
         "export a CSV of customer or account names from your CRM, support desk, or order system, then run: python3 System/setup/build-account-names.py --csv <file> --column \"<name column>\" (or run /pos:setup 5)"

SOURCES="$(cfg '.transcript_sources[]?')"
if [ -n "$SOURCES" ]; then
  echo
  echo "Call recording (optional, listed in transcript_sources)"
  for s in $SOURCES; do
    [ -d "$POS_DATA/corpora/$s" ] && ok "$s transcripts folder at $POS_DATA/corpora/$s" \
      || opt "no $s transcripts folder" "run: bash System/setup/setup.sh"
    if cfg '.modules[]? | if type == "object" then .name else . end' | grep -qx 'call-sync'; then
      ok "call-sync module is enabled for $s"
    else
      opt "$s sync is not enabled" "run /pos:add-module call-sync, which checks its needs and says how to store the credential"
    fi
  done
fi

# The work board runs only on a Mac with the Claude desktop app.
if [ "$(uname)" = "Darwin" ]; then
  echo
  echo "Work board (optional)"
  if [ -f "$REPO/System/work-board/install.sh" ]; then
    curl -fsS -m 3 http://127.0.0.1:8795/health >/dev/null 2>&1 && ok "work board answers at http://127.0.0.1:8795" \
      || opt "work board isn't running" "run /pos:work-board to start it
        if it's installed and stopped, run /pos:work-board-diagnose"
  else
    opt "work board isn't installed" "run /pos:add-module work-board for a page of what each Claude session is waiting on you for"
  fi
fi

echo
if [ "$FAIL" != 0 ]; then
  echo "Fix the items marked FIX, then run this again."
elif [ -n "${PENDING:-}" ]; then
  echo "Ready, with setup still to finish: see the items marked TODO."
else
  echo "Ready."
fi
exit "$FAIL"
