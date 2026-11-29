#!/usr/bin/env bash
# Validate, commit and push Happening Now Local, then switch gh back.
# Usage: scripts/publish.sh "Commit message"
# Why: the Nov 20/22 refresh edits never went live because gh's active account
# was a different account, so `git push` got a 403 and the run stopped with a dirty tree.
set -euo pipefail
cd "$(dirname "$0")/.."
msg="${1:?commit message required}"
python3 scripts/validate.py --fix
git add -A data scripts *.md *.js *.css *.html sw.js 2>/dev/null || true
git diff --cached --quiet || git commit -q -m "$msg"
prev="$(gh auth status --active 2>/dev/null | sed -n 's/.*account \([^ ]*\).*/\1/p' | head -1)"
restore(){ [ -n "$prev" ] && gh auth switch -h github.com -u "$prev" >/dev/null 2>&1 || true; }
trap restore EXIT
gh auth switch -h github.com -u HappeningNowLocal >/dev/null
git pull --rebase -q origin main
git push -q origin main
echo "Pushed $(git rev-parse --short HEAD); gh switched back to ${prev:-<none>}"
