#!/usr/bin/env python3
"""Shared memory + message bus for parallel research agents. Stdlib only.

Design (see ARCHITECTURE.md):
  - Each agent appends ONLY to mem/log/<agent>.jsonl  -> no locks, no write contention.
  - The union of all logs is a grow-only set; every view (ledger, digest, score)
    is a pure function of it -> every agent computes the same state, no coordinator.
  - Tasks are claimed by atomic rename (first rename wins), with a lease timeout.
  - Big content lives in mem/artifacts/<hash>.md; messages carry only the pointer.
"""
import argparse, hashlib, json, os, re, sys, time
from pathlib import Path

MEM = Path(os.environ.get("RESEARCH_MEM", Path(__file__).parent / "mem"))
KINDS = ["claim", "evidence", "support", "challenge", "resolve", "question", "answer", "note", "prediction",
         "proof", "verified", "measure", "replicated"]
MAX_TEXT = 400        # hard cap per message: forces compression
DIGEST_CHARS = 8000   # ~2k tokens: the only thing agents must read each cycle
MAX_CLAIMS = 30       # claim lines in the digest: contested first, then newest
LEASE_S = 1800        # a taken task can be stolen after 30 min
SUPPORT_K = 2         # supports from distinct agents needed for "supported"
VERIFIER = "verifier"      # the only author whose "verified" messages the ledger honours
LEGACY = json.loads((Path(__file__).parent / "legacy_verdicts.json").read_text())
REPLICATOR = "replicator"  # likewise for "replicated": a machine re-ran the analysis


def _logs():
    for f in sorted((MEM / "log").glob("*.jsonl")):
        for line in f.read_text().splitlines():
            if line.strip():
                yield json.loads(line)


def post(agent, kind, text, refs=(), tags=(), ptr=None):
    if kind not in KINDS:
        sys.exit(f"kind must be one of {KINDS}")
    if kind == "verified" and os.environ.get("BUS_VERIFIER") != "1":
        sys.exit("only verify.py may post 'verified'; post a 'proof' and let the machine judge it")
    if kind == "replicated" and os.environ.get("BUS_REPLICATOR") != "1":
        sys.exit("only replicate.py may post 'replicated'; post a 'measure' and let the machine re-run it")
    if kind == "resolve" and len(refs) == 2:
        # Three agents once closed the same challenge in one round, unaware of each other. Nobody
        # can see another's work in flight, so the check belongs at the write, not in the digest.
        c = ledger()[0].get(refs[0])
        if c and c["chal"].get(refs[1]) is True:
            sys.exit(f"{refs[1]} is already resolved. Spend the turn on something else.")
    if len(text) > MAX_TEXT:
        sys.exit(f"text is {len(text)} chars; max {MAX_TEXT}. Compress it, or put detail in an artifact.")
    msg = {"id": hashlib.sha1(f"{agent}{time.time_ns()}{text}".encode()).hexdigest()[:8],
           "t": time.time(), "from": agent, "kind": kind, "text": text,
           "refs": list(refs), "tags": list(tags)}
    if ptr:
        msg["ptr"] = ptr
    with open(MEM / "log" / f"{agent}.jsonl", "a") as f:
        f.write(json.dumps(msg) + "\n")
    return msg["id"]


def artifact(path):
    data = Path(path).read_bytes()
    h = hashlib.sha1(data).hexdigest()[:10]
    (MEM / "artifacts" / f"{h}.md").write_bytes(data)
    return f"mem/artifacts/{h}.md"


