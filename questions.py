#!/usr/bin/env python3
"""Does the theory answer anything? Status of every question in questions.md.

The bank is standing: it survives runs and shrinks only when something gets answered.
Status is computed from mem/log, never asserted -- an agent cannot mark its own question
answered. An answer counts for as much as the claims it rests on:

    silent    nobody has answered
    talk      an answer with no claim behind it
    asserted  the cited claims are only proposed
    standing  a cited claim is supported by peers
    proved    a cited claim is machine-checked
    broken    the cited claims were refuted

and separately a rung 0-4 (audit.py's ladder: stated / falsifier / measure / controlled / data),
so "we have a story" never reads as "we have a result".

    python3 questions.py            # the table
    python3 questions.py open 8     # unanswered ids, for the digest
    python3 questions.py --json
"""
import json, re, sys
from pathlib import Path

import audit, bus

BANK = Path(__file__).parent / "questions.md"
LINE = re.compile(r"^- (\S+) \| ([^|]+?) \| ([^|]+?)(?: \| target: (.*))?$")
RANK = {"silent": 0, "broken": 1, "talk": 2, "asserted": 3, "standing": 4, "proved": 5}


def bank():
    """[(id, name, question, target, section)] in file order."""
    out, section = [], ""
    for ln in BANK.read_text().splitlines():
        if ln.startswith("## "):
            section = ln[3:].strip()
        m = LINE.match(ln.rstrip())
        if m:
            out.append((m[1], m[2].strip(), m[3].strip(), (m[4] or "").strip(), section))
    return out


def status():
    claims, msgs = bus.ledger()
    qs = {}
    for qid, name, q, target, section in bank():
        ans = [m for m in msgs.values() if m["kind"] == "answer" and qid in m["refs"]]
        cited = [claims[r] for m in ans for r in m["refs"] if r in claims]
        if not ans:
            label = "silent"
        elif not cited:
            label = "talk"
        else:
            best = max(cited, key=lambda c: ("proposed", "refuted", "contested", "supported", "proved")
                       .index(c["status"]))
            label = {"proved": "proved", "supported": "standing", "contested": "asserted",
                     "proposed": "asserted", "refuted": "broken"}[best["status"]]
        rung = max([audit.ladder(m["text"]) for m in ans]
                   + [audit.ladder(c["text"]) for c in cited] or [0])
        on_data = any(c["data"] for c in cited)
        if on_data:
            rung = 4   # not a guess from the wording: a machine re-ran the analysis on the data
        qs[qid] = {"id": qid, "name": name, "q": q, "target": target, "section": section,
                   "label": label, "rung": rung, "on_data": on_data, "answers": [m["id"] for m in ans],
                   "claims": [c["id"] for c in cited], "by": sorted({m["from"] for m in ans})}
    return qs


def coverage(qs):
    """Per section: (named, checked, total).

    named   = standing or better, and the answer names a measurement (rung 2+). That rung comes
              from audit.py's ladder reading the wording, so it means the answer talks about a
              measurement -- not that anyone made one.
    checked = the answer rests on a claim replicate.py reproduced from real data.

    The two are reported apart on purpose. Collapsing them is how a programme tells itself it
    is empirical because its prose sounds empirical."""
    out = {}
    for sec in dict.fromkeys(q["section"] for q in qs.values()):
        rows = [q for q in qs.values() if q["section"] == sec]
        named = [q for q in rows if RANK[q["label"]] >= RANK["standing"] and q["rung"] >= 2]
        checked = [q for q in named if q["on_data"]]
        out[sec] = (len(named), len(checked), len(rows))
    return out


def main():
    qs = status()
    if "--json" in sys.argv:
        print(json.dumps({"questions": qs, "coverage": coverage(qs)}, indent=1))
        return
    if len(sys.argv) > 1 and sys.argv[1] == "open":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 8
        rows = sorted(qs.values(), key=lambda q: (RANK[q["label"]], q["rung"], q["id"]))
        for q in rows[:n]:
            print(f"{q['id']} [{q['label']}/r{q['rung']}] {q['q'][:110]}")
        return
    sec = None
    for q in qs.values():
        if q["section"] != sec:
            sec, _ = q["section"], print(f"\n## {q['section']}")
        mark = f"{q['label']:<8} r{q['rung']}"
        print(f"  {q['id']:<4} {mark}  {q['name'][:22]:<22} {','.join(q['by'])[:28]}")
    print()
    for s, (named, checked, tot) in coverage(qs).items():
        print(f"{s}:\n  {named}/{tot} answered naming a measurement, of which "
              f"{checked} checked against real data")
    counts = {}
    for q in qs.values():
        counts[q["label"]] = counts.get(q["label"], 0) + 1
    print("  " + "  ".join(f"{k}={v}" for k, v in sorted(counts.items(), key=lambda kv: -RANK[kv[0]])))


if __name__ == "__main__":
    main()
