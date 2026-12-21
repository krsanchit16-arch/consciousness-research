#!/usr/bin/env bash
# One agent's loop (started by spawn.sh, in its own process group).
# A headless Claude run ends when the model ends its turn, so keep continuing the same
# conversation until this start's budget (BUDGET_USD) is spent.
#   agent.sh NAME PERSONA MODEL TAGS
set -uo pipefail
cd "$(dirname "$0")"
name=$1 persona=$2 model=$3 tags=$4
log="logs/$name.jsonl"
# A resumed run reports the conversation's running total, so take the last total per session and add those.
spent() { python3 -c '
import json, sys
tot = {}
for line in open(sys.argv[1]):
    if "\"total_cost_usd\"" in line:
        try: d = json.loads(line); tot[d.get("session_id")] = d["total_cost_usd"]
        except (ValueError, KeyError): pass
print(f"{sum(tot.values()):.4f}")' "$log" 2>/dev/null || echo 0; }
results() { grep -c '"total_cost_usd"' "$log" 2>/dev/null || true; }
# the run succeeded if it added a result line and that line is not an error
ok_since() { (( $(results) > $1 )) && grep '"total_cost_usd"' "$log" | tail -n 1 | grep -q '"is_error":false'; }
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
  n0=$(results)
  claude -p "$prompt" "${resume[@]}" --model "$model" --max-budget-usd "$left" \
    --append-system-prompt-file "logs/$name.system.md" \
    --permission-mode acceptEdits \
    --allowedTools "Bash(python3 bus.py *)" "Bash(python3 gate.py *)" "Bash(python3 verify.py check *)" "Bash(python3 replicate.py check *)" "Bash(cat *)" "Bash(grep *)" "Bash(head *)" "Bash(wc *)" \
                   "Bash(python3 experiments/*)" "Bash(python3 fetch.py *)" Read Write Edit Glob Grep WebSearch WebFetch \
    --output-format stream-json --verbose >> "$log" 2>> "logs/$name.err" < /dev/null
  # stop after 3 failed runs in a row (auth, network, bad flags), instead of spinning
  if ok_since "$n0"; then fails=0; else (( ++fails >= 3 )) && { echo "3 failed runs, giving up" >> "logs/$name.err"; break; }; sleep 20; fi
  sleep 3
done
rm -f "logs/$name.pid"
