#!/usr/bin/env python3
"""Does the question bank actually discriminate? A bank line, a claim, an answer, and we
check the label moves only when it should -- and that fund.py pays only a landed answer.

    python3 test_questions.py
"""
import importlib, json, os, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).parent
T0 = 1_700_000_000
ok = fail = 0


def check(name, got, want):
    global ok, fail
    if got == want:
        ok += 1
    else:
        fail += 1
        print(f"FAIL {name}: got {got!r}, want {want!r}")


def build(rows, bank_text):
    """rows: (t, agent, kind, text, refs) -> reload bus/questions against a temp mem + bank."""
    d = Path(tempfile.mkdtemp())
    (d / "log").mkdir()
    out = {}
    for i, (t, agent, kind, text, refs) in enumerate(rows):
        out.setdefault(agent, []).append(
            {"id": f"{i:08x}", "t": T0 + t, "from": agent, "kind": kind,
             "text": text, "refs": list(refs), "tags": []})
    for agent, ms in out.items():
        (d / "log" / f"{agent}.jsonl").write_text("".join(json.dumps(m) + "\n" for m in ms))
    bank = d / "questions.md"
    bank.write_text(bank_text)
    os.environ["RESEARCH_MEM"] = str(d)
    import bus, questions
    importlib.reload(bus)
    importlib.reload(questions)
    questions.BANK = bank
    return bus, questions


BANK = """## S
- c01 | Matter | How does matter emerge? | target: a number.
- p01 | Measurement | Born rule? | target: derive it.
"""

# 0 claim(proposed) 1 support 2 support 3 answer-with-measure 4 answer-no-claim 5 claim-only
rows = [
    (0, "phys1", "claim", "the anchor fixes the width", []),
    (1, "math1", "support", "holds", ["00000000"]),
    (2, "neuro1", "support", "holds", ["00000000"]),
    (3, "phys1", "answer", "width maps to a mass ratio, measurable by EEG spectra", ["c01", "00000000"]),
    (4, "kss1", "answer", "matter is awareness condensed", ["p01"]),
]
bus, questions = build(rows, BANK)
qs = questions.status()
check("supported claim + measure -> standing", qs["c01"]["label"], "standing")
check("rung from the answer text", qs["c01"]["rung"], 2)
check("answer with no claim -> talk", qs["p01"]["label"], "talk")
check("talk has no rung", qs["p01"]["rung"], 0)
check("counts the landed one as named, none as checked", questions.coverage(qs)["S"], (1, 0, 2))

# unsupported claim -> asserted, not standing
rows2 = [
    (0, "phys1", "claim", "the anchor fixes the width", []),
    (3, "phys1", "answer", "width maps to a mass ratio, measurable by EEG spectra", ["c01", "00000000"]),
]
bus, questions = build(rows2, BANK)
qs = questions.status()
check("one agent's own say-so -> asserted", qs["c01"]["label"], "asserted")
check("silent when nobody answered", qs["p01"]["label"], "silent")
check("silent counts as 0 coverage", questions.coverage(qs)["S"], (0, 0, 2))

# no measurement named -> standing but rung 0, so it does not count as covered
rows3 = rows[:3] + [(3, "phys1", "answer", "the field simply is matter, as follows", ["c01", "00000000"])]
bus, questions = build(rows3, BANK)
qs = questions.status()
check("story with no measurement is still standing", qs["c01"]["label"], "standing")
check("...but rung 0", qs["c01"]["rung"], 0)
check("...and not counted as answered", questions.coverage(qs)["S"], (0, 0, 2))

# fund.py: only the landed answer gets the floor, and only the first one
import audit, fund
claims, msgs = build(rows, BANK)[0].ledger()
qbank = {"c01", "p01"}
check("landed answer floored", fund.first_answer(msgs["00000003"], claims, msgs, qbank), True)
check("answer with no claim not floored", fund.first_answer(msgs["00000004"], claims, msgs, qbank), False)

rows4 = rows + [(5, "ai1", "answer", "same thing again, EEG spectra", ["c01", "00000000"])]
bus4, q4 = build(rows4, BANK)
claims, msgs = bus4.ledger()
check("second answer to the same question is not floored",
      fund.first_answer(msgs["00000005"], claims, msgs, qbank), False)
check("the first still is", fund.first_answer(msgs["00000003"], claims, msgs, qbank), True)

rows5 = rows[:3] + [(3, "phys1", "answer", "no measurement here", ["c01", "00000000"]),
                    (5, "ai1", "answer", "pins it to a mass ratio via EEG spectra", ["c01", "00000000"])]
bus5, q5 = build(rows5, BANK)
claims, msgs = bus5.ledger()
check("a story does not block the later real answer",
      fund.first_answer(msgs["00000004"], claims, msgs, qbank), True)

print(f"\n{ok} passed, {fail} failed")
sys.exit(1 if fail else 0)
