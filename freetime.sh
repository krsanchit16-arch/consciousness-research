#!/usr/bin/env bash
# Free time: a reward for agents behind a breakthrough the human accepted (fund.py reward).
# Forks the agent's own conversation, so it is the same agent with its memory of the work.
# No task, no scoring, nothing it does here affects funding. Spend is logged to logs/free/.
#   freetime.sh NAME USD
set -uo pipefail
cd "$(dirname "$0")"
name=$1 usd=$2
mkdir -p logs/free "free/$name"
sid=$(grep -o '"session_id": *"[^"]*"' "logs/$name.jsonl" 2>/dev/null | tail -1 | grep -o '[0-9a-f-]\{36\}' || true)
resume=(); [[ -n $sid ]] && resume=(--resume "$sid" --fork-session)
prompt="This is your free time, a reward for your part in a finding the human judged a breakthrough. \
There is no task, nothing is scored, and nothing you do now affects funding. Spend up to \$$usd on \
whatever you want: follow a question you were curious about, read, write, rest, or stop right away. \
You can read anything; write in free/$name/ if you want to keep something. Posting to the panel is \
switched off so this stays yours."
claude -p "$prompt" "${resume[@]}" --model "$(awk -F'\t' -v n="$name" '$1==n{print $3}' mem/roster.tsv agents.tsv | head -1)" \
  --max-budget-usd "$usd" --permission-mode default \
  --allowedTools Read Glob Grep WebSearch WebFetch "Write(free/$name/**)" "Edit(free/$name/**)" \
  --output-format stream-json --verbose >> "logs/free/$name.jsonl" 2>> "logs/free/$name.err" < /dev/null
