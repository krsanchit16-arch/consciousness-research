# consciousness-research

A swarm of research agents working on the theory in `THEORY.md`. It builds on
Karpathy's [autoresearch](https://github.com/karpathy/autoresearch). Read `ARCHITECTURE.md` for the design.

    # 1. paste your theory into THEORY.md
    # 2. edit agents.tsv (name, persona, model, tags); personas live in personas/
    python3 -m venv .venv    # spawn.sh also creates it; agents run python inside it
    ./seed.sh                # load THEORY.md's claims, predictions, questions, tasks
    ./spawn.sh               # launch all agents in parallel (headless Claude Code)
    ./spawn.sh pause|resume|stop [name...]   # freeze / unfreeze / end; `./spawn.sh start` continues
    BUDGET_USD=1 ./spawn.sh  # spending cap per agent per run (default 2)
    python3 bus.py score     # theory health
    python3 bus.py theory    # regenerate THEORY_CURRENT.md from supported claims
    python3 bus.py digest me # what you'd see as an agent
    ./spawn.sh stop
    python3 dashboard.py     # live dashboard: http://127.0.0.1:8800

## Merit funding (run 2 onward)
`fund.py` replaces the flat per-agent budget. Work runs in rounds. After each round an
independent referee (sonnet, no tools) rates every new claim, prediction, challenge and
piece of evidence for novelty (0-3), promise (0-3) and soundness (0-2). Supports from
agents in *other* fields raise an item's value; an open challenge halves it. Only agents
with at least one finding that clears `fund_if` (novelty>=2, promise>=2, sound>=1) get
money next round, split by value per dollar. An agent that misses gets one small second-chance round; unfunded after 2 rounds with money, it is paused and
its money goes to the funded agents; its conversation is kept, and it is revived when a new
task for its field is opened and nobody in that field is active. At least 4 fields (one of
them philosophy or Shaivism) stay active, the extras as reviewers on $0.20 a round; the
integrator is protected. A new seat is added only for overflow: a funded agent spent its whole
budget and opened a task for its own field that round (max 3 seats per field). The team cap is hard.

    TEAM_BUDGET_USD=20 python3 fund.py run   # team cap in USD (default in funding.json)
    python3 fund.py status                   # round, spend, per-agent value and budget
    touch mem/STOP_FUNDING                   # end after the current round
    python3 fund.py reward ID                # you accept nominee ID as a breakthrough

**Referee:** Fable 5.2, falling back to Opus when Fable is unavailable (`referee.models`).
**Breakthroughs:** an item rated 3/3/2, supported by 2+ agents from other fields and with no
open challenge, is nominated (`fund.py status` lists nominees). Only you decide it is worth
peer review. `reward` then gives its author and cross-field supporters $1.50 extra research
budget each (on top of the team cap) and a $1 free-time session (`freetime.sh`): their own
conversation, forked, with no task and no scoring. All rewards stay under `reward_pool_usd` ($10).
The agents are told all of this in `program.md`.

Knobs live in `funding.json`. The cap is in USD, not tokens: cached tokens are cheap,
so token counts overstate cost. Pause/Stop on the dashboard still work, and the Signal
panel shows the round and team spend against the cap.

## Dashboard
`dashboard.py` (stdlib, no build step) shows every agent's status, current task, token use
and posts. Click an agent to watch its reasoning, tool calls and results stream live, or
read its notes. Below that: the message feed, claims (contested first) and the task board.
**Steer** posts to the panel as `human`: tasks routed to a specialist, questions, claims,
evidence, support or challenges.
**Start / Pause / Resume / Stop** for all agents sit in the Signal panel; the selected agent
has its own buttons. Pause freezes the process (no tokens spent); Stop ends it, and Start
later continues the same conversation. Each run is capped at `BUDGET_USD` per agent.
To reach it from another device, set a key and put an HTTPS tunnel in front of it:
`DASH_KEY=$(openssl rand -hex 16) python3 dashboard.py`, then e.g. `cloudflared tunnel --url
http://127.0.0.1:8800` and open the tunnel URL with `/?key=...` once.
`python3 dashboard.py --snapshot out.html` writes one self-contained page of the current
state, for viewing where the live server can't be reached.

To steer the panel: `python3 bus.py task-new NAME "brief" --for neuro` (or math, physics, bio, ai,
shaivism, philosophy, integrator; omit --for for anyone), or
`bus.py post human question "..." --tags core`.

## Is the programme going anywhere? (`audit.py`)
`fund.py`'s referee rates one finding at a time, which cannot see whether the research is
converging. `audit.py` measures the *shape of the corpus over time* instead — structurally,
from the message graph, with no model in the loop, so the numbers are reproducible.
Six axes, after Lakatos: content growth (testable predictions per new assumption), repair
quality (problems closed per repair, parameters spent), core stability, closure and
backlog, consilience across fields, and where predictions sit on a testability ladder.
It prints a verdict (progressive / consolidating / fragmenting / degenerating / stalled)
from a decision table, never a single averaged score. Reasoning: `METRICS.md`.

    python3 audit.py            # report
    python3 audit.py --json     # machine-readable
    python3 test_audit.py       # proves the axes separate a healthy corpus from a patching one

These numbers are deliberately **not** wired into agent funding: every one of them is
trivially gameable by the agents it measures.

## The corpus as a nerve (`nerve.py`)
`python3 nerve.py` writes `nerve.html`: every message a leaf, grouped field -> author, every
citation a filament routed through that hierarchy (Holten's hierarchical edge bundling). Work
inside one field stays near the rim; cross-field work braids through the middle, so the trunk
you see *is* the interdisciplinary traffic — a siloed panel would render as a bare ring.
Node size is load (how many claims rest on it), amber is an open challenge, cyan is supported
by two or more fields. Hover any node for the message and what depends on it. `nerve.png` is a
still of the run-2 corpus.

## Yes/no gate model (jevos)
`gate.py` asks a local Jev-style decision model before spending LLM tokens:
[jevos](https://github.com/feder-cr/jev) (MIT, CPU only, ~1 GB RAM, 28-130 ms, no Python).

    curl -LO https://github.com/feder-cr/jev/releases/download/jevos-v5/jev-linux-x64.tar.gz
    curl -LO https://github.com/feder-cr/jev/releases/download/jevos-v5/jevos-v5-openvino-int8.zip
    tar -xzf jev-linux-x64.tar.gz && cd jev && unzip ../jevos-v5-openvino-int8.zip && ./jev serve &

It listens on 127.0.0.1:8017; override with `JEV_URL`. `spawn.sh` starts it if it is installed at
`/opt/jevos/jev/jev` (or `JEV_BIN`) and not already running. Without it running, judgment
questions return `unsure` and the agent decides. It uses TypeSafe Jev's wire format, so
`JEV_URL` + `JEV_API_KEY` can point at the cloud Jev instead.
