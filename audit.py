#!/usr/bin/env python3
"""Programme audit: is the research converging, patching, or spinning?

Structural and longitudinal. Every number comes from the shape of mem/log over time,
not from a model's opinion of the content, so anyone can recompute it and get the same
answer. The six axes and why they are the right six: METRICS.md.

    python3 audit.py                # report
    python3 audit.py --json         # same numbers, machine-readable
    python3 audit.py --windows 6    # N equal windows instead of session gaps
"""
import json, re, statistics, sys
from collections import defaultdict

import bus

# Thresholds. Judgement calls, stated openly rather than hidden in a weighted sum.
T_CONTENT = 1.0    # testable predictions per new assumption (Lakatos: >1 buys more than it spends)
T_UNIFY = 1.0      # open problems closed per repair (>1 unifies, ~1 patches)
T_CLOSURE = 0.5    # challenges closed / opened (below this the programme accrues debt)
T_CHURN = 0.20     # share of the core newly contested in one window
T_BRIDGE = 0.30    # share of citation edges that cross fields
CORE_Q = 0.90      # the core is the top decile by load
GAP_S = 1800       # a quiet gap this long starts a new window
MIN_W = 15         # windows smaller than this are merged forward

ID = re.compile(r"\b[0-9a-f]{8}\b")
FALSIFIER = re.compile(r"fails if|forbids|rules out|would refute|falsifi|cannot be", re.I)
ASSUMPTION = re.compile(r"\bassum|\bposit\b|\bpostulat|add(?:s|ing)? a term|\bsuppose\b|\bstipulat", re.I)
MEASURE = re.compile(r"EEG|MEG|fMRI|\bLZ\b|\bPCI\b|\bPLV\b|\bHEP\b|wPLI|autocorrelation|\bACF\b"
                     r"|dose|hysteresis|dwell|occupancy|questionnaire|reaction time|\bRHI\b", re.I)
CONTROL = re.compile(r"confound|control(?:led|s|ling)?\b|matched|blinded|within-person"
                     r"|regress(?:ed|ion)? out|covary|placebo", re.I)
# Level 4 wants THIS prediction tied to a dataset or a run: our own experiment or simulation,
# or a real author-year citation. A bare 4-digit year is not evidence of anything.
DATA = re.compile(r"experiments/\S+\.py|mem/artifacts/|checked numerically|simulat(?:ed|ion)"
                  r"|\b[A-Z][A-Za-z-]+(?:\s+et al\.?|\+|\s+and\s+[A-Z][A-Za-z-]+)?,?\s*(?:19|20)\d{2}\b")
# Free parameters and named quantities. Subscripted identifiers (kappa_id, tau_m, N_c) matter
# most: bare Greek letters are all introduced in the first window and then say nothing.
SYMBOL = re.compile(r"[κλξσεμργΛζΓτωΔΩ]|\b[A-Za-z]_[A-Za-z0-9]{1,6}\b"
                    r"|\b(?:ODLRO|wPLI|PCI|rho0|tau_m|kappa|epsilon)\b")


# ---------- corpus ----------
def fields():
    """agent -> field. The roster if there is one, else agents.tsv, plus the human."""
    out = {"human": "human"}
    for name in ("mem/roster.tsv", "agents.tsv"):
        p = bus.MEM.parent / name
        if p.exists():
            for line in p.read_text().splitlines():
                r = line.split("\t")
                if len(r) >= 2 and not line.startswith("#"):
                    out.setdefault(r[0], r[1])
    return out


def corpus():
    """Messages, claims, citation graph and per-claim load. Funder bookkeeping excluded."""
    claims, msgs = bus.ledger()
    msgs = {i: m for i, m in msgs.items() if m["from"] not in ("funder", bus.VERIFIER)}
    claims = {i: c for i, c in claims.items() if i in msgs}
    cites = {i: {v for v in (set(m["refs"]) | set(ID.findall(m["text"])))
                 if v in msgs and v != i and msgs[v]["t"] < m["t"]} for i, m in msgs.items()}
    cited_by = defaultdict(set)
    for u, vs in cites.items():
        for v in vs:
            cited_by[v].add(u)
    load = {}
    for c in claims:                      # how many claims rest on this one, transitively
        seen, stack = set(), [c]
        while stack:
            for u in cited_by[stack.pop()]:
                if u not in seen:
                    seen.add(u)
                    stack.append(u)
        load[c] = sum(1 for u in seen if u in claims)
    return claims, msgs, cites, load


