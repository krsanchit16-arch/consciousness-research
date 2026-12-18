#!/usr/bin/env python3
"""Cheap yes/no gate in front of the LLM. Answers yes / no / unsure.

Only 'unsure' needs an LLM call. Every LLM answer is logged to
mem/gate_labels.jsonl so a small probe can be trained on it later (distillation).

Backends, in order of preference:
  nli     - cross-encoder NLI model (needs sentence-transformers + model download).
            Handles: does A entail / contradict B?
  lexical - stdlib TF-IDF cosine. Good for duplicate / relevance checks.
            Cannot judge contradiction, so it returns 'unsure' for that.
"""
import json, math, os, re, sys
from collections import Counter
from pathlib import Path

MEM = Path(os.environ.get("RESEARCH_MEM", Path(__file__).parent / "mem"))
NLI_MODEL = os.environ.get("GATE_NLI_MODEL", "cross-encoder/nli-deberta-v3-xsmall")
DUP_HI, DUP_LO = 0.80, 0.35   # cosine above -> yes, below -> no, between -> unsure
NLI_CONF = 0.85               # NLI probability needed to answer without the LLM
os.environ.setdefault("HF_HUB_OFFLINE", "1")  # never download mid-call; fetch once with: gate.py fetch

_tok = lambda s: re.findall(r"[a-z0-9]+", s.lower())


def _cos(a, b):
    ca, cb = Counter(_tok(a)), Counter(_tok(b))
    dot = sum(ca[w] * cb[w] for w in ca)
    na, nb = math.sqrt(sum(v * v for v in ca.values())), math.sqrt(sum(v * v for v in cb.values()))
    return dot / (na * nb) if na and nb else 0.0


def _band(x):
    return "yes" if x >= DUP_HI else "no" if x <= DUP_LO else "unsure"


_nli = None
def _nli_scores(a, b):
    global _nli
    if _nli is None:
        try:
            from sentence_transformers import CrossEncoder
            _nli = CrossEncoder(NLI_MODEL)
        except Exception:
            _nli = False
    if not _nli:
        return None
    import numpy as np
    logits = _nli.predict([(a, b)])[0]
    p = np.exp(logits - logits.max()); p /= p.sum()
    return dict(zip(["contradiction", "entailment", "neutral"], p.tolist()))


def ask(q, a, b):
    """q in {duplicate, relevant, contradicts, entails}. Returns (answer, confidence)."""
    if q in ("duplicate", "relevant"):
        c = _cos(a, b)
        return _band(c), round(c, 3)
    s = _nli_scores(a, b)
    if s is None:
        return "unsure", 0.0
    key = "contradiction" if q == "contradicts" else "entailment"
    if s[key] >= NLI_CONF:
        return "yes", round(s[key], 3)
    if s[key] <= 1 - NLI_CONF:
        return "no", round(1 - s[key], 3)
    return "unsure", round(s[key], 3)


def label(q, a, b, answer):
    """Record an LLM-decided answer so the gate can be distilled later."""
    with open(MEM / "gate_labels.jsonl", "a") as f:
        f.write(json.dumps({"q": q, "a": a, "b": b, "y": answer}) + "\n")


if __name__ == "__main__":
    if sys.argv[1:] == ["fetch"]:
        from huggingface_hub import snapshot_download
        os.environ["HF_HUB_OFFLINE"] = "0"
        print(snapshot_download(NLI_MODEL))
    elif len(sys.argv) == 6 and sys.argv[1] == "label":
        label(*sys.argv[2:]); print("ok")
    elif len(sys.argv) == 4:
        ans, conf = ask(*sys.argv[1:])
        print(ans, conf)
    else:
        sys.exit("usage: gate.py {duplicate|relevant|contradicts|entails} TEXT_A TEXT_B\n"
                 "       gate.py label Q TEXT_A TEXT_B yes|no")
