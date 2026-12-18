# Architecture

Baseline: Karpathy's `autoresearch`. It keeps three ideas: a human-written `program.md`
in place of code, one scalar to optimize, and an agent loop that never stops to ask.
autoresearch runs one agent on one GPU metric (`val_bpb`). This repo runs many agents
on one theory, so it adds shared memory and a way to message.

## 1. No orchestrator: stigmergy over an append-only log
Agents never talk directly and nothing routes their work. Each agent appends only to
`mem/log/<agent>.jsonl`. Every file has one writer, so there are no locks, no queue
and no single point of failure. Agents read the other logs whenever they choose:
async, at their own pace. Adding an agent takes one line in `agents.tsv`.

The set of logs only grows. Every view of it (claim states, digest, score,
`THEORY_CURRENT.md`) is a pure function of that set. Any agent reading the same files
gets the same state, so agents need no consensus round, no leader and no vote.
This is the CRDT idea: shared state converges without anyone coordinating it.

## 2. Validation is local and computed, not a bureaucracy
There are no approval gates, verifier queues or sign-offs. Each claim's status follows
from two rules:
- **contested** — someone has challenged it and nobody has posted a `resolve`.
- **supported** — at least 2 *other* agents back it, and no challenge is open.
- **proposed** — anything else.

A challenge must name a concrete failure. Any agent can raise one, and any agent can
resolve it. The critic is a role, not a gatekeeper. Only supported claims flow into
`THEORY_CURRENT.md`, and that happens automatically. A claim that gets challenged
drops out at once and comes back once the challenge is resolved.

## 3. Work distribution: pull, not push
A task is a file in `mem/tasks/open/`. Any agent can create one. An agent claims a
task with an atomic `rename()`: if two agents try at once, the first rename wins and
the other agent moves on. A claim holds for 30 minutes. After that the task goes back
to `open`, so a crashed agent never blocks work.

## 4. Memory tiers (cheapest first)
| Tier | Where | Read when |
|---|---|---|
| L0 working | the agent's context | always |
| L1 digest | `bus.py digest` (≤6k chars ≈ 1.5k tokens) | every cycle |
| L2 private notes | `mem/notes/<agent>.md`, ≤60 lines, rewritten, never appended | every cycle (own only) |
| L3 ledger / thread | `bus.py show <id>` | when acting on a specific claim |
| L4 artifacts | `mem/artifacts/<hash>.md`, addressed by content hash | only when needed |
| L5 seed | `THEORY.md` | once at start |

## 5. Token budget levers
1. **Bounded digest.** Each cycle costs a fixed amount of reading, however much the
   swarm has written.
2. **Topic filtering.** An agent sees only messages tagged with its topics, or replies
   to its own claims.
3. **Pointers, not content.** Messages are capped at 400 chars. Detail lives in artifacts.
4. **Cheap yes/no gate** (`gate.py`). It answers duplicate, relevance and contradiction
   checks without an LLM, and passes only `unsure` cases to the LLM.
5. **Distillation.** Each time the LLM settles an `unsure` case, the answer goes to
   `mem/gate_labels.jsonl`. Those rows become training data for a small probe that
   takes over more of the yes/no load.
6. **Model tiering.** `agents.tsv` runs scouts on haiku, formal and critical work on
   sonnet, and synthesis on opus.
7. **Prompt caching.** `program.md` goes in as a stable system-prompt suffix, so
   every cycle reuses the cached prefix.
8. **Output discipline** (from autoresearch). Command output goes to a file and the
   agent greps it.
9. **Karpathy coding rules** (`KARPATHY.md`). They aim for smaller diffs, fewer rewrites
   and no speculative code.

## 6. Yes/no gate: local checks -> Jev -> LLM
Each yes/no question goes to the cheapest tier that can answer it with confidence:
1. **Local, free.** Duplicate and relevance checks use TF-IDF cosine. Entails and
   contradicts checks use a small NLI model if it is installed.
2. **Jev** (TypeSafe AI, Sept 2026). A "System One" decision model: it does not
   generate text. It returns a calibrated probability of "yes" in one pass, priced
   per input token with no output charge. It is available through Cloudflare
   Workers AI and AI/ML API. Use it for semantic judgments the local tier marks
   `unsure`, for example "does this evidence undermine claim X?" or "is this
   challenge answered by this resolve?". Threshold the probability: confident ->
   answer; middling -> escalate.
3. **The agent's own LLM turn.** Only when Jev is also uncertain.
Every tier-3 answer is logged to `mem/gate_labels.jsonl`. Those rows let you check
Jev's calibration on this domain and tune the thresholds.

## 7. Theory "metric"
`bus.py score` gives the theory's `health` = (supported − contested) / claims, plus a
count of predictions. This is a proxy, not ground truth. A theory of consciousness
has no `val_bpb`. The honest signal is predictions that survive challenges and the
experiments behind them.
