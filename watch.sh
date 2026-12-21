#!/usr/bin/env bash
# Keep the funder alive. The container was reclaimed three times during run 3, each time
# killing fund.py mid-round; every restart was manual and cost wall-clock. fund.py resumes
# from mem/funding_state.json, so restarting it is safe: it picks up at the next round with
# the budgets it had. Stops for good when fund.py exits cleanly (run over) or STOP_FUNDING
# appears, so a finished run does not get restarted.
cd "$(dirname "$0")"
for i in $(seq 1 40); do
  python3 fund.py run >> logs/fund.log 2>&1
  code=$?
  if [[ $code -eq 0 || -f mem/STOP_FUNDING ]]; then
    echo "$(date +%T) funder exited cleanly (code $code); supervisor done" >> logs/fund.log
    exit 0
  fi
  echo "$(date +%T) funder died (code $code); restart $i in 15s" >> logs/fund.log
  sleep 15
done
echo "$(date +%T) supervisor giving up after 40 restarts" >> logs/fund.log