def ledger():
    """Fold the log into claim states. Deterministic: same logs -> same ledger everywhere."""
    claims, msgs = {}, {}
    for m in sorted(_logs(), key=lambda m: m["t"]):
        msgs[m["id"]] = m
        if m["kind"] in ("claim", "prediction"):
            claims[m["id"]] = {**m, "sup": set(), "chal": {}, "ev": [], "proofs": [], "proof": None,
                               "refuted": None, "measures": [], "data": None, "test": None}
    for m in msgs.values():
        for r in m["refs"]:
            c = claims.get(r)
            if not c:
                continue
            if m["kind"] == "support" and m["from"] != c["from"]:
                c["sup"].add(m["from"])
            elif m["kind"] == "evidence":
                c["ev"].append(m["id"])
            elif m["kind"] == "challenge":
                c["chal"][m["id"]] = False
            elif m["kind"] == "proof":
                c["proofs"].append(m["id"])
            elif m["kind"] == "measure":
                c["measures"].append(m["id"])
    for m in msgs.values():  # a 'resolve' refs [claim_id, challenge_id]
        if m["kind"] == "resolve" and len(m["refs"]) == 2 and m["refs"][0] in claims:
            ch = claims[m["refs"][0]]["chal"]
            if m["refs"][1] in ch:
                ch[m["refs"][1]] = True
    # a 'verified' refs [claim_id, proof_msg_id]; only the verifier's own log counts.
    # The proof message says which way it cuts: tag 'refutes' proves the negation.
    # In time order, and a later verdict overrides an earlier one: a proof file that stops
    # compiling must stop counting. Without this an accepted proof could be edited afterwards
    # and the claim would keep its status over a file that no longer checks.
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if (m["kind"] == "verified" and m["from"] == VERIFIER
                and len(m["refs"]) == 2 and m["refs"][0] in claims):
            way = "refuted" if "refutes" in msgs.get(m["refs"][1], {}).get("tags", []) else "proof"
            claims[m["refs"][0]][way] = m.get("ptr") if "ok" in m["tags"] else None
    # a 'replicated' refs [claim_id, measure_msg_id]; only the replicator's own log counts.
    # It does not change status: re-running an analysis says the number is real, not that the
    # claim is true. It records that the claim rests on data a machine reproduced.
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if (m["kind"] == "replicated" and m["from"] == REPLICATOR
                and len(m["refs"]) == 2 and m["refs"][0] in claims):
            c = claims[m["refs"][0]]
            c["data"] = m.get("ptr") if "ok" in m["tags"] else None
            # The one exception: a prediction that failed its own stated test is refuted. The
            # script computes the verdict and the machine re-ran the script. A failure sticks:
            # editing the analysis afterwards cannot undo it, only a new prediction can.
            v = next((t[8:] for t in m["tags"] if t.startswith("verdict:")), LEGACY.get(m["refs"][1]))
            if v and "ok" in m["tags"] and c["kind"] == "prediction" and c["test"] != "failed":
                c["test"] = v
    for c in claims.values():
        open_ch = [k for k, done in c["chal"].items() if not done]
        c["open_ch"] = open_ch
        c["status"] = ("refuted" if c["refuted"] or c["test"] == "failed" else
                       "contested" if open_ch else
                       "proved" if c["proof"] else
                       "supported" if len(c["sup"]) >= SUPPORT_K else "proposed")
    return claims, msgs


def failed_tests(claims):
    """Predictions that failed their own test, newest first, each with the claims it cites:
    those are what the failure counts against. Returns [(prediction, [claim ids])]."""
    out = []
    for c in sorted(claims.values(), key=lambda c: -c["t"]):
        if c["test"] == "failed":
            cited = dict.fromkeys(list(c["refs"]) + re.findall(r"\b[0-9a-f]{8}\b", c["text"]))
            out.append((c, [i for i in cited if i in claims and i != c["id"]]))
    return out


def replicated_measures():
    """Ids of 'measure' messages the replicator accepted. fund.py reads this."""
    _, msgs = ledger()
    ok = {}
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["kind"] == "replicated" and m["from"] == REPLICATOR and len(m["refs"]) == 2:
            ok[m["refs"][1]] = "ok" in m["tags"]      # the last verdict is the verdict
    return {k for k, v in ok.items() if v}


def proved_proofs():
    """Ids of 'proof' messages the verifier accepted. fund.py reads this."""
    _, msgs = ledger()
    ok = {}
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["kind"] == "verified" and m["from"] == VERIFIER and len(m["refs"]) == 2:
            ok[m["refs"][1]] = "ok" in m["tags"]      # the last verdict is the verdict
    return {k for k, v in ok.items() if v}


def unread(agent, tags=None, limit=15):
    """Oldest `limit` messages since this agent's cursor, from others, that reply to its
    messages or match its tags. The cursor moves only past what was returned, so a
    backlog drains over later cycles instead of being skipped. Returns (msgs, n_left)."""
    cur_f = MEM / "cursors" / f"{agent}.json"
    since = json.loads(cur_f.read_text())["t"] if cur_f.exists() else 0
    claims, msgs = ledger()
    mine = {i for i, m in msgs.items() if m["from"] == agent}
    out = []
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["t"] <= since or m["from"] == agent:
            continue
        hits_me = bool(mine & set(m["refs"]))
        on_topic = not tags or bool(set(tags) & set(m["tags"]))
        if hits_me or on_topic:
            out.append(m)
    shown = out[:limit]
    if shown:
        cur_f.write_text(json.dumps({"t": shown[-1]["t"]}))
    return shown, len(out) - len(shown)