def windows(msgs, n=None):
    """(t0, t1) spans: N equal slices if asked, else one per working session."""
    ts = sorted(m["t"] for m in msgs.values())
    if n:
        step = max(1, len(ts) // n)
        cuts = [ts[i] for i in range(0, len(ts), step)][:n]
    else:
        cuts = [ts[0]] + [b for a, b in zip(ts, ts[1:]) if b - a > GAP_S]
    cuts.append(ts[-1] + 1)
    spans, start = [], cuts[0]
    for end in cuts[1:]:                  # merge any window too small to say anything
        if sum(1 for t in ts if start <= t < end) >= MIN_W or end == cuts[-1]:
            spans.append((start, end))
            start = end
    return spans


def challenge_events(claims, msgs):
    """(t_open, t_close|None, claim_id) for every challenge, from the resolve protocol."""
    out = []
    for cid, c in claims.items():
        for ch, done in c["chal"].items():
            if ch not in msgs:
                continue
            close = None
            if done:
                close = min((m["t"] for m in msgs.values() if m["kind"] == "resolve"
                             and len(m["refs"]) == 2 and m["refs"][1] == ch), default=None)
            out.append((msgs[ch]["t"], close, cid))
    return out


def ladder(text):
    """Where a prediction sits: 0 stated, 1 falsifier, 2 measure, 3 controlled, 4 data."""
    lvl = 0
    if FALSIFIER.search(text):
        lvl = 1
    if MEASURE.search(text):
        lvl = max(lvl, 2)
    if CONTROL.search(text):
        lvl = max(lvl, 3)
    if DATA.search(text):
        lvl = max(lvl, 4)
    return lvl


# ---------- the six axes ----------
def measure(span, claims, msgs, cites, load, fld, chals, seen_symbols):
    t0, t1 = span
    inw = [m for m in msgs.values() if t0 <= m["t"] < t1]
    new_claims = [m for m in inw if m["kind"] in ("claim", "prediction")]
    preds = [m for m in new_claims if m["kind"] == "prediction"]

    # 1. content growth: testable new predictions per new assumption
    fresh = {s for m in inw for s in SYMBOL.findall(m["text"])} - seen_symbols
    assumptions = [m for m in new_claims
                   if ASSUMPTION.search(m["text"]) or (set(SYMBOL.findall(m["text"])) & fresh)]
    testable = [m for m in preds if FALSIFIER.search(m["text"])]
    content = len(testable) / max(1, len(assumptions))

    # 2. repair quality: open problems closed per repair, and parameters spent doing it.
    # A repair addresses a claim only if that claim was under an OPEN challenge at the time.
    by_claim = defaultdict(list)
    for o, cl, ci in chals:
        by_claim[ci].append((o, cl))
    open_at = lambda v, t: any(o < t and (cl is None or cl > t) for o, cl in by_claim[v])
    repairs, addressed, spent = [], [], 0
    for m in inw:
        if m["kind"] not in ("resolve", "claim", "prediction", "evidence"):
            continue
        hit = {v for v in cites[m["id"]] if v in claims and open_at(v, m["t"])}
        if hit:
            repairs.append(m)
            addressed.append(len(hit))
            spent += len(set(SYMBOL.findall(m["text"])) & fresh)
    unify = statistics.mean(addressed) if addressed else 0.0
    param_cost = spent / max(1, len(repairs))

    # 3. core stability: churn in the load-bearing set, and how much load sits under a challenge
    ranked = sorted(load.values())
    cut = ranked[int(CORE_Q * (len(ranked) - 1))] if ranked else 0
    core = {i for i, v in load.items() if v >= cut and v > 0}
    hit_core = {ci for o, cl, ci in chals if t0 <= o < t1 and ci in core}
    churn = len(hit_core) / max(1, len(core))
    open_now = {ci for o, cl, ci in chals if o < t1 and (cl is None or cl >= t1)}
    mass = sum(load[i] for i in open_now) / max(1, sum(load.values()))

    # 4. closure: paying challenge debt, and whether it stays paid
    opened = [c for c in chals if t0 <= c[0] < t1]
    closed = [c for c in chals if c[1] and t0 <= c[1] < t1]
    # Fraction of the debt actually retired, not closed/opened: a window that closes 46 and opens 2
    # is not "2300% closure". The denominator is everything that was closable in the window -- the
    # backlog carried in plus what was opened inside it -- so this is bounded by 1.
    carried = len([1 for o, cl, ci in chals if o < t0 and (cl is None or cl >= t0)])
    closure = len(closed) / max(1, carried + len(opened))
    backlog = len([1 for o, cl, ci in chals if o < t1 and (cl is None or cl >= t1)])
    reopened = sum(1 for o, cl, ci in chals if t0 <= o < t1
                   and any(c2 and c2 < o for o2, c2, ci2 in chals if ci2 == ci))
    age = [(t1 - o) / 3600 for o, cl, ci in chals if o < t1 and (cl is None or cl >= t1)]

    # 5. consilience: do the dots connect across fields, or only within one?
    # Only agent-to-agent edges: the human seeded the theory, so citing it is not
    # interdisciplinary work and must not be counted as a bridge.
    edges = [(m["id"], v) for m in inw for v in cites[m["id"]]
             if m["from"] != "human" and msgs[v]["from"] != "human"]
    cross = [1 for u, v in edges if fld.get(msgs[u]["from"]) != fld.get(msgs[v]["from"])]
    bridge = len(cross) / max(1, len(edges))
    sup_by = defaultdict(set)   # supports as they stood at the end of this window, not today
    for m in msgs.values():
        if m["kind"] == "support" and m["t"] < t1:
            for v in m["refs"]:
                if v in claims and msgs[v]["from"] != m["from"]:
                    sup_by[v].add(m["from"])
    spread = [len({fld.get(claims[i]["from"])} | {fld.get(s) for s in sup_by[i]})
              for i in core if claims[i]["t"] < t1]
    core_fields = statistics.mean(spread) if spread else 0.0

    # 6. grounding: where this window's predictions sit on the testability ladder
    rungs = [ladder(m["text"]) for m in preds]
    grounding = statistics.mean(rungs) if rungs else 0.0

    seen_symbols |= fresh
    return {"msgs": len(inw), "claims": len(new_claims), "preds": len(preds),
            "content": content, "testable": len(testable), "assumptions": len(assumptions),
            "unify": unify, "repairs": len(repairs), "param_cost": param_cost,
            "churn": churn, "core": len(core), "mass": mass,
            "closure": closure, "opened": len(opened), "closed": len(closed), "backlog": backlog,
            "reopened": reopened, "open_age_h": statistics.median(age) if age else 0.0,
            "bridge": bridge, "core_fields": core_fields,
            "grounding": grounding, "rungs": rungs}


def verdict(ws):
    """A decision table, not an average: incommensurable axes should not be summed."""
    if not ws:
        return "no data", []
    last, prior = ws[-1], ws[:-1]
    prev = prior[-1] if prior else last     # trends are a direction, so compare with the window before
    flags, why = [], []
    growing = last["content"] >= T_CONTENT
    repairing = (last["unify"] >= T_UNIFY and last["closure"] >= T_CLOSURE
                 and last["backlog"] <= prev["backlog"])
    settling = last["churn"] <= T_CHURN and last["mass"] <= prev["mass"] + 0.02
    busy = last["claims"] >= 5

    if not busy:
        v = "stalled"
        why.append(f"only {last['claims']} new claims in the last window")
    elif growing and repairing and settling:
        v = "progressive"
        why += [f"content {last['content']:.1f} new testable predictions per assumption",
                f"each repair closes {last['unify']:.1f} open problems",
                f"core churn {last['churn']:.0%}, contested load {last['mass']:.0%}"]
    elif growing and not repairing:
        v = "fragmenting"
        why += [f"content is growing ({last['content']:.1f}) but closure is {last['closure']:.0%}",
                f"backlog {last['backlog']} open challenges, "
                f"{last['opened'] - last['closed']:+d} this window",
                f"{last['mass']:.0%} of the theory's load sits under an open challenge"]
    elif not growing and last["param_cost"] > 0.5:
        v = "degenerating"
        why += [f"content {last['content']:.1f} below 1: patching faster than predicting",
                f"each repair spends {last['param_cost']:.1f} new parameters"]
    elif not growing:
        v = "consolidating"
        why += [f"little new content ({last['content']:.1f}) but repairs are holding",
                f"closure {last['closure']:.0%}, backlog {last['backlog']}"]
    else:
        v = "mixed"
        why.append("axes disagree; read the table")

    if last["bridge"] < T_BRIDGE:
        flags.append(f"siloed: only {last['bridge']:.0%} of citations cross fields")
    if last["grounding"] <= prev["grounding"] and last["preds"]:
        flags.append(f"ungrounded: predictions are not climbing the ladder "
                     f"({prev['grounding']:.1f} -> {last['grounding']:.1f} of 4)")
    if last["reopened"]:
        flags.append(f"churn: {last['reopened']} settled claims reopened")
    if last["open_age_h"] > 24:
        flags.append(f"stale debt: median open challenge is {last['open_age_h']:.0f}h old")
    return v, why + flags


def report(ws, claims, load, fld, as_json=False):
    if as_json:
        v, why = verdict(ws)
        print(json.dumps({"verdict": v, "notes": why, "windows": ws}, indent=1, default=list))
        return
    rows = [("messages", "msgs", "{:.0f}"), ("new claims", "claims", "{:.0f}"),
            ("1 content  (>1 good)", "content", "{:.2f}"),
            ("  testable predictions", "testable", "{:.0f}"),
            ("  new assumptions", "assumptions", "{:.0f}"),
            ("2 unification (>1 good)", "unify", "{:.2f}"),
            ("  parameters per repair", "param_cost", "{:.2f}"),
            ("3 core churn (low good)", "churn", "{:.0%}"),
            ("  contested load", "mass", "{:.0%}"),
            ("4 closure    (>50% good)", "closure", "{:.0%}"),
            ("  challenges opened/closed", None, None),
            ("  open backlog (want ↓)", "backlog", "{:.0f}"),
            ("5 cross-field citations", "bridge", "{:.0%}"),
            ("  fields per core claim", "core_fields", "{:.2f}"),
            ("6 grounding  (0-4, up)", "grounding", "{:.2f}")]
    w = len(ws)
    print(f"\nPROGRAMME AUDIT · {len(claims)} claims · {w} windows (oldest first)\n")
    print(f"{'':26}" + "".join(f"{'w'+str(i+1):>10}" for i in range(w)))
    for label, key, fmt in rows:
        if key is None:
            cells = "".join(f"{str(x['opened'])+'/'+str(x['closed']):>10}" for x in ws)
        else:
            cells = "".join(f"{fmt.format(x[key]):>10}" for x in ws)
        print(f"{label:26}{cells}")
    allr = [r for x in ws for r in x["rungs"]]
    if allr:
        hist = {i: allr.count(i) for i in range(5)}
        print(f"\ntestability ladder (all predictions): " +
              "  ".join(f"{k}:{v}" for k, v in hist.items()) +
              "   [0 stated 1 falsifier 2 measure 3 controlled 4 data]")
    top = sorted(((v, i) for i, v in load.items() if claims[i]["open_ch"]), reverse=True)[:5]
    if top:
        print("\nheaviest contested claims (load = claims resting on it):")
        for v, i in top:
            print(f"  {i} load {v:3d}  {fld.get(claims[i]['from'], '?'):12} {claims[i]['text'][:92]}")
    v, why = verdict(ws)
    print(f"\nVERDICT: {v.upper()}")
    for line in why:
        print(f"  - {line}")
    print()


def main():
    n = int(sys.argv[sys.argv.index("--windows") + 1]) if "--windows" in sys.argv else None
    claims, msgs, cites, load = corpus()
    fld, chals, seen = fields(), None, set()
    chals = challenge_events(claims, msgs)
    ws = [measure(s, claims, msgs, cites, load, fld, chals, seen) for s in windows(msgs, n)]
    report(ws, claims, load, fld, "--json" in sys.argv)


if __name__ == "__main__":
    main()
