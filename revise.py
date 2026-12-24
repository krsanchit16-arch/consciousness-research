#!/usr/bin/env python3
"""Rewrite the theory after a run, and repoint the panel at the new version. Automatic.

Run 3 ended with the theory still saying what run 2 had concluded, and the next version only
got written because the human asked. That is a bottleneck with a person in it. fund.py now
calls `revise.py run` when a run ends, so vN+1 exists before the next run starts and the
agents read it without anyone wiring anything.

Three steps, deliberately separated by what can be trusted:

  bundle  gathers the run's settled material from mem/log -- deterministic, no model, and
          recomputable by anyone from the same logs.
  write   one capped `claude -p` call turns the bundle plus vN into vN+1. The only step that
          needs judgement, and the only one that can fail in an interesting way.
  wire    rewrites the version references in program.md -- deterministic, and done ONLY after
          the new file passes its checks. A failed write leaves the panel pointing at vN,
          which is wrong but current, rather than at a file that is missing or half-written.

    python3 revise.py run        # all three, then commit
    python3 revise.py bundle     # just the source, to stdout
    python3 revise.py status
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

import audit, bus, questions

ROOT = Path(__file__).parent
POINTERS = [ROOT / "program.md"]       # files naming the working version in prose
MIN_CHARS = 4000                       # a plausible theory document; below this something went wrong
NEED = ["## ", "predict"]              # crude floor: it must have sections and mention predictions
CFG = json.loads((ROOT / "funding.json").read_text()).get(
    "revise", {"usd": 4.0, "models": ["claude-opus-5-6", "claude-fable-5-2"]})


def versions():
    out = []
    for p in ROOT.glob("THEORY_v*.md"):
        m = re.fullmatch(r"THEORY_v(\d+)\.md", p.name)
        if m:
            out.append((int(m[1]), p))
    return sorted(out)


def current():
    vs = versions()
    return vs[-1] if vs else (1, ROOT / "THEORY.md")


def bundle(since=None):
    """Everything the next version should be written from, in one deterministic document."""
    n, cur = current()
    since = since if since is not None else int(cur.stat().st_mtime)
    claims, msgs = bus.ledger()
    new = lambda m: m["t"] >= since

    L = [f"# Source for THEORY_v{n + 1}, built {time.strftime('%Y-%m-%d')} from mem/log",
         f"Material posted since THEORY_v{n}.md was written ({time.strftime('%Y-%m-%d', time.localtime(since))}).",
         "", "## Verdict of the structural audit", "```"]
    a = subprocess.run([sys.executable, str(ROOT / "audit.py"), "--json"], cwd=ROOT,
                       capture_output=True, text=True)
    try:
        j = json.loads(a.stdout)
        L += [f"verdict: {j['verdict']}"] + [f"  - {w}" for w in j["notes"]]
        last = j["windows"][-1] if j["windows"] else {}
        L += [f"  {k}: {v}" for k, v in sorted(last.items()) if not isinstance(v, (list, dict))]
    except (ValueError, KeyError, IndexError, TypeError):
        # Unattended: a broken audit must degrade the bundle, not abort the revision.
        L.append("(audit did not report; treat the axes as unknown rather than fine)")
    L.append("```")

    L += ["", "## Questions the bank asked and how they stand",
          "The target line is the bar. Do not record a story as an answer.", ""]
    qs = questions.status()
    for q in qs.values():
        who = ",".join(q["by"]) or "-"
        L.append(f"- {q['id']} [{q['label']}/rung {q['rung']}] {q['name']}: {q['q']}")
        if q["answers"]:
            for aid in q["answers"]:
                L.append(f"    answer {aid} by {msgs[aid]['from']}: {msgs[aid]['text']}")
            L.append(f"    resting on: {', '.join(q['claims']) or 'nothing'}")
    for sec, (named, checked, tot) in questions.coverage(qs).items():
        L.append(f"coverage ({sec}): {named}/{tot} answered naming a measurement, "
                 f"of which {checked} rest on data a machine reproduced. Report both; the first "
                 f"number is about wording, only the second is about reality.")

    def block(title, rows, note=""):
        L.extend(["", f"## {title}", note] if note else ["", f"## {title}"])
        L.extend(rows or ["(none)"])

    block("Machine-checked proofs (the kernel accepted these; they are not opinions)",
          [f"- {c['id']} PROVED [{c['proof']}] {c['text']}" for c in claims.values() if c["proof"]])
    block("Machine-checked refutations (settled, and settled false -- remove or rewrite these)",
          [f"- {c['id']} REFUTED [{c['refuted']}] {c['text']}" for c in claims.values() if c["refuted"]])
    tests = [c for c in claims.values() if c["test"]]
    told = lambda c: next((msgs[i]["text"] for i in reversed(c["measures"])), "")
    block("Predictions that FAILED their own test on real data",
          [f"- {c['id']} ({c['from']}) {c['text']}\n    result: {told(c)}\n    counts against: "
           + ("; ".join(f"{i} [{claims[i]['status']}] {claims[i]['text'][:160]}" for i in up) or "no cited claim")
           for c, up in bus.failed_tests(claims)],
          f"{len(tests)} tested: " + ", ".join(f"{sum(c['test'] == v for c in tests)} {v}"
                                               for v in ("held", "failed", "void")) + ".")
    block("Predictions that HELD on real data",
          [f"- {c['id']} ({c['from']}) {c['text']}\n    result: {told(c)}" for c in tests if c["test"] == "held"])
    block("Newly supported by peers",
          [f"- {c['id']} ({c['from']}, {len(c['sup'])} supports) {c['text']}"
           for c in claims.values() if new(c) and c["status"] == "supported"])
    block("Still contested at the end of the run (open challenge, unresolved)",
          [f"- {c['id']} ({c['from']}) {c['text']}\n    open: " +
           "; ".join(msgs[k]['text'][:160] for k in c["open_ch"])
           for c in claims.values() if c["status"] == "contested"])

    res = []
    for m in sorted((m for m in msgs.values() if m["kind"] == "resolve" and new(m)), key=lambda m: m["t"]):
        if len(m["refs"]) == 2 and m["refs"][0] in claims:
            ch = msgs.get(m["refs"][1], {})
            res.append(f"- claim {m['refs'][0]}: {claims[m['refs'][0]]['text'][:200]}\n"
                       f"    objection ({ch.get('from','?')}): {ch.get('text','')[:200]}\n"
                       f"    resolution ({m['from']}): {m['text'][:260]}")
    block("Resolutions -- what the panel actually settled", res,
          "Each is a change to the theory, not a note about it. Where a resolution narrowed a\n"
          "claim, the narrower version is what the next theory says.")

    same = {}
    for m in msgs.values():
        if m["kind"] == "resolve" and len(m["refs"]) == 2:
            same.setdefault(m["refs"][1], []).append(m)
    block("Contradictions -- one challenge closed more than once, in different directions",
          [f"- challenge {k} closed {len(v)}x: " + " || ".join(f"{x['from']}: {x['text'][:140]}" for x in v)
           for k, v in same.items() if len(v) > 1],
          "These cannot both stand. Say so in the new version rather than picking quietly.")

    block("Predictions by rung (0 stated, 1 falsifier, 2 names a measure, 3 controlled, 4 data)",
          [f"- rung {audit.ladder(c['text'])} [{c['status']}] {c['id']}: {c['text']}"
           for c in sorted((c for c in claims.values() if c["kind"] == "prediction"),
                           key=lambda c: -audit.ladder(c["text"]))][:40])
    return "\n".join(L)


def new_material(since=None):
    """Did the run settle anything a new version would record? Proofs, refutations, newly
    supported claims, resolutions, landed answers. Posting alone does not count."""
    n, cur = current()
    since = since if since is not None else int(cur.stat().st_mtime)
    claims, msgs = bus.ledger()
    if any(m["kind"] in ("resolve", "verified", "replicated") and m["t"] >= since for m in msgs.values()):
        return True
    if any(c["t"] >= since and c["status"] in ("supported", "proved", "refuted")
           for c in claims.values()):
        return True
    qb = {q[0] for q in questions.bank()}
    return any(m["kind"] == "answer" and m["t"] >= since and set(m["refs"]) & qb
               for m in msgs.values())


PROMPT = """You are rewriting a research programme's working document after a run of work by a
panel of specialists. You are not reviewing it and not commenting on it: you are producing the
next version of the document itself, which the panel will read at the start of the next run and
work from.

