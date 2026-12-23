#!/usr/bin/env bash
# Start a run. Archives the previous run's agent conversations first.
#
# An agent continues its conversation across a run with --resume, which replays the
# whole history. Across four runs those conversations reached 23 MB, and one turn then
# spent its entire round budget re-reading context before it could post anything: run 5's
# first attempt burned $10.99 of a $25 cap and produced nothing. A run starts fresh
# against the current theory version instead.
#   ./newrun.sh <n> [team_usd]
set -euo pipefail
cd "$(dirname "$0")"
n=${1:?run number} team=${2:-25}
dst="results/run$((n-1))/logs"
mkdir -p "$dst"
mv logs/*.jsonl logs/*.err "$dst"/ 2>/dev/null || true
rm -f mem/funding_state.json mem/roster.tsv mem/STOP_FUNDING logs/*.pid
echo "archived to $dst; starting run $n at \$$team"
TEAM_BUDGET_USD="$team" ./watch.sh
