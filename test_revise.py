#!/usr/bin/env python3
"""The revision step is automatic and unattended, so its failure path matters more than its
happy path: a bad run must not leave the panel pointing at a file that is missing or truncated.

    python3 test_revise.py          # no model is called except one deliberate bad name
"""
import json, os, shutil, sys, tempfile
from pathlib import Path

# Point the bus at a scratch log BEFORE importing revise: run() posts a note, and a test must
# never write to the panel's shared memory. (An earlier version of this file did, twice.)
SCRATCH = Path(tempfile.mkdtemp())
(SCRATCH / "log").mkdir()
os.environ["RESEARCH_MEM"] = str(SCRATCH)

import revise

ok = fail = 0


def check(n, got, want):
    global ok, fail
    if got == want:
        ok += 1
    else:
        fail += 1
        print(f"FAIL {n}: {got!r} != {want!r}")


class Fake:
    """Stands in for a `claude -p --output-format json` process."""

    def __init__(self, text):
        self.stdout, self.stderr = json.dumps({"result": text}), ""


LIVE = revise.current()[1].name      # whatever version is live now; never hardcode one
BAK = Path(tempfile.mkdtemp()) / "program.md"
shutil.copy(revise.ROOT / "program.md", BAK)
out = revise.ROOT / "THEORY_v99.md"
real_run, real_cfg = revise.subprocess.run, revise.CFG
try:
    # a model that cannot answer: no file, pointer untouched
    revise.CFG = {"usd": 0.1, "models": ["no-such-model-xyz"]}
    before = (revise.ROOT / "program.md").read_text()
    check("write fails cleanly", revise.write(99, "material", out), False)
    check("no file left behind", out.exists(), False)
    check("pointer untouched after failure", (revise.ROOT / "program.md").read_text(), before)

    # a model that answers with junk: the guards catch it
    revise.subprocess.run = lambda *a, **k: Fake("too short")
    check("short output rejected", revise.write(99, "m", out), False)
    revise.subprocess.run = lambda *a, **k: Fake("## A\n" + "x" * 5000)
    check("a document with no predictions rejected", revise.write(99, "m", out), False)
    check("still no file", out.exists(), False)
    revise.subprocess.run = lambda *a, **k: Fake("## A\npredictions here\n" + "x" * 5000)
    check("plausible output accepted", revise.write(99, "m", out), True)
    check("file written", out.exists(), True)
    check("fences stripped", (out.read_text().startswith("## A")), True)

    # wire moves every prose pointer and nothing else
    revise.wire(99)
    prog = (revise.ROOT / "program.md").read_text()
    check("program.md repointed", "THEORY_v99.md" in prog, True)
    check("no stale version left", LIVE in prog, False)
    check("wire is idempotent", revise.wire(99), [])
    check("plain THEORY.md references survive", "`THEORY.md`" in prog, True)
    check("current() follows the new file", revise.current()[1].name, "THEORY_v99.md")

    # A run that settled nothing gets no new version. current() is v99 (just written) and
    # nothing in the log postdates it, so run() must stop before spending a model call.
    check("current() is the highest version", revise.current()[1].name, "THEORY_v99.md")
    check("nothing settled -> no new version", revise.run(), 0)
    check("no v100 written", (revise.ROOT / "THEORY_v100.md").exists(), False)
finally:
    revise.subprocess.run, revise.CFG = real_run, real_cfg
    out.unlink(missing_ok=True)
    shutil.copy(BAK, revise.ROOT / "program.md")

check("nothing written to the real log", list(SCRATCH.glob("log/*.jsonl")) != [], True)
check("restored", revise.current()[1].name, LIVE)
check("pointer back on the live version", LIVE in (revise.ROOT / "program.md").read_text(), True)
print(f"\n{ok} passed, {fail} failed")
sys.exit(1 if fail else 0)
