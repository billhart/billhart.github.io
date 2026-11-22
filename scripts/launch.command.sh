#!/bin/bash
# Finder's environment may omit Homebrew paths.
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
cd -- "$SCRIPT_DIR/.." || exit 1
if ! command -v node >/dev/null 2>&1; then
  echo 'Node.js is missing. Install Node 22.17 or newer, then try again.'
  read -r -p 'Press Return to close.'
  exit 1
fi
node scripts/site-tools.mjs "$@"
result=$?
if [[ -t 0 ]]; then
  echo
  read -r -p 'Press Return to close this window.'
fi
exit "$result"
