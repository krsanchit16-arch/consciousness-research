#!/usr/bin/env bash
# Launch parallel research agents as headless Claude Code processes.
# Usage: ./spawn.sh [agents.tsv]     Stop: ./spawn.sh stop
# agents.tsv columns: name  persona(file in personas/)  model  tags(comma-separated)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p logs

if [[ "${1:-}" == "stop" ]]; then
  for f in logs/*.pid; do [[ -e "$f" ]] && kill "$(cat "$f")" 2>/dev/null; rm -f "$f"; done
  exit 0
fi

# Yes/no gate model: start jevos if installed and not already up (see README).
JEV_BIN="${JEV_BIN:-/opt/jevos/jev/jev}"
if [[ -x "$JEV_BIN" ]] && ! curl -sf http://127.0.0.1:8017/health >/dev/null; then
  (cd "$(dirname "$JEV_BIN")" && ./jev serve > "$OLDPWD/logs/jevos.log" 2>&1 &)
  echo "started jevos"
fi

grep -v '^#' "${1:-agents.tsv}" | while IFS=$'\t' read -r name persona model tags; do
  [[ -z "$name" ]] && continue
  [[ -f "personas/$persona.md" ]] || { echo "no personas/$persona.md for $name" >&2; continue; }
  # One fixed system prompt per agent: program + persona + shared crosswalk (cached across cycles).
  cat program.md "personas/$persona.md" CROSSWALK.md > "logs/$name.system.md"
  prompt="You are agent $name, the $persona. Tags: $tags. Follow the agent program in your system prompt, with \$AGENT=$name and \$TAGS=$tags. Begin."
  claude -p "$prompt" --model "$model" \
    --append-system-prompt-file "logs/$name.system.md" \
    --permission-mode acceptEdits \
    --allowedTools "Bash(python3 bus.py *)" "Bash(python3 gate.py *)" "Bash(cat *)" "Bash(grep *)" \
                   "Bash(python3 experiments/*)" Read Write Edit Glob Grep WebSearch WebFetch \
    --output-format stream-json --verbose > "logs/$name.jsonl" 2> "logs/$name.err" &
  echo $! > "logs/$name.pid"
  echo "started $name ($persona, $model) pid $!"
done
