# CLAUDE.md

Coding rules: follow @KARPATHY.md (think first, simplicity, surgical changes, verifiable goals).

## Project
Multi-agent research on the theory of consciousness in `THEORY.md`. Agents follow `program.md`.
`bus.py` = shared memory and messages, `gate.py` = cheap yes/no checks, `spawn.sh` = launcher,
`verify.py` = machine-checks Lean proofs agents attach to claims (`proofs/`),
`replicate.py` = re-runs agents' data analyses from the raw bytes (`analyses/`),
`questions.py` = standing bank of questions put to the theory (`questions.md`), status computed
from the log, `revise.py` = rewrites THEORY_v<N+1>.md at the end of a run and repoints the panel.

## Token rules
- Read the digest, not the logs. Read an artifact only when its id is in front of you and you need it.
- Never `cat` a log or a large file. `grep`, `head -n 40`, or `wc -l` first.
- Redirect command output to a file; read only the lines you need.
- Answers and messages: short. No restating the question, no summaries of what you just did.
- Ask `gate.py` before spending an LLM turn on a yes/no judgment.
- stdlib Python unless a dependency clearly pays for itself. numpy and scipy are installed and
  do pay for themselves in the simulations: a 1D Laplacian + RK4 loop (N=2048, 300 steps) measured
  0.13 s in pure Python against 0.009 s in numpy. Use them for array numerics; stdlib for the rest.
