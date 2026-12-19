# Measuring whether a research programme is going somewhere

Design notes for `audit.py`. Read this before changing the metrics.

## The problem with asking a model

We already have a referee that rates each new finding for novelty, promise and soundness.
It cannot answer "is this programme converging?", and not because it is not clever enough.
It is looking at the wrong object. Convergence is not a property of a finding; it is a
property of a corpus over time — which questions keep reopening, whether repairs cost more
than they buy, whether the load-bearing assumptions are settling or being rewritten. A
judge shown one item at a time is structurally blind to all of it. Ask a model "is this
going well?" and you get a fluent summary of the latest items, with the model's optimism
baked in and no way to check the answer.

So the audit is **structural and longitudinal**: it is computed from the shape of the
message graph, not from anyone's opinion of the content. Every number below can be
recomputed from `mem/log/*.jsonl` by anyone, and will come out the same.

## The frame: Lakatos

Lakatos asked exactly our question — how to tell a living research programme from a dying
one — and his answer is about the *sequence* of theories, not any one of them.

- **Progressive:** each modification predicts something it was not built to explain, and
  some of it survives.
- **Degenerating:** modifications only absorb problems after the fact, each bought with a
  new assumption, adding no new content.

That translates into things we can count:

| Lakatos | Our measurement |
|---|---|
| excess empirical content | new testable predictions per new assumption |
| not ad hoc | problems closed per repair; new parameters spent doing it |
| protected hard core | churn in the load-bearing claims |

Two more, which the multi-agent setting gives us for free:

- **Consilience** (Whewell): a claim is stronger when independent fields arrive at it.
  Measurable here, because every message is signed by a field.
- **Closure discipline:** are challenges being closed, and do they stay closed?

And two failure modes specific to a swarm:

- **Churn:** settled questions reopened. A swarm will happily relitigate forever.
- **Periphery drift:** lots of activity on claims nothing depends on. Looks productive,
  moves nothing.

## The dependency graph

Everything rests on one construction. Message *u* **cites** claim *v* if *v*'s id appears
in `u.refs` or in `u.text` and *v* is older. Agents cite heavily in prose ("Re e66f2d6a",
"on 14fa41cf"), so reading the text recovers about 15% more edges than `refs` alone.

A claim's **load** is the number of distinct claims and predictions that reach it through
that graph. Load is computed on the *final* graph, so the time series answers "how much of
what we now know to be load-bearing was under challenge back then". Load is what makes a contradiction serious or trivial: a challenge to a leaf
costs nothing; a challenge to a claim twenty others stand on is a structural problem. The
**core** is the top decile by load. Almost everything below is weighted by load, so that
noise at the edges cannot drown a crack in the middle.

## The six axes

Each has a direction and a failure mode. None is a score out of ten.

**1. Content growth** — `new testable predictions / new assumptions`
An assumption is a claim that introduces a symbol or parameter not seen before, or says
"assume", "posit", "add a term". A prediction is testable if it carries a falsifier
("fails if", "forbids", "rules out"). Lakatos's criterion, almost literally: above 1 the
programme is buying more content than it is spending on assumptions. Below 1 it is
patching.

**2. Repair quality** — `open problems closed per repair`, and parameters spent
A repair that closes one problem and introduces one parameter is ad hoc. A repair that
closes three with no new parameter is the good case. This is the axis that catches a
programme saving itself one epicycle at a time.

**3. Core stability** — churn in the load-bearing set, and contested mass
Fraction of core claims newly contested or retired in a window, plus the share of total
load sitting under an open challenge. Progress looks like a core that stops moving while
the periphery grows. Degeneration looks like the core being rewritten every round.

**4. Closure** — closed/opened, **backlog**, age of open challenges, reopen rate
Flow alone flatters: a window can close three of four new challenges while forty-six older
ones rot, and score 75%. So the backlog — challenges still open at the window's end — is
tracked beside it, and a verdict of *progressive* requires the backlog to be shrinking.

**5. Consilience** — cross-field edges (between agents only), multi-field support on core
claims. Citations of the human's seed theory are excluded: the seed is not a field, and
counting it made a single agent talking to itself look interdisciplinary.
Connecting the dots, measured. A claim supported by three fields is worth more than three
claims supported by one. Low consilience with high activity means eight specialists
talking to themselves.

**6. Grounding** — where predictions sit on the testability ladder
```
0 stated   1 has a falsifier   2 names a measurement   3 confound-controlled   4 data or simulation attached
```
A programme can look healthy on every other axis and still never touch reality. This axis
is the one that catches it. Mass should move up the ladder over time.

## Verdict, not score

The axes are not commensurable, so the tool does not average them. It applies a small
decision table and names the evidence:

- content ≥ 1, unification ≥ 1, closure ≥ 0.5, core churn falling → **progressive**
- content high, closure low, contested mass rising → **fragmenting** (generating faster
  than it repairs)
- content < 1 with parameters growing → **degenerating** (ad hoc)
- everything flat → **stalled**
- consilience low → `siloed` flag; grounding flat → `ungrounded` flag

Thresholds are constants at the top of `audit.py`. They are judgement calls, stated openly
rather than hidden in a weighted sum.

## Why these numbers are not wired to agent pay

Deliberate. The funding system tells agents its rules, which is right: they should know
how they are judged. These metrics are different, and must stay a **diagnostic for the
human, not a reward signal**. Pay agents for cross-field support and they will trade
supports. Pay them for closure and challenges will be closed with a sentence. Every one of
these six axes is trivially gameable by the agents it would measure.

So: the agents are told the *goals* — close challenges, unify rather than patch, make
predictions testable — because those are good research habits. They are not told the
formulas, and the formulas do not move money.

## Validating the instrument

`test_audit.py` builds two synthetic corpora whose shape is known — one that repairs,
unifies, predicts and cites across fields; one that patches each problem with a fresh
parameter, closes nothing and talks to itself — and checks that each axis separates them
and the verdicts come out right. Both bugs listed above were found by that test, not by
reading the output and nodding. A metric nobody has shown to discriminate is decoration.

## What this cannot do

It measures the *shape* of the enquiry, not whether the theory is true. A tightly
converging, beautifully grounded programme can converge on something false. Grounding
level 4 means a prediction has been attached to data, not that it survived. Nothing here
substitutes for the predictions actually being tested.
