#!/usr/bin/env python3
"""Relay between the container and the dashboard page hosted on claude.ai.

The container takes no inbound connections, so Claude runs this on each refresh:
    python3 relay.py build 15              # relay/index.html: snapshot whose buttons queue commands
    python3 relay.py apply '<json>'        # apply queued commands: [{"id":..,"type":"ctl"|"post",..}]
`apply` prints {id: result} so Claude can mark each command done in the page's database.
"""
import json, subprocess, sys
from pathlib import Path

import dashboard

ROOT = Path(__file__).parent
SEARCH = ('<meta name="claude:search" content="A dark holographic control-room dashboard for a multi-agent '
          'research panel. Agents sit on a ring around a glowing shared-memory core; messages fly between them '
          'as comets. Crosswalk heatmap, signal gauges, timeline, replay, and start, pause, resume and stop buttons.">')


def build(minutes):
    out = ROOT / "relay" / "index.html"
    out.parent.mkdir(exist_ok=True)
    subprocess.run([sys.executable, "dashboard.py", "--snapshot", str(out), "--relay", str(minutes)],
                   cwd=ROOT, check=True, capture_output=True)
    html = out.read_text()
    out.write_text(html.replace("</title>", "</title>\n" + SEARCH, 1))
    print(f"{out} {out.stat().st_size // 1024} KB")


def apply(cmds):
    res = {}
    for c in sorted(cmds, key=lambda c: c.get("t", 0)):
        try:
            if c.get("type") == "ctl":
                res[c["id"]] = dashboard.control(c["agent"], c["action"]).replace("\n", " · ")[:300]
            elif c.get("type") == "post":
                res[c["id"]] = "posted " + dashboard.human_post(c)
            else:
                res[c["id"]] = "unknown command"
        except (ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as e:
            res[c["id"]] = "error: " + str(e)[:200]
    print(json.dumps(res))


if __name__ == "__main__":
    {"build": lambda: build(int(sys.argv[2])), "apply": lambda: apply(json.loads(sys.argv[2]))}[sys.argv[1]]()
