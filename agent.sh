#!/usr/bin/env bash
# One agent's loop (started by spawn.sh, in its own process group).
# A headless Claude run ends when the model ends its turn, so keep continuing the same
# conversation until this start's budget (BUDGET_USD) is spent.
#   agent.sh NAME PERSONA MODEL TAGS
set -uo pipefail
cd "$(dirname "$0")"
name=$1 persona=$2 model=$3 tags=$4
log="logs/$name.jsonl"
spent() { grep -o '"total_cost_usd": *[0-9.e-]*' "$log" 2>/dev/null | awk -F: '{s+=$2} END {printf "%.4f", s+0}'; }
start=$(spent); fails=0
while :; do
  left=$(awk -v b="$BUDGET_USD" -v s="$(spent)" -v a="$start" 'BEGIN {printf "%.2f", b - (s - a)}')
  awk -v l="$left" 'BEGIN {exit !(l < 0.10)}' && { echo "budget spent" >> "logs/$name.err"; break; }
  sid=$(grep -o '"session_id": *"[^"]*"' "$log" 2>/dev/null | tail -1 | grep -o '[0-9a-f-]\{36\}' || true)
  if [[ -n $sid ]]; then
    prompt="Continue the agent program loop: read your digest, then take the next actions. Keep going."; resume=(--resume "$sid")
  else
    prompt="You are agent $name, the $persona. Tags: $tags. Follow the agent program in your system prompt, with \$AGENT=$name and \$TAGS=$tags. Begin."; resume=()
  fi
  t0=$SECONDS
  claude -p "$prompt" "${resume[@]}" --model "$model" --max-budget-usd "$left" \
    --append-system-prompt-file "logs/$name.system.md" \
    --permission-mode acceptEdits \
    --allowedTools "Bash(python3 bus.py *)" "Bash(python3 gate.py *)" "Bash(cat *)" "Bash(grep *)" \
                   "Bash(python3 experiments/*)" Read Write Edit Glob Grep WebSearch WebFetch \
    --output-format stream-json --verbose >> "$log" 2>> "logs/$name.err" < /dev/null
  # stop after 3 runs in a row that fail fast (auth, network, bad flags), instead of spinning
  if (( SECONDS - t0 < 20 )); then (( ++fails >= 3 )) && { echo "3 fast failures, giving up" >> "logs/$name.err"; break; }; else fails=0; fi
  sleep 3
done
rm -f "logs/$name.pid"
