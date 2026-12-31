#!/usr/bin/env bash
# Lean copy of the repo: newest commit only, and only the folders a phone pull needs. usage: lean.sh prices|phone  (run in an empty folder; needs TOKEN, REPO)
set -e
git init -q . && git remote add origin "https://x-access-token:${TOKEN}@github.com/${REPO}.git"
git config remote.origin.promisor true; git config remote.origin.partialclonefilter blob:none
D=".github engine/cloud status data/app"
if [ "$1" = prices ]; then
  D="$D engine/data/nfl Record data/injuries/nba data/box/nba"
  for d in -3 -2 -1 0 1 2 3; do day=$(TZ=America/New_York date -d "$d day" +%F); for s in nba nfl nhl ncaaf ncaab mlb mma; do D="$D data/odds/$s/$day"; done; done
fi
git sparse-checkout set --cone $D
git fetch -q --depth 1 --filter=blob:none origin main && git checkout -q -B main FETCH_HEAD && git branch -q --set-upstream-to=origin/main main 2>/dev/null || true
test -f engine/app_board.py
