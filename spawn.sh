#!/usr/bin/env bash
# Launch and control the research agents (headless Claude Code processes).
#
#   ./spawn.sh [start] [name...]   start all agents in agents.tsv, or the named ones.
#                                  An agent that ran before continues its own conversation.
#   ./spawn.sh pause  [name...]    freeze (SIGSTOP): no tokens are spent while paused
#   ./spawn.sh resume [name...]    unfreeze (SIGCONT)
#   ./spawn.sh stop   [name...]    end the process; `start` later picks the conversation up again
#   ./spawn.sh status           (name "all" also means every agent)
#
# BUDGET_USD (default 2) caps each run of each agent: Claude Code ends the run when it is spent.
# Total worst case per start = BUDGET_USD x number of agents.
# agents.tsv columns: name  persona(file in personas/)  model  tags(comma-separated)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs
BUDGET_USD="${BUDGET_USD:-2}"

cmd=start
case "${1:-}" in start|pause|resume|stop|status) cmd=$1; shift ;; esac
roster() { grep -v '^#' agents.tsv | awk -F'\t' 'NF>=4 && $1!=""'; }
names() { if (($#)) && [[ $1 != all ]]; then printf '%s\n' "$@"; else roster | cut -f1; fi; }
pid_of() { local p; p=$(cat "logs/$1.pid" 2>/dev/null) && kill -0 "$p" 2>/dev/null && echo "$p"; }

if [[ $cmd != start ]]; then
  names "$@" | while read -r n; do
    p=$(pid_of "$n") || { [[ $cmd == status ]] && echo "$n not running"; continue; }
    case $cmd in
      pause)  kill -STOP -- "-$p" && echo "paused $n" ;;
      resume) kill -CONT -- "-$p" && echo "resumed $n" ;;
      stop)   kill -CONT -- "-$p" 2>/dev/null; kill -TERM -- "-$p" && rm -f "logs/$n.pid" && echo "stopped $n" ;;
      status) st=$(awk '{print $3}' "/proc/$p/stat"); echo "$n $([[ $st == T ]] && echo paused || echo running) pid $p" ;;
    esac
  done
  exit 0
fi

# Yes/no gate model: start jevos if installed and not already up (see README).
JEV_BIN="${JEV_BIN:-/opt/jevos/jev/jev}"
if [[ -x "$JEV_BIN" ]] && ! curl -sf http://127.0.0.1:8017/health >/dev/null; then
  (cd "$(dirname "$JEV_BIN")" && ./jev serve > "$OLDPWD/logs/jevos.log" 2>&1 &)
  echo "started jevos"
fi

names "$@" | while read -r want; do
  IFS=$'\t' read -r name persona model tags < <(roster | awk -F'\t' -v n="$want" '$1==n') || { echo "no agent $want" >&2; continue; }
  if pid_of "$name" >/dev/null; then echo "$name already running"; continue; fi
  [[ -f "personas/$persona.md" ]] || { echo "no personas/$persona.md for $name" >&2; continue; }
  # One fixed system prompt per agent: program + persona + shared crosswalk (cached across cycles).
  cat program.md "personas/$persona.md" CROSSWALK.md > "logs/$name.system.md"
  sid=$(grep -o '"session_id": *"[^"]*"' "logs/$name.jsonl" 2>/dev/null | tail -1 | grep -o '[0-9a-f-]\{36\}' || true)
  if [[ -n $sid ]]; then
    prompt="Continue the agent program loop where you left off. Read your digest first."; resume=(--resume "$sid")
  else
    prompt="You are agent $name, the $persona. Tags: $tags. Follow the agent program in your system prompt, with \$AGENT=$name and \$TAGS=$tags. Begin."; resume=()
  fi
  # setsid: the agent and its tool subprocesses form one process group, so pause/stop reach all of them.
  setsid claude -p "$prompt" "${resume[@]}" --model "$model" --max-budget-usd "$BUDGET_USD" \
    --append-system-prompt-file "logs/$name.system.md" \
    --permission-mode acceptEdits \
    --allowedTools "Bash(python3 bus.py *)" "Bash(python3 gate.py *)" "Bash(cat *)" "Bash(grep *)" \
                   "Bash(python3 experiments/*)" Read Write Edit Glob Grep WebSearch WebFetch \
    --output-format stream-json --verbose >> "logs/$name.jsonl" 2>> "logs/$name.err" < /dev/null &
  echo $! > "logs/$name.pid"
  echo "started $name ($persona, $model, \$$BUDGET_USD cap${sid:+, resuming $sid}) pid $!"
done