def fmt(m):
    r = f" ->{','.join(m['refs'])}" if m["refs"] else ""
    p = f" [{m['ptr']}]" if m.get("ptr") else ""
    return f"{m['id']} {m['from']} {m['kind']}{r}: {m['text']}{p}"


def _data_line():
    """One standing line about the only number that has never moved. Four runs in, nothing in
    this theory rests on a measurement anyone outside the panel made."""
    claims, msgs = ledger()
    n = sum(1 for c in claims.values() if c["data"])
    tried = sum(1 for m in msgs.values() if m["kind"] == "measure")
    if n:
        return f"## Claims resting on replicated data: {n} (of {len(claims)})"
    return (f"## Claims resting on replicated data: 0 of {len(claims)}. {tried} attempted. "
            "Nothing here has been checked against data anyone outside this panel collected. "
            "See 'Measuring things' in your program; it pays more than anything else on the board.")


def _open_questions(agent, n=6):
    """The standing bank, worst-answered first, both sections interleaved so the physics half
    is never crowded out. Rotated per agent: eight agents each see a different slice, so the
    whole bank is in front of the team every cycle without anyone coordinating. Deterministic
    per agent, like every other view. Imported late: questions.py imports bus."""
    try:
        import questions
        qs = questions.status()
        by_sec = {}
        for q in sorted(qs.values(), key=lambda q: (questions.RANK[q["label"]], q["rung"], q["id"])):
            by_sec.setdefault(q["section"], []).append(q)
        rows = [q for tup in zip(*by_sec.values()) for q in tup]      # one from each section, in turn
        if not rows:
            return []
        off = int(hashlib.sha1(agent.encode()).hexdigest(), 16) % len(rows)
        rows = (rows + rows)[off:off + n]
        return [f"{q['id']} [{q['label']}/r{q['rung']}] {q['q'][:100]}" for q in rows]
    except Exception:
        return []


def digest(agent, tags=None):
    claims, _ = ledger()
    order = {"refuted": 0, "contested": 1, "proposed": 2, "supported": 3, "proved": 4}
    msgs, left = unread(agent, tags)
    lines = ["# DIGEST", "## Open tasks (`bus.py task-take`)"]
    lines += [p.stem + (f" (for {','.join(sorted(_task_for(p)))})" if _task_for(p) else "")
              for p in sorted((MEM / "tasks" / "open").glob("*.md"))] or ["(none)"]
    failed = failed_tests(claims)
    if failed:
        lines.append(f"## Failed tests: {len(failed)}. Newest first, with the claims they count against")
        lines += [f"{c['id']} (against {','.join(up) or 'no cited claim'}) {c['text'][:90]}" for c, up in failed[:5]]
    lines.append(f"## Unread for {agent}" + (f" ({left} more next cycle)" if left else ""))
    lines += [fmt(m) for m in msgs] or ["(none)"]
    lines.append(_data_line())
    lines.append("## Questions the theory has not answered (`questions.py`; answer with --kind answer --refs <qid> <claim>)")
    lines += _open_questions(agent) or ["(none left)"]
    lines.append("## Claims (status|supports|open challenges; full text: `bus.py show <id>`)")
    # a failed test has its own section above; here it must not crowd out contested claims
    ranked = sorted(claims.values(), key=lambda c: (2 if c["test"] == "failed" else order[c["status"]], -c["t"]))
    for c in ranked[:MAX_CLAIMS]:
        d = " [data]" if c["data"] else ""
        lines.append(f"{c['id']} [{c['status'][0]}|{len(c['sup'])}|{len(c['open_ch'])}]{d} {c['text'][:90]}")
    if len(ranked) > MAX_CLAIMS:
        lines.append(f"(+{len(ranked) - MAX_CLAIMS} older; `bus.py theory` lists supported ones)")
    s = "\n".join(lines)
    return s if len(s) <= DIGEST_CHARS else s[:DIGEST_CHARS] + "\n...(truncated; use `bus.py show <id>`)"


def _task_for(p):
    first = p.read_text().split("\n", 1)[0]
    return set(first[4:].strip().split(",")) if first.startswith("for:") else set()


def task_new(name, body, for_=()):
    """for_: specialist tags this task is meant for (empty = anyone)."""
    p = MEM / "tasks" / "open" / f"{name}.md"
    p.write_text((f"for:{','.join(for_)}\n" if for_ else "") + body)
    return p.stem