The current version is below, then the run's settled material, gathered mechanically from the
panel's logs. Write THEORY_v{nxt}.md.

Rules, in order of importance:

1. Follow the material, not the current version. Where a resolution narrowed a claim, the
   narrow version is what the theory now says. Where a proof settled something, say it is
   machine-checked and name the file. Where a refutation killed something, remove it from the
   theory's body and record its death in the "what changed" table -- do not quietly drop it.
   Every prediction that failed its test needs an answer: name the part of the theory it counts
   against, and either change that part or say why it survives. "Outside our scope" is an
   answer only if the prediction did not cite that part.
2. Keep the honesty apparatus of the current version. It has a section that states how much of
   the theory has met reality, a table marking each result as derived / proved / analogy, and a
   count of predictions by rung. Carry those forward with the new numbers, including the ones
   that got worse. A version that reports only improvement is a failure of this task.
3. Carry forward the question bank's state: which questions the theory now answers, at what
   label and rung, and which it is still silent on. Name the silent ones. If the physics
   questions are all still silent, say that plainly -- a theory of everything that answers
   nothing in physics is a theory of consciousness with ambitions.
4. State contradictions as contradictions. If the material shows one challenge closed twice in
   opposite directions, the new version has a section saying so and does not pick a side on
   authority it does not have.
