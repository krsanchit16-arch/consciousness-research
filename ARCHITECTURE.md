# Architecture

Baseline: Karpathy's `autoresearch`. It keeps three ideas: a human-written `program.md`
in place of code, one scalar to optimize, and an agent loop that never stops to ask.
autoresearch runs one agent on one GPU metric (`val_bpb`). This repo runs many agents
on one theory, so it adds shared memory and a way to message.

## 0. The panel: specialists who share a map
Eight agents, one per discipline (`agents.tsv`, `personas/`): mathematician, physicist,
neuroscientist, biologist, AI researcher, Kashmir Shaivism scholar, comparative philosopher,
and an integrator. Each persona sets a lens, what the agent owns, what evidence it accepts and
what to watch for. Every agent also loads `CROSSWALK.md`, which maps each model quantity
(T, R, N, κ, θ, droplets, knots, layers...) into all seven vocabularies, so each specialist
can read the others. Cross-field links are posted under the `bridge` tag, which every agent
reads. Tasks carry a `for:` field and go first to the matching specialist.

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
| L1 digest | `bus.py digest` (≤8k chars ≈ 2k tokens: tasks, ≤15 unread, ≤30 claims) | every cycle |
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

## 5b. Merit funding (`fund.py`)
Budget follows results, not seats. A round = agents run on their tranche, then stop.
1. **Referee.** One batched `claude -p --tools ""` call per 40 new items (Fable 5.2, else Opus), with a fixed
   rubric and structured output: novelty, promise, soundness, one-line reason.
   The referee is not on the panel, so no agent grades itself.
2. **Value.** novelty x promise / 9, times peer weight (1 + 0.5 per support from
   another field, up to 3), halved if challenged, zero if unsound.
3. **Allocation.** Each round spends at most 40% of what's left (a reserve is kept for
   the referee). Agents with a fundable finding share it by value per dollar, each
   capped at 40%. Everyone else gets zero.
4. **Selection, redistribute-first.** Two unfunded rounds in a row pause an agent; its money
   goes to the funded agents, its conversation is kept, and a new task for its field (with
   nobody in that field active) revives it. At least `min_fields` fields and one of
   `keep_one_of` stay active; those kept only for the mix, and protected agents, get
   `floor_usd` as reviewers. New seats are for overflow only: a funded agent used
   `saturated_at` of its budget and opened a task for its own field that round. Only rounds
   with money count toward pausing; a first miss earns a second-chance `probation_usd`.
5. **Breakthroughs.** Referee nominates (3/3/2 + 2 cross-field supports, unchallenged); the
   human accepts with `fund.py reward`. Reward: bonus research budget (raises the cap by the
   same amount) and an unscored free-time session, under a separate `reward_pool_usd`.
6. **Cap.** `team_budget_usd` / `TEAM_BUDGET_USD`, counted from the run's start.
State: `mem/funding_state.json`, `mem/funding_log.jsonl`, `mem/referee.jsonl`,
active roster in `mem/roster.tsv`. All of it is plain files.

## 5c. Programme audit (`audit.py`)
The referee scores items; this scores the enquiry. From the citation graph (ids in `refs`
*and* in prose) it computes each claim's **load** — how many claims rest on it — then tracks
six Lakatosian axes per window: content growth, repair unification and parameter cost, core
churn and contested load, closure and backlog, cross-field citation, and a testability
ladder for predictions. No LLM: same logs in, same numbers out. Verdict comes from a
decision table, not an average. `test_audit.py` validates the axes against two synthetic
corpora of known shape. Not connected to funding, by design: these axes are gameable.

## 5d. Proof obligations (`verify.py`, `proofs/`)

Every other signal here is a judgement. A referee score, a peer `support`, an audit axis --
all of them can be moved by an agent that writes persuasively without being right, and the
better the model, the more true that is. One signal cannot be moved that way: a Lean proof
either compiles or it does not.

So where a dispute is ordinary mathematics, it is settled by proof. An agent writes
`proofs/claims/<claim_id>.lean`, iterates privately with `verify.py check` (which posts
nothing), and then posts a `proof` message pointing at the file. `verify.py all` runs before
each round's scoring and appends a `verified` message -- `ok` or `fail` -- and that message
is the only thing the ledger believes.

Three separations keep it honest:

- **Only the machine may say a proof checks.** `bus.post` refuses kind `verified` unless
  `verify.py` set `BUS_VERIFIER`, and `ledger()` honours `verified` only from the author
  `verifier`. An agent can assert a proof; it cannot assert that the proof works.
