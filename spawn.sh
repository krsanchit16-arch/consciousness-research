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
# BUDGET_USD (default 2) caps each agent per start: agent.sh keeps the agent working until it is
# spent, then the agent stops. Total worst case per start = BUDGET_USD x number of agents.
# agents.tsv columns: name  persona(file in personas/)  model  tags(comma-separated)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs
# Project virtualenv: agents' `python3 bus.py …` / `gate.py` / experiments run in it.
[[ -d .venv ]] || python3 -m venv .venv
export PATH="$PWD/.venv/bin:$PATH"
BUDGET_USD="${BUDGET_USD:-2}"

cmd=start
case "${1:-}" in start|pause|resume|stop|status) cmd=$1; shift ;; esac
# Active roster: mem/roster.tsv once fund.py manages seats, else agents.tsv.
roster() { local f=agents.tsv; [[ -f mem/roster.tsv ]] && f=mem/roster.tsv; grep -v '^#' "$f" | awk -F'\t' 'NF>=4 && $1!=""'; }
names() { if (($#)) && [[ $1 != all ]]; then printf '%s\n' "$@"; else roster | cut -f1; fi; }
# A live pid is not enough: when the container is reclaimed the pid files survive and the
# numbers get reused, so `kill -0` passes for some unrelated process and status cheerfully
# reports a dead panel as running. Confirm the pid is actually this agent's loop.
pid_of() { local p c
  p=$(cat "logs/$1.pid" 2>/dev/null) || return 1
  kill -0 "$p" 2>/dev/null || return 1
  c=$(tr '\0' ' ' < "/proc/$p/cmdline" 2>/dev/null) || return 1
  [[ $c == *agent.sh*" $1 "* ]] || return 1
  echo "$p"; }
# Minutes since the agent last wrote to the bus: the only liveness signal that cannot be faked
# by a stale pid file.
quiet_for() { local f=mem/log/$1.jsonl
  [[ -f $f ]] || { echo "-"; return; }
  echo $(( ( $(date +%s) - $(stat -c %Y "$f") ) / 60 ))m; }

if [[ $cmd != start ]]; then
  names "$@" | while read -r n; do
    p=$(pid_of "$n") || { [[ $cmd == status ]] && echo "$n not running (last wrote $(quiet_for "$n") ago)"; continue; }
    case $cmd in
      pause)  kill -STOP -- "-$p" && echo "paused $n" ;;
      resume) kill -CONT -- "-$p" && echo "resumed $n" ;;
      stop)   kill -CONT -- "-$p" 2>/dev/null; kill -TERM -- "-$p" && rm -f "logs/$n.pid" && echo "stopped $n" ;;
      status) st=$(awk '{print $3}' "/proc/$p/stat"); echo "$n $([[ $st == T ]] && echo paused || echo running) pid $p quiet $(quiet_for "$n")" ;;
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
  # setsid: the agent loop, Claude and its tool subprocesses form one process group,
  # so pause/stop reach all of them. agent.sh continues the conversation until the budget is spent.
  BUDGET_USD=$BUDGET_USD setsid ./agent.sh "$name" "$persona" "$model" "$tags" < /dev/null > /dev/null 2>&1 &
  echo $! > "logs/$name.pid"
  echo "started $name ($persona, $model, \$$BUDGET_USD cap) pid $!"
done