5. Keep the current version's voice and structure where the material has not changed it. This
   is an edit, not a fresh essay. Do not renumber sections for tidiness.
6. End with a short "Questions for you" section: what the panel could not settle and the human
   must choose. Strike through any question the run answered rather than deleting it.

Write the whole document in markdown. Output nothing but the document: no preamble, no
explanation of what you did, no code fences around the whole thing.
"""


def write(nxt, src, out):
    cur = current()[1].read_text()
    prompt = (PROMPT.format(nxt=nxt) + "\n\n# CURRENT VERSION (" + current()[1].name + ")\n" + cur +
              "\n\n# THE RUN'S MATERIAL\n" + src)
    for model in CFG["models"]:
        r = subprocess.run(["claude", "-p", "--model", model, "--tools", "",
                            "--max-budget-usd", str(CFG["usd"]), "--output-format", "json"],
                           input=prompt, capture_output=True, text=True, timeout=2700, cwd=ROOT)
        try:
            j = json.loads(r.stdout)
        except ValueError:
            print(f"{model}: no json back ({(r.stderr or r.stdout)[-200:]})", file=sys.stderr)
            continue
        if j.get("is_error"):
            print(f"{model}: {str(j.get('result'))[-200:]}", file=sys.stderr)
            continue
        text = (j.get("result") or "").strip()
        text = re.sub(r"^```(?:markdown)?\n|\n```$", "", text)
        bad = ([f"shorter than {MIN_CHARS} chars ({len(text)})"] if len(text) < MIN_CHARS else []) + \
              [f"missing {n!r}" for n in NEED if n.lower() not in text.lower()]
        if bad:
            print(f"{model}: output rejected: {'; '.join(bad)}", file=sys.stderr)
            continue
        out.write_text(text + "\n")
        return True
    return False


def wire(ver):
    """Point the prose at THEORY_v<ver>.md. Code finds the version itself; only prose names it."""
    hit = []
    for p in POINTERS:
        s = p.read_text()
        new = re.sub(r"THEORY_v\d+\.md", f"THEORY_v{ver}.md", s)
        if new != s:
            p.write_text(new)
            hit.append(p.name)
    return hit


def run():
    n, cur = current()
    nxt, out = n + 1, ROOT / f"THEORY_v{n + 1}.md"
    src = bundle()
    if not new_material():
        # A run that settled nothing does not get a new version number. Otherwise the shelf
        # fills with versions that differ only in the date, and "v7" starts meaning nothing.
        print(f"nothing settled since {cur.name}; no new version")
        bus.post("funder", "note", f"Run ended with nothing newly settled; the theory stays at "
                 f"{cur.name}.", tags=["funding"])
        return 0
    (bus.MEM / "revision_source.md").write_text(src)
    print(f"bundled {len(src)} chars from the run -> mem/revision_source.md")
    if not write(nxt, src, out):
        # The pointer stays on vN on purpose: a stale current version beats a missing one.
        bus.post("funder", "note", f"THEORY_v{nxt} could not be written; the panel still reads "
                 f"{cur.name}. Source is in mem/revision_source.md.", tags=["funding"])
        print(f"could not write {out.name}; left the panel on {cur.name}", file=sys.stderr)
        return 1
    hit = wire(nxt)
    print(f"wrote {out.name} ({len(out.read_text())} chars); repointed {', '.join(hit) or 'nothing'}")
    subprocess.run(["git", "add", str(out), *[str(p) for p in POINTERS],
                    str(bus.MEM / "revision_source.md")], cwd=ROOT, capture_output=True)
    subprocess.run(["git", "commit", "-m", f"THEORY_v{nxt}: rewritten from run material\n\n"
                    f"Automatic (revise.py), from mem/log since {cur.name}.\n\n"
                    "Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>"], cwd=ROOT,
                   capture_output=True)
    bus.post("funder", "note", f"THEORY_v{nxt}.md is written and the panel now reads it. "
             f"What changed and what died: its first section.", tags=["funding"])
    return 0


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "status"
    if cmd == "bundle":
        print(bundle())
    elif cmd == "wire":
        print(wire(int(sys.argv[2]) if len(sys.argv) > 2 else current()[0]))
    elif cmd == "run":
        sys.exit(run())
    else:
        n, cur = current()
        print(f"current: {cur.name}   next: THEORY_v{n + 1}.md   pointers: "
              + ", ".join(p.name for p in POINTERS))