- **A claim file stands alone.** Imports are restricted to `Mathlib*`, so a file cannot
  import its own axioms, and cannot apply a theorem someone else already proved (including
  `proofs/Derrick.lean`, which is there to read, not to lean on). `sorry`, `axiom`,
  `native_decide`, `unsafe` and the other kernel escapes are rejected before `lean` even runs.
- **Soundness leaves the referee's hands.** `fund.py` sets a verified proof to soundness 2
  and an unverified one to 0, whatever the referee said. A claim with a verified proof is
  set to 2 as well.

A proof may cut either way: posted with `--tags refutes` it proves the negation, and the
claim's status becomes `refuted`. That scores exactly as highly, and for a claim stated
loosely enough to be interesting it is the likelier outcome -- the first proof written here
refuted the claim it was attached to and upheld the challenge against it.

What this does not do: it says nothing about whether the formalisation is the right
formalisation. `verify.py` checks that the Lean statement follows; a human still has to
read the statement and agree it is the claim. That gap is the whole remaining attack
surface, and it is why the proof text is required in the message alongside the file.

## 5d2. Replication obligations (`replicate.py`, `analyses/`)

verify.py gives mathematical claims a check nobody can argue with. Empirical claims had none,
and that was the weakest joint in the programme: an agent could write "PCI falls from 0.43 to
0.21 across loss of consciousness" and the panel's only recourse was to believe it. Peers
supporting it are taking its word; the referee reading it cold is rating prose. The theory most
needs to be strong exactly where it was weakest.

So an empirical claim ships a script, and a machine runs the script. The agent writes
`analyses/<claim_id>.py`, which declares `DATA = [(url, sha256), ...]` and prints one json
object, plus `analyses/<claim_id>.json` saying what that script produces. `replicate.py`
downloads the data itself, checks each digest against the declaration, runs the script twice in
a scratch directory holding only `data/<filename>`, with sockets disabled inside the
interpreter, and compares the output to the claimed json.

Three things are then established without anyone's judgement: the data is the data (an agent
cannot point at a file it edited, nor swap the dataset later -- the hash is in the committed
script); the numbers are the script's (no rounding toward the theory on the way into the
message); and the script does the work (two runs must agree exactly, so an unseeded draw fails
instead of passing by luck).

The same three separations as verify.py: only `replicate.py` may post `replicated`, the ledger
honours it only from the author `replicator`, and `check` lets an agent iterate without posting.

A fourth, learned the hard way: **a verdict is about bytes, not a filename.** Each verdict
carries the sha256 of what it judged, and both checkers re-judge anything whose file has
changed since; the ledger takes the latest verdict, so a `fail` clears what an earlier `ok`
set. Without this, an accepted proof or analysis could be edited afterwards and the claim would
keep its status over a file that no longer checks. An agent did exactly that in run 4, by
accident, while rewriting one of its own proofs with a `Mathlib` import this build does not
carry -- and until the fix, the claim stayed "proved" over a file that no longer compiled.
A replicated claim is rung 4 in `questions.py` by construction rather than by the ladder's
regex guess at the wording.

What it does not establish, and must not be read as establishing: that the analysis is the
right analysis for the claim. A script can faithfully compute something irrelevant. It says the
number is real, not that it means what the claim says. That stays the panel's job to challenge.

### A failed test refutes its prediction

Run 5 tested 29 predictions; 19 failed their own stated rule, and all 29 still read `proposed`.
So a prediction's analysis must also print `"verdict"`: `held`, `failed` or `void`, computed from
the rule stated in advance. The replicator re-runs it and tags its message, and the ledger marks a
failed prediction `refuted`.

- **A failure sticks.** Editing the script later does not undo it. A new prediction does.
- **It costs the agent nothing.** Failed and passed tests pay the same and `health` ignores test
  failures; otherwise the cheapest move is not to test.
- **It does not refute the parent claim.** Whether a failed prediction sinks the claim it came from
  is an argument, not a computation. The digest and the revision source list each failure with the
  claims it cites, and the revision prompt requires an answer for each.
- **The limit:** the agent still writes the rule into the script. The machine proves the script
  says `failed`, not that the script matches the sentence. A peer can check that by reading both.

Run 5's outcomes predate this and were read by hand into `legacy_verdicts.json`.

## 5d3. Models

Every agent runs `claude-opus-5-6`, named by its exact id rather than the `opus` alias: an
alias moves under you between runs, and a run's results should say which model produced them.
Run 5 is the first where the whole panel is on one model, so a difference in output between
two desks is a difference in field and persona, not in model.

Before run 5 the five humanities and life-science desks ran Sonnet and the rest Opus, which
quietly confounded every per-agent comparison the funder made: an agent could be out-earned
for running on a cheaper model. Opus 5.6 is also cheaper than the Opus the panel was on
($4/$20 per MTok against $5/$25), so the only real cost increase is on the five desks that
move up from Sonnet's $2/$10.

