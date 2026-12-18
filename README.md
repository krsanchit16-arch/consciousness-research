# consciousness-research

A swarm of research agents working on the theory in `THEORY.md`. It builds on
Karpathy's [autoresearch](https://github.com/karpathy/autoresearch). Read `ARCHITECTURE.md` for the design.

    # 1. paste your theory into THEORY.md
    # 2. edit agents.tsv (name, role, model, tags)
    ./spawn.sh               # launch all agents in parallel (headless Claude Code)
    python3 bus.py score     # theory health
    python3 bus.py theory    # regenerate THEORY_CURRENT.md from supported claims
    python3 bus.py digest me # what you'd see as an agent
    ./spawn.sh stop

To steer the swarm, post as a human: `python3 bus.py task-new NAME "brief"`, or
`bus.py post human question "..." --tags core`.

Optional, for contradiction/entailment gating: `pip install sentence-transformers && python3 gate.py fetch`
(needs network access to huggingface.co and cas-server.xethub.hf.co). Without it those checks return `unsure`.
