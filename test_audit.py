#!/usr/bin/env python3
"""Does audit.py actually discriminate? Build two synthetic corpora whose shape we know
and check the axes and the verdict come out right. Without this the numbers are decoration.

    python3 test_audit.py
"""
import json, os, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).parent
T0, HOUR = 1_700_000_000, 3600
FIELDS = ["mathematician", "physicist", "neuroscientist", "biologist"]
AGENTS = ["math1", "phys1", "neuro1", "bio1"]


def write(mem, rows):
    """rows: (t, agent, kind, text, refs). One file per agent, as the bus writes them."""
    (mem / "log").mkdir(parents=True)
    out = {}
    for i, (t, agent, kind, text, refs) in enumerate(rows):
        out.setdefault(agent, []).append(
            {"id": f"{i:08x}", "t": T0 + t, "from": agent, "kind": kind,
             "text": text, "refs": list(refs), "tags": []})
    for agent, ms in out.items():
        (mem / "log" / f"{agent}.jsonl").write_text("".join(json.dumps(m) + "\n" for m in ms))
    (mem.parent / "agents.tsv").write_text(
        "".join(f"{a}\t{f}\topus\tx\n" for a, f in zip(AGENTS, FIELDS)))


class Corpus:
    """Collects rows and hands back each message's id, so fixtures can cite each other."""

    def __init__(self):
        self.rows = []

    def add(self, t, agent, kind, text, refs=()):
        i = f"{len(self.rows):08x}"
        self.rows.append((t, agent, kind, text, list(refs)))
        return i


def seed(c):
    """Window 1, shared by both corpora: a human core, then challenges against it."""
    ids = [c.add(i, "human", "claim", f"Seed claim {i}: the field psi has term T_{i} in F.")
           for i in range(8)]
    ch = [c.add(10 + i, AGENTS[i % 4], "challenge",
                f"Seed claim {i} does not follow from the equation as written.", [ids[i]])
          for i in range(4)]
    for i in range(6):   # enough traffic that this stays its own window (MIN_W in audit.py)
        c.add(20 + i, AGENTS[i % 4], "note", f"Reading seed {i} before starting.")
    return ids, ch


def progressive():
    """Window 2: repairs that close challenges and unify, predictions that climb the ladder,
    agents citing and supporting across fields, no new parameters."""
    c = Corpus()
    ids, ch = seed(c)
    fixes = []
    for i in range(4):                                  # one fix, two problems closed
        f = c.add(HOUR + i, AGENTS[i % 4], "claim",
                  f"One fix covers seed {i} and seed {(i + 1) % 8}: both follow from the "
                  f"number-conserving form, no new term needed.", [ids[i], ids[(i + 1) % 8]])
        c.add(HOUR + 10 + i, AGENTS[i % 4], "resolve", "Closed by the fix above.", [ids[i], ch[i]])
        fixes.append(f)
    for i in range(8):                                  # testable, measured, controlled, run
        c.add(HOUR + 30 + i, AGENTS[i % 4], "prediction",
              f"Prediction {i} from {fixes[i % 4]}: EEG autocorrelation rises before the switch. "
              f"Fails if it is flat. Controlled for heart rate, matched for arousal; simulated in "
              f"experiments/p{i}.py and consistent with Navon 2015.", [fixes[i % 4]])
    for i in range(8):                                  # another field checks the fix
        c.add(HOUR + 50 + i, AGENTS[(i + 1) % 4], "support", "Replicated in my field.",
              [fixes[i % 4]])
    return c.rows


def degenerating():
    """Window 2: every patch buys one problem with one new parameter, nothing closes,
    no falsifiers, one field citing only itself."""
    c = Corpus()
    ids, ch = seed(c)
    patches = []
    for i in range(10):
        refs = [ids[i % 8]] + ([patches[-1]] if patches else [])
        patches.append(c.add(HOUR + i, "math1", "claim",
                             f"To save seed {i % 8} introduce a new coupling q_{i} with free "
                             f"strength a_{i}; this accounts for the discrepancy.", refs))
    for i in range(6):                                  # new challenges, none ever closed
        c.add(HOUR + 30 + i, "math1", "challenge",
              f"The patch for seed {i % 8} conflicts with seed {(i + 3) % 8}.", [ids[i % 8]])
    for i in range(6):
        c.add(HOUR + 50 + i, "math1", "support", "Restating my own position.", [patches[i]])
    return c.rows


def run(rows):
    with tempfile.TemporaryDirectory() as d:
        mem = Path(d) / "mem"
        write(mem, rows)
        env = {**os.environ, "RESEARCH_MEM": str(mem)}
        r = subprocess.run([sys.executable, "audit.py", "--json"], cwd=ROOT, env=env,
                           capture_output=True, text=True)
        if r.returncode:
            sys.exit("audit.py failed:\n" + r.stderr)
        return json.loads(r.stdout)


def main():
    p, d = run(progressive()), run(degenerating())
    pw, dw = p["windows"][-1], d["windows"][-1]
    checks = [
        ("progressive corpus is called progressive", p["verdict"] == "progressive", p["verdict"]),
        ("degenerating corpus is not", d["verdict"] in ("degenerating", "fragmenting"), d["verdict"]),
        ("content is higher when predictions are", pw["content"] > dw["content"],
         f"{pw['content']:.2f} vs {dw['content']:.2f}"),
        ("repairs that unify score above ad-hoc ones", pw["unify"] >= dw["unify"],
         f"{pw['unify']:.2f} vs {dw['unify']:.2f}"),
        ("ad-hoc patching shows as parameters spent", dw["param_cost"] > pw["param_cost"],
         f"{dw['param_cost']:.2f} vs {pw['param_cost']:.2f}"),
        ("closure sees challenges closed", pw["closure"] > dw["closure"],
         f"{pw['closure']:.0%} vs {dw['closure']:.0%}"),
        ("one field talking to itself reads as siloed", dw["bridge"] < pw["bridge"],
         f"{dw['bridge']:.0%} vs {pw['bridge']:.0%}"),
        ("the ladder separates run-and-cited from asserted", pw["grounding"] > dw["grounding"],
         f"{pw['grounding']:.2f} vs {dw['grounding']:.2f}"),
    ]
    bad = 0
    for name, ok, detail in checks:
        print(f"{'ok  ' if ok else 'FAIL'}  {name}  ({detail})")
        bad += not ok
    print(f"\n{len(checks) - bad}/{len(checks)} passed")
    sys.exit(bad > 0)


if __name__ == "__main__":
    main()
