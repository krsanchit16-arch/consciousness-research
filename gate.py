#!/usr/bin/env python3
"""Cheap yes/no gate in front of the LLM. Answers yes / no / unsure.

Tiers, cheapest first; each passes only what it can't settle to the next:
  1. lexical - stdlib TF-IDF cosine for duplicate / relevant. Free, instant.
  2. jev     - a Jev-style decision model: P(yes) in one pass, no generated tokens.
               Default: jevos (MIT, CPU, ~1 GB RAM, 28-130 ms) at JEV_URL.
               Same wire format as TypeSafe's cloud Jev, so JEV_URL can point there too.
  3. unsure  - the agent's own LLM decides, then records it with `gate.py label`.
Every tier-3 label goes to mem/gate_labels.jsonl to check tier-2 calibration later.
"""
import json, math, os, re, sys, urllib.request
from collections import Counter
from pathlib import Path

MEM = Path(os.environ.get("RESEARCH_MEM", Path(__file__).parent / "mem"))
JEV_URL = os.environ.get("JEV_URL", "http://127.0.0.1:8017/v1/systemone")
JEV_KEY = os.environ.get("JEV_API_KEY")
DUP_HI, DUP_LO = 0.80, 0.35   # cosine above -> yes, below -> no, between -> ask jev
JEV_HI, JEV_LO = 0.85, 0.05   # P(yes) above -> yes, below -> no, between -> unsure.
# JEV_LO is strict on purpose: on a 2026-12 check, jevos gave a true "is this evidence?"
# 0.13 and a false one 0.14, so a mid-low score must not be trusted as "no".

QUESTIONS = {  # (field names for a and b, instructions). Named fields + an explicit rule
    # scored far better than {"a","b"} in testing (entailment: 0.34 -> 0.86 true, 0.17 -> 0.02 false).
    "duplicate": (("claim_1", "claim_2"), "Do the two claims say essentially the same thing? Answer yes only if accepting one means accepting the other."),
    "relevant": (("question", "text"), "Is the text relevant to the question? Answer yes if it would help answer or test it."),
    "contradicts": (("a", "b"), "Does b contradict a, so that both cannot be true?"),  # named fields scored worse here
    "entails": (("premise", "hypothesis"), "Does the premise logically imply the hypothesis? Answer yes only if the hypothesis follows from the premise."),
}

_tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())


def _cos(a, b):
    ca, cb = Counter(_tok(a)), Counter(_tok(b))
    dot = sum(ca[w] * cb[w] for w in ca)
    na, nb = math.sqrt(sum(v * v for v in ca.values())), math.sqrt(sum(v * v for v in cb.values()))
    return dot / (na * nb) if na and nb else 0.0


def jev(state, instructions):
    """P(yes) from the decision model, or None if it isn't reachable."""
    body = {"model": "jev-latest", "state": state,
            "questions": {"q": {"type": "noul", "instructions": instructions}}}
    req = urllib.request.Request(JEV_URL, json.dumps(body).encode(),
                                 {"Content-Type": "application/json"})
    if JEV_KEY:
        req.add_header("Authorization", f"Bearer {JEV_KEY}")
    try:
        with urllib.request.urlopen(req, timeout=10) as r:
            return json.load(r)["answers"]["q"]["noul"]
    except Exception:
        return None


def _band(p, hi, lo):
    return "yes" if p >= hi else "no" if p <= lo else "unsure"


def ask(q, a, b):
    """q in QUESTIONS, or any yes/no question in plain words. Returns (answer, confidence)."""
    if q in ("duplicate", "relevant"):
        c = _cos(a, b)
        band = _band(c, DUP_HI, DUP_LO)
        # Low word overlap doesn't rule out a paraphrased duplicate, so only "yes" is trusted there.
        if band == "yes" or (band == "no" and q == "relevant"):
            return band, round(c, 3)
    (ka, kb), ins = QUESTIONS.get(q, (("a", "b"), q))
    p = jev({ka: a, kb: b}, ins)
    if p is None:
        return "unsure", 0.0
    return _band(p, JEV_HI, JEV_LO), round(p, 3)


def label(q, a, b, answer):
    """Record an LLM-decided answer: data for checking the gate's calibration."""
    with open(MEM / "gate_labels.jsonl", "a") as f:
        f.write(json.dumps({"q": q, "a": a, "b": b, "y": answer}) + "\n")


if __name__ == "__main__":
    if len(sys.argv) == 6 and sys.argv[1] == "label":
        label(*sys.argv[2:]); print("ok")
    elif len(sys.argv) == 4:
        ans, conf = ask(*sys.argv[1:])
        print(ans, conf)
    else:
        sys.exit("usage: gate.py {duplicate|relevant|contradicts|entails|'any yes/no question'} A B\n"
                 "       gate.py label Q A B yes|no")