def task_take(agent, tags=()):
    """Pull-based work: first atomic rename wins. Stale leases are stolen.
    Takes a task meant for one of the agent's tags first, then one meant for anyone."""
    now = time.time()
    for p in sorted((MEM / "tasks" / "taken").glob("*.md")):
        if now - p.stat().st_mtime > LEASE_S:
            try:
                os.rename(p, MEM / "tasks" / "open" / (p.stem.rsplit("@", 1)[0] + ".md"))
            except FileNotFoundError:
                pass
    tasks = sorted((MEM / "tasks" / "open").glob("*.md"))
    tasks = [t for t in tasks if _task_for(t) & set(tags)] + [t for t in tasks if not _task_for(t)]
    for p in tasks:
        dst = MEM / "tasks" / "taken" / f"{p.stem}@{agent}.md"
        try:
            os.rename(p, dst)
            os.utime(dst)  # the lease starts now (rename keeps the old mtime)
            return f"{p.stem}\n{dst.read_text()}"
        except FileNotFoundError:
            continue
    return "(no open tasks for you)"


def task_done(agent, name):
    src = MEM / "tasks" / "taken" / f"{name}@{agent}.md"
    (MEM / "tasks" / "done").mkdir(parents=True, exist_ok=True)
    os.rename(src, MEM / "tasks" / "done" / src.name)


def score():
    """The theory's 'val_bpb': a cheap scalar to watch over time. Higher is better."""
    claims, _ = ledger()
    n = len(claims) or 1
    sup = sum(c["status"] == "supported" for c in claims.values())
    con = sum(c["status"] == "contested" for c in claims.values())
    preds = sum(c["kind"] == "prediction" for c in claims.values())
    prv = sum(c["status"] == "proved" for c in claims.values())
    ref = sum(c["status"] == "refuted" for c in claims.values())
    bad = sum(bool(c["refuted"]) for c in claims.values())   # a failed test costs no health: else nobody tests
    return {"claims": len(claims), "supported": sup, "proved": prv, "contested": con,
            "refuted": ref, "predictions": preds, "health": round((sup + prv - con - bad) / n, 3)}


def theory_md():
    """Materialized current theory: supported claims only. Generated, never hand-edited."""
    claims, _ = ledger()
    out = ["# THEORY_CURRENT (generated from ledger; do not edit)\n"]
    for c in sorted(claims.values(), key=lambda c: c["t"]):
        if c["status"] in ("supported", "proved"):
            tag = f"machine-checked: {c['proof']}" if c["proof"] else f"supports: {', '.join(sorted(c['sup']))}"
            out.append(f"- **{c['id']}** {c['text']}  _({tag})_")
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    p = sp.add_parser("post"); p.add_argument("agent"); p.add_argument("kind"); p.add_argument("text")
    p.add_argument("--refs", default=""); p.add_argument("--tags", default=""); p.add_argument("--ptr")
    p = sp.add_parser("artifact"); p.add_argument("path")
    p = sp.add_parser("digest"); p.add_argument("agent"); p.add_argument("--tags", default="")
    p = sp.add_parser("show"); p.add_argument("id")
    p = sp.add_parser("task-new"); p.add_argument("name"); p.add_argument("body"); p.add_argument("--for", dest="for_", default="")
    p = sp.add_parser("task-take"); p.add_argument("agent"); p.add_argument("--tags", default="")
    p = sp.add_parser("task-done"); p.add_argument("agent"); p.add_argument("name")
    sp.add_parser("score"); sp.add_parser("theory")
    a = ap.parse_args()
    split = lambda s: [x for x in s.split(",") if x]
    if a.cmd == "post":
        print(post(a.agent, a.kind, a.text, split(a.refs), split(a.tags), a.ptr))
    elif a.cmd == "artifact":
        print(artifact(a.path))
    elif a.cmd == "digest":
        print(digest(a.agent, split(a.tags)))
    elif a.cmd == "show":
        claims, msgs = ledger()
        m = msgs[a.id]
        print(fmt(m))
        for x in msgs.values():
            if a.id in x["refs"]:
                print("  " + fmt(x))
    elif a.cmd == "task-new":
        print(task_new(a.name, a.body, split(a.for_)))
    elif a.cmd == "task-take":
        print(task_take(a.agent, split(a.tags)))
    elif a.cmd == "task-done":
        task_done(a.agent, a.name)
    elif a.cmd == "score":
        print(json.dumps(score()))
    elif a.cmd == "theory":
        (Path(__file__).parent / "THEORY_CURRENT.md").write_text(theory_md())
        print("wrote THEORY_CURRENT.md")


if __name__ == "__main__":
    main()