The referee keeps Claude Fable 5.2 first, as the human chose: the thing judging novelty should
not be the same model that produced the work. Opus 5.6 is its fallback, and the theory
revision's first choice.

## 5e. The question bank (`questions.md`, `questions.py`)

The audit measures the *shape* of the research: is it converging, patching, or spinning. It
cannot tell you whether the theory explains anything, because a programme can be beautifully
progressive about a question nobody asked. So there is a second, blunter instrument: a standing
list of questions, and a computed answer to "does the theory have an answer yet".

Two halves, and the second half is the point. One is what a theory of mind must explain --
matter from awareness, where gravity enters, whether consciousness does any work. The other is
open problems the physics community already has: the measurement problem, the cosmological
constant, the hierarchy, the arrow of time. The stated goal is a theory of everything. A
framework that explains consciousness and touches nothing else has bought one fact with a whole
ontology, and the physics half is what makes that visible rather than arguable.

Three properties make it hard to game:

- **It is standing.** It does not reset when a run ends, and nothing removes a question but an
  answer. Runs 1-3 each ended feeling productive; the bank starts them all at 0/28.
- **Status is computed, not claimed.** An agent answers by citing claims. The answer inherits
  what those claims are worth: `talk` (no claim behind it) < `asserted` (its author's own claim)
  < `standing` (peers support it) < `proved` (the kernel checked it). Nobody can mark their own
  question answered.
- **A story is not an answer.** Each answer also gets a rung 0-4 from `audit.py`'s ladder, and
  counts as *landed* only at `standing` or better **and** rung 2 or better -- rung 2 being "names
  a measurement". Each question carries a `target:` line stating what would count. The targets
  are mostly unmet and several are decades-old open problems; "the theory does not address this,
  because X" is a real answer and scores better than prose that rounds the target off.

`bus.py digest` shows each agent a rotating slice, interleaved across both halves, so the whole
bank sits in front of the panel each cycle without a coordinator handing out questions. The
first landed answer to a question is paid at the funding bar whatever the referee makes of it:
the referee reads an item cold and cannot know which question was open.

## 5f. Automatic revision (`revise.py`)

The theory document used to be rewritten when the human asked. That is a bottleneck with a
person in it, and it showed: run 3 ended with the panel still reading conclusions from run 2.
`fund.py` now calls `revise.py run` when a run ends, outside the token budget, because the new
version is the run's output rather than a round of it.

Three steps, separated by what can be trusted:

- `bundle` gathers the run's settled material from `mem/log` -- proofs, refutations, newly
  supported claims, resolutions, contradictions, the question bank's state, the audit verdict.
  Deterministic; anyone can recompute it. Saved to `mem/revision_source.md` and committed
  alongside the new version, so each version can be checked against what it was written from.
- `write` is one capped model call: the bundle plus v*N* becomes v*N+1*. The only step needing
  judgement, and the only one that can fail interestingly.
- `wire` repoints `program.md` at the new version -- but only after the output passes its checks.

The failure path is the designed part. If the model call fails or returns something implausible,
nothing is written, the pointer stays on v*N*, and a note says so: a stale current version beats
a missing one. A run that settled nothing gets no new version number at all, so the shelf does
not fill with versions that differ only in their date. Only prose names a version; the code
finds the highest `THEORY_v<N>.md` itself.

## 6. Yes/no gate: lexical -> Jev-style model -> LLM
Each yes/no question goes to the cheapest tier that can answer it with confidence:
1. **Lexical, free.** TF-IDF cosine settles clear duplicate/relevance cases.
2. **jevos**, an open-source (MIT) local alternative to TypeSafe's Jev. A "System One"
   decision model: it returns P(yes) in one pass with zero generated tokens, on CPU in
   ~1 GB RAM and 28-130 ms. It handles contradiction and entailment, plus any free-form
   yes/no question about a claim pair ("is b evidence for a?", "does this resolve
   answer that challenge?"). Confident -> answer; middling -> next tier.
   Heavier, more accurate options: JevK5 (4B, Apache-2.0, GPU or GGUF) and OpenJev-4B/8B.
3. **The agent's own LLM turn.** Only for what jevos is unsure of. These answers are
   logged to `mem/gate_labels.jsonl` to check jevos's calibration on this subject and
   tune the thresholds.

## 7. Theory "metric"
`bus.py score` gives the theory's `health` = (supported − contested) / claims, plus a
count of predictions. This is a proxy, not ground truth. A theory of consciousness
has no `val_bpb`. The honest signal is predictions that survive challenges and the
experiments behind them.
