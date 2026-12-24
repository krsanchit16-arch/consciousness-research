#!/usr/bin/env python3
"""Merit funding: budget follows novel, worth-pursuing findings, under a hard team cap.

The funder is not in the research loop: agents never wait on it and it never tells them
what to study. Between rounds it scores what each agent produced, then decides who gets
money next round, who is retired, and which field gets an extra seat.

    python3 fund.py run       # rounds until the team budget is spent (or mem/STOP_FUNDING exists)
    python3 fund.py status    # spend, scores, budgets, roster
    python3 fund.py score     # score the current round now (calls the referee), no allocation
    python3 fund.py reward ID # the human accepts nominee ID as a breakthrough: rewards its agents

Settings: funding.json. State: mem/funding_state.json. Audit trail: mem/funding_log.jsonl.

Scoring, per agent per round
  1. An independent referee (Fable 5.2, else Opus; a separate call with no tools, not an agent)
     rates each new claim, prediction, challenge, evidence, resolve, proof, support and answer post
     against the current THEORY_v<N>.md
     and earlier findings: novelty 0-3, promise 0-3 (worth investigating further), sound 0-2.
  1a. A `resolve` that closes a challenge the same agent raised in the same round scores zero.
     Revisiting an objection you raised in an earlier round is fair and pays normally; opening
     one and closing it inside a round is billing twice for one thought.
  1c. The first accepted proof of a claim older than the round also floors novelty and promise at
     fund_if, so a kernel-checked result always qualifies its author for funding. Measured in run 3:
     without this the referee rated proofs 0.5/0.5 and five accepted proofs earned ~$0.03 between
     them, while unverifiable prose earned more.
  1b. Soundness is not the referee's to give where a machine can decide it. verify.py runs
     first; a `proof` post whose Lean file checks is set to sound 2 and one that does not to
     sound 0, whatever the referee said, and a claim with a verified proof is set to sound 2.
     This is the one score in the system no amount of good writing can move.
  2. value(item) = novelty*promise/9 * peer, where peer = 1 + 0.5*(supports from agents
     of OTHER fields, max 3), halved while a challenge is open. Unsound (0) items score 0.
  3. An agent is fundable only if at least one item meets fund_if (default novelty>=2,
     promise>=2, sound>=1). Otherwise it gets nothing, however much it posted.
  4. Next round's tranche (tranche_fraction of what is left) is split among fundable agents
     in proportion to value per dollar spent, at most max_share each.
  5. Only rounds with money count. After a first miss an agent gets probation_usd for a second try;
     not fundable for retire_after_rounds funded rounds in a row: paused (unless protected), and its
     money goes to the funded agents. Its conversation is kept; it is revived on probation when a
     task for its field is opened and nobody in that field is active. At least min_fields fields
     and one keep_one_of field stay active; agents kept for that get floor_usd as reviewers.
  6. A new seat only for overflow: a funded agent spent saturated_at of its budget and opened a
     task for its own field this round. The new instance (max max_per_role per field) starts on probation_usd.

Breakthroughs
  An item rated at breakthrough.bar (default 3/3/2) with min_cross_supports supports from
  other fields and no open challenge becomes a nominee. Only the human decides it is worth
  publishing: `fund.py reward ID`. Then its author and its cross-field supporters each get
  bonus_usd of research budget on top of the team cap, plus a free-time session
  (freetime.sh, free_usd, unscored). All rewards together stay under reward_pool_usd.
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

import audit, bus, questions

ROOT = Path(__file__).parent
CFG = json.loads((ROOT / "funding.json").read_text())
CFG["team_budget_usd"] = float(os.environ.get("TEAM_BUDGET_USD", CFG["team_budget_usd"]))  # env overrides the file
STATE_F, LOG_F = bus.MEM / "funding_state.json", bus.MEM / "funding_log.jsonl"
ROSTER_F = bus.MEM / "roster.tsv"   # active roster; spawn.sh and dashboard.py prefer it to agents.tsv
LOGS = ROOT / "logs"
REWARDS_F = bus.MEM / "rewards.jsonl"   # append-only, written by `fund.py reward`, read by the round loop
BT = CFG["breakthrough"]
# What a machine-checked result is floored at, by kind. Run 4 floored a landed answer and a
# replicated measurement at the same bar, and got nine answers and no measurements: a
# measurement costs finding a dataset, writing an analysis and iterating against the
# replicator, an answer costs a turn. Paying them alike is asking for the cheap one. The order
# is how hard each is to fake: a replicated measurement is the only signal that touches
# anything outside this panel, a proof is kernel-checked but internal, a landed answer is
# peer-supported prose.
# A floor is paid only against a target the panel did not author: a measurement must reach a
# claim an open bank question rests on, an answer must be the first to land a bank question.
# Nothing is floored for closing a challenge, because the panel writes both ends of that.
FLOORS = CFG.get("floors", {})


def floor_for(kind):
    return FLOORS.get(kind, CFG["fund_if"])


def read_roster(path):
    rows = [l.split("\t") for l in path.read_text().splitlines() if l.strip() and not l.startswith("#")]
    return [dict(zip(("name", "persona", "model", "tags"), r[:4])) for r in rows if len(r) >= 4]


def write_roster(rows):
    ROSTER_F.write_text("".join(f"{r['name']}\t{r['persona']}\t{r['model']}\t{r['tags']}\n" for r in rows))


def spent(name):
    """Dollars an agent has spent: the last running total of each of its conversations."""
    tot, f = {}, LOGS / f"{name}.jsonl"
    if f.exists():
        for line in open(f):
            if '"total_cost_usd"' in line:
                try:
                    d = json.loads(line); tot[d.get("session_id")] = d["total_cost_usd"]
                except (ValueError, KeyError):
                    pass
    return sum(tot.values())


def load_state():
    if STATE_F.exists():
        return json.loads(STATE_F.read_text())
    return {"round": 0, "round_start": 0, "spent_at_start": 0.0, "referee_usd": 0.0,
            "agents": {}, "roles": {}, "retired": [], "persona_of": {}}


def save_state(st):
    STATE_F.write_text(json.dumps(st, indent=1))


def cap(st):
    """Team cap plus breakthrough bonuses granted so far (bonuses don't eat the team's budget)."""
    return st.get("cap", CFG["team_budget_usd"]) + st.get("bonus_usd", 0.0)


def rewards():
    return [json.loads(l) for l in open(REWARDS_F)] if REWARDS_F.exists() else []


def raw_spent(st):
    names = set(st["persona_of"]) | ({r["name"] for r in read_roster(ROSTER_F)} if ROSTER_F.exists() else set())
    return sum(spent(n) for n in names) + st["referee_usd"]


def team_spent(st):
    """This run's spending: everything since the run began (earlier runs don't count)."""
    return raw_spent(st) - st.get("baseline", 0.0)


def log(event, **kw):
    with open(LOG_F, "a") as f:
        f.write(json.dumps({"t": time.time(), "event": event, **kw}) + "\n")


# ---------- referee ----------
SCHEMA = {"type": "object", "required": ["ratings"], "properties": {"ratings": {"type": "array", "items": {
    "type": "object", "required": ["id", "novelty", "promise", "sound", "why"], "properties": {
        "id": {"type": "string"}, "novelty": {"type": "integer", "minimum": 0, "maximum": 3},
        "promise": {"type": "integer", "minimum": 0, "maximum": 3},
        "sound": {"type": "integer", "minimum": 0, "maximum": 2}, "why": {"type": "string"}}}}}}

RUBRIC = """You are an independent referee for a research panel working on the theory below.
Rate each NEW item. Be strict: most items should score low. Judge content, not confidence or length.
- novelty 0-3: 0 = restates the theory, an earlier finding or textbook material; 1 = minor variation;
  2 = a genuinely new idea, derivation, objection or test; 3 = new and changes the theory's direction.
- promise 0-3: how much further work in this direction is worth: 0 none, 3 high (testable, consequential).
- sound 0-2: 0 = wrong or incoherent; 1 = plausible, unchecked; 2 = checked (derivation, citation or simulation shown;
  for an original philosophical argument: explicit premises, valid inference, strongest objection answered).
  Originality counts in a philosophical argument as in maths: an argument from no existing text can score high.
- why: at most 20 words.
An item of kind `support` or `answer` is rated on judgement, not agreement. Bare assent, restating
what it supports, or answering with what the asker already knew scores 0 on novelty and promise.
Score it high only when it adds a reason, a consequence in another field, a check that could have
failed, or a correction the author had missed. Be stricter here than anywhere else: agreeing is cheap.
An item of kind `resolve` answers an open challenge. Rate it on whether it actually settles the
dispute: 0 if it restates a position or splits the difference, 3 if the question is now closed and
the theory is cleaner for it. Closing an old dispute is worth as much as opening a new line.
For an item of kind `proof`, rate only how much the theorem matters (novelty, promise);
its soundness is decided by the Lean kernel, not by you, and your `sound` is discarded.
Return one rating per item id."""


def current_theory():
    """Highest THEORY_v<N>.md, else THEORY.md. One place decides, so revise.py bumping the
    version does not need to edit this file."""
    vs = sorted(ROOT.glob("THEORY_v*.md"), key=lambda p: int(re.findall(r"\d+", p.name)[0]))
    return vs[-1] if vs else ROOT / "THEORY.md"


def referee(items, prior, st, batch=40):
    """Rate items in batches, so one busy round can't exceed a call's spending limit."""
    out = {}
    for i in range(0, len(items), batch):
        out |= referee_call(items[i:i + batch], prior, st)
    return out


def referee_call(items, prior, st):
    theory = current_theory().read_text()
    prompt = (RUBRIC + "\n\n# THEORY\n" + theory +
              "\n\n# EARLIER FINDINGS (not new)\n" + "\n".join(f"- {p['text'][:200]}" for p in prior[-80:]) +
              "\n\n# NEW ITEMS\n" + "\n".join(f"[{m['id']}] ({m['kind']}, by {m['from']}) {m['text']}" for m in items))
    for model in CFG["referee"]["models"]:  # first that answers: the strongest model, then fallbacks
        r = subprocess.run(["claude", "-p", "--model", model, "--tools", "",
                            "--max-budget-usd", str(CFG["referee"]["max_usd_per_call"]),
                            "--output-format", "json", "--json-schema", json.dumps(SCHEMA)],
                           input=prompt, capture_output=True, text=True, timeout=900, cwd=ROOT)
        try:
            out = json.loads(r.stdout)
        except ValueError:
            out = {"is_error": True, "result": (r.stderr or r.stdout)[-400:]}
        if not out.get("is_error"):
            break
        st["referee_usd"] += out.get("total_cost_usd", 0.0)
        log("referee_failed", model=model, err=str(out.get("result"))[-400:])
    else:
        return {}
    st["referee_usd"] += out.get("total_cost_usd", 0.0)
    res = out.get("structured_output") or out.get("result")
    if isinstance(res, str):
        m = re.search(r"\{.*\}", res, re.S); res = json.loads(m.group(0)) if m else {}
    ratings = {x["id"]: x for x in (res or {}).get("ratings", [])}
    with open(bus.MEM / "referee.jsonl", "a") as f:
        for x in ratings.values():
            f.write(json.dumps({"round": st["round"], "model": model, **x}) + "\n")
    return ratings


# ---------- scoring ----------
def first_answer(m, claims, msgs, qbank):
    """True if m is the earliest answer that lands a bank question: cites one of the bank ids,
    rests on a claim peers support or the kernel proved, and names a measurement (rung 2+).
    Deterministic and recomputable; no model is asked."""
    qids = [r for r in m["refs"] if r in qbank]
    if not qids:
        return False

    def lands(a):
        cited = [claims[r] for r in a["refs"] if r in claims]
        if not any(c["status"] in ("supported", "proved") for c in cited):
            return False
        return max([audit.ladder(a["text"])] + [audit.ladder(c["text"]) for c in cited]) >= 2

    if not lands(m):
        return False
    for q in qids:
        earlier = [a for a in msgs.values() if a["kind"] == "answer" and q in a["refs"]
                   and a["t"] < m["t"] and lands(a)]
        if not earlier:
            return True
    return False



def score_round(st):
    for judge in ("verify.py", "replicate.py"):   # machines rule on proofs and on data first
        subprocess.run([sys.executable, str(ROOT / judge), "all"], cwd=ROOT,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    claims, msgs = bus.ledger()
    ok_proofs = bus.proved_proofs()
    ok_data = bus.replicated_measures()
    qbank = {q[0] for q in questions.bank()}
    since = st["round_start"]
    # Claims a bank answer rests on, for questions no measurement had reached BEFORE this round.
    # Not questions.status()'s on_data: replicate.py has already run above, so on_data is true
    # because of the very measurement being scored, and the floor could never pay.
    had_data = {i for i, c in claims.items() if any(x in ok_data and msgs[x]["t"] < since for x in c["measures"])}
    bank_claims = {c for q in questions.status().values() if not had_data & set(q["claims"]) for c in q["claims"]}
    role = st["persona_of"]
    new = [m for m in msgs.values() if m["t"] >= since and m["from"] in role
           and m["kind"] in ("claim", "prediction", "challenge", "evidence", "resolve", "proof",
                             "measure", "support", "answer")]
    prior = [m for m in msgs.values() if m["t"] < since and m["kind"] in ("claim", "prediction")]
    ratings = referee(new, prior, st)
    if new and not ratings:
        return None   # the referee couldn't score (outage, usage limit): judge nobody on this round
    res = {}
    for m in new:
        r = ratings.get(m["id"])
        if not r:
            continue
        c = claims.get(m["id"])
        if m["kind"] == "resolve" and len(m["refs"]) == 2:
            ch = msgs.get(m["refs"][1])     # closing a challenge you raised pays nothing, in any
            if ch and ch["from"] == m["from"]:   # round: otherwise open one, wait, close it, bill twice
                r = {**r, "sound": 0}
        if m["kind"] == "proof":            # the kernel decides, not the referee
            ok = m["id"] in ok_proofs
            r = {**r, "sound": 2 if ok else 0}
            # Soundness alone does not pay: value is novelty x promise, and a referee rightly finds
            # it unsurprising to prove something already claimed. So the first accepted proof of an
            # OLDER claim also floors novelty and promise at the funding bar. Without this the one
            # signal nobody can fake is the worst-paid thing on the board. The claim must predate
            # the round, so posting a claim and proving it in the same round earns nothing extra.
            tgt = claims.get(m["refs"][0]) if m["refs"] else None
            first = tgt and next((i for i in tgt["proofs"] if i in ok_proofs), None) == m["id"]
            if ok and first and tgt["t"] < since:
                f = floor_for("proof")
                r = {**r, "novelty": max(r["novelty"], f["novelty"]),
                     "promise": max(r["promise"], f["promise"])}
        elif m["kind"] == "measure":
            # The machine re-ran the analysis from the raw bytes, or it did not. Same shape as
            # a proof: soundness is not the referee's to give, and the first measurement to put
            # an older claim against real data is floored at the funding bar. This is the one
            # thing the programme has never done and most needs.
            good = m["id"] in ok_data
            r = {**r, "sound": 2 if good else 0}
            tgt = claims.get(m["refs"][0]) if m["refs"] else None
            first = tgt and next((i for i in tgt["measures"] if i in ok_data), None) == m["id"]
            # ...and the claim it measures carries an open bank question. In run 5 only 3 of
            # 33 replicated measurements were of a claim a bank answer cites: the floor said "an
            # older claim", and the panel writes the claims. The bank
            # is the one target on the board that no agent can author.
            if good and first and tgt["t"] < since and tgt["id"] in bank_claims:
                f = floor_for("measure")
                r = {**r, "novelty": max(r["novelty"], f["novelty"]),
                     "promise": max(r["promise"], f["promise"])}
        elif m["kind"] == "answer":
            # Same reasoning as proofs, for the standing question bank. An answer that first
            # moves a bank question off 'silent' onto a peer-supported claim that names a
            # measurement is the point of the whole exercise, and a referee reading it cold
            # has no way to know the question was open. So floor it at the funding bar.
            if first_answer(m, claims, msgs, qbank):
                f = floor_for("answer")
                r = {**r, "novelty": max(r["novelty"], f["novelty"]),
                     "promise": max(r["promise"], f["promise"])}
        elif c and c["proof"]:
            r = {**r, "sound": 2}
        a = res.setdefault(m["from"], {"value": 0.0, "fundable": False, "best": None, "items": 0})
        a["items"] += 1
        others = {s for s in (c["sup"] if c else ()) if role.get(s) and role[s] != role[m["from"]]}
        peer = (1 + 0.5 * min(3, len(others))) * (0.5 if c and c["open_ch"] else 1)
        v = 0 if r["sound"] == 0 else r["novelty"] * r["promise"] / 9 * peer
        a["value"] += v
        if all(r[k] >= BT["bar"][k] for k in BT["bar"]):
            st.setdefault("contenders", {})[m["id"]] = {"by": m["from"], "why": r["why"]}
        f = CFG["fund_if"]
        if r["novelty"] >= f["novelty"] and r["promise"] >= f["promise"] and r["sound"] >= f["sound"]:
            a["fundable"] = True
            if not a["best"] or v > a["best"]["v"]:
                a["best"] = {"id": m["id"], "v": round(v, 2), "why": r["why"]}

    # Posting a claim somebody can actually TEST is a contribution by whoever posted it,
    # and it stays one whether the experiment confirmed the claim or killed it. Otherwise all
    # the credit for an experiment goes to the desk that ran it, and nobody is paid for
    # stating something falsifiable in the first place. Half the measurement's own floor: the
    # experiment was the harder half. Not paid to the measurer for testing their own claim.
    share = CFG.get("tested_share", 0.5)
    fl = floor_for("measure")
    for m in new:
        if m["kind"] != "measure" or m["id"] not in ok_data or not m["refs"]:
            continue
        tgt = claims.get(m["refs"][0])
        if not tgt or tgt["from"] == m["from"] or tgt["t"] >= since:
            continue
        if next((i for i in tgt["measures"] if i in ok_data), None) != m["id"]:
            continue                      # only the first experiment on a claim pays its author
        a = res.setdefault(tgt["from"], {"value": 0.0, "fundable": False, "best": None, "items": 0})
        a["value"] += share * fl["novelty"] * fl["promise"] / 9
        log("tested", claim=tgt["id"], author=tgt["from"], by=m["from"],
            credited=round(share * fl["novelty"] * fl["promise"] / 9, 3))
    return res


def nominate(st):
    """Contenders that now have enough cross-field support and no open challenge become nominees."""
    claims, _ = bus.ledger()
    role = st["persona_of"]
    for i, c in st.get("contenders", {}).items():
        cl = claims.get(i)
        if i in st.setdefault("nominees", {}) or not cl or cl["open_ch"]:
            continue
        sup = sorted({x for x in cl["sup"] if role.get(x) and role[x] != role.get(c["by"])})
        if len(sup) >= BT["min_cross_supports"]:
            st["nominees"][i] = {**c, "supporters": sup}
            log("nominated", id=i, by=c["by"], supporters=sup)
            bus.post("funder", "note", f"Breakthrough nominee {i} by {c['by']}, supported by {', '.join(sup)}. "
                     f"Referee: {c['why']} Now awaiting the human's review."[:400], tags=["funding"])


def reward(ids):
    """Run by the human: accept nominees as breakthroughs and reward the agents behind them."""
    st, granted = load_state(), rewards()
    done = {g["id"] for g in granted}
    used = sum(g["bonus"] + g["free"] for g in granted)
    for i in ids:
        nom = st.get("nominees", {}).get(i)
        if not nom or i in done:
            print(f"{i}: {'already rewarded' if nom else 'not a nominee'}"); continue
        for n in [nom["by"]] + nom["supporters"]:
            if used + BT["bonus_usd"] + BT["free_usd"] > BT["reward_pool_usd"]:
                print(f"reward pool (${BT['reward_pool_usd']}) used up; {n} not rewarded"); break
            used += BT["bonus_usd"] + BT["free_usd"]
            with open(REWARDS_F, "a") as f:
                f.write(json.dumps({"t": time.time(), "id": i, "agent": n,
                                    "bonus": BT["bonus_usd"], "free": BT["free_usd"]}) + "\n")
            subprocess.Popen(["setsid", "./freetime.sh", n, str(BT["free_usd"])], cwd=ROOT,
                             stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            print(f"{i}: {n} gets ${BT['bonus_usd']} research bonus next round and ${BT['free_usd']} free time (started)")
        bus.post("funder", "note", f"The human accepted {i} as a breakthrough. Rewarded: {nom['by']} and "
                 f"{', '.join(nom['supporters'])} (research bonus + free time)."[:400], tags=["funding"])


def apply_bonuses(st, keep):
    """Add granted research bonuses to next round's budgets; they raise the cap by the same amount."""
    applied = st.setdefault("bonus_applied", [])
    names = {r["name"] for r in keep}
    for k, g in enumerate(rewards()):
        if k >= len(applied):
            applied.append(False)
        if not applied[k] and g["agent"] in names:
            st["agents"][g["agent"]]["budget"] += g["bonus"]
            st["bonus_usd"] = st.get("bonus_usd", 0.0) + g["bonus"]
            applied[k] = True


# ---------- allocation ----------
def allocate(st, res):
    roster = read_roster(ROSTER_F)
    pool = cap(st) - team_spent(st)
    reserve = CFG["referee"]["max_usd_per_call"]  # for scoring the coming round
    tranche = max(0.0, min(pool - reserve, max(CFG["tranche_fraction"] * pool, 1.0)))
    for r in roster:
        st["agents"][r["name"]]["probation"] = False  # probation lasts one round
        n, a = r["name"], res.get(r["name"], {"value": 0, "fundable": False, "best": None, "items": 0})
        s = st["agents"].setdefault(n, {"dry": 0, "budget": 0, "value_total": 0, "probation": False})
        used = max(0.2, spent(n) - s.get("spent_at_round", 0))
        s |= {"value": round(a["value"], 3), "fundable": a["fundable"], "best": a["best"],
              "items": a["items"], "vpd": a["value"] / used}
        s["value_total"] = round(s["value_total"] + a["value"], 3)
        had = s.get("budget", 0) >= 0.1   # this round's budget (overwritten below)
        s["dry"] = 0 if a["fundable"] else s["dry"] + had   # only rounds with money count against you
        st["roles"][r["persona"]] = round(st["roles"].get(r["persona"], 0) + a["value"], 3)
    # 1. pause agents with nothing fundable for retire_after_rounds rounds; their money goes to the rest.
    #    Keep at least min_fields fields and one of keep_one_of active, so cross-field review still works.
    field = lambda r: r["tags"].split(",")[0]
    keep, floor = [], set()
    for i, r in enumerate(roster):
        s = st["agents"][r["name"]]
        if r["name"] in CFG["protected"]:
            keep.append(r); floor.add(r["name"]); continue
        if s["dry"] < CFG["retire_after_rounds"]:
            keep.append(r); continue
        rest = keep + roster[i + 1:]
        if (len({field(x) for x in rest}) < CFG["min_fields"]
                or (r["persona"] in CFG["keep_one_of"] and not any(x["persona"] in CFG["keep_one_of"] for x in rest))):
            keep.append(r); floor.add(r["name"]); continue   # kept as a reviewer on a small budget
        subprocess.run(["./spawn.sh", "stop", r["name"]], cwd=ROOT, capture_output=True)
        st["retired"].append(r["name"]); st.setdefault("rows", {})[r["name"]] = r
        st.setdefault("paused_at", {})[r["name"]] = time.time()
        log("paused", agent=r["name"], persona=r["persona"], dry_rounds=s["dry"])
        bus.post("funder", "note", f"Round {st['round']}: paused {r['name']} ({r['persona']}): no novel, promising "
                 f"finding for {s['dry']} rounds. Its budget goes to the funded agents. It is revived if a task "
                 f"for {field(r)} is opened and nobody in that field is active.", tags=["funding"])
    open_for = lambda f, since=0: [t for t in (bus.MEM / "tasks" / "open").glob("*.md")
                                   if f in bus._task_for(t) and t.stat().st_mtime > since]
    # 2. revive a paused agent when its field has open work and nobody active to do it
    for n in list(st["retired"]):
        r = st.get("rows", {}).get(n)
        if r and open_for(field(r), st["paused_at"][n]) and not any(field(x) == field(r) for x in keep):
            keep.append(r); st["retired"].remove(n)
            st["agents"][n] |= {"dry": 0, "probation": True}
            log("revived", agent=n)
            bus.post("funder", "note", f"Round {st['round']}: revived {n} on a trial budget: open {field(r)} tasks.", tags=["funding"])
    # 3. a new seat only for overflow: a funded agent spent its whole budget and handed a lead to its own field
    for r in list(keep):
        s = st["agents"][r["name"]]
        used = spent(r["name"]) - s.get("spent_at_round", 0)
        if not (s["fundable"] and s["budget"] >= 0.1 and used >= CFG["saturated_at"] * s["budget"]
                and open_for(field(r), st["round_start"]) and sum(field(x) == field(r) for x in keep) < CFG["max_per_role"]):
            continue
        prefix, k = re.sub(r"\d+$", "", r["name"]), 2
        while f"{prefix}{k}" in st["persona_of"]:
            k += 1
        new = {**r, "name": f"{prefix}{k}"}
        keep.append(new); st["persona_of"][new["name"]] = new["persona"]
        st["agents"][new["name"]] = {"dry": 0, "budget": 0, "value_total": 0, "probation": True,
                                     "fundable": False, "vpd": 0, "value": 0, "best": None, "items": 0}
        log("added", agent=new["name"], persona=new["persona"], overflow_from=r["name"])
        bus.post("funder", "note", f"Round {st['round']}: {r['name']} used its whole budget and left {field(r)} "
                 f"leads open; new seat {new['name']} starts on them (trial budget).", tags=["funding"])
    write_roster(keep)
    # split the tranche
    fund = {r["name"]: st["agents"][r["name"]]["vpd"] for r in keep if st["agents"][r["name"]]["fundable"]}
    probation = [r["name"] for r in keep if st["agents"][r["name"]]["probation"]]
    budgets = {n: round(min(CFG["probation_usd"], tranche / max(1, len(keep))), 2) for n in probation}
    retry = [r["name"] for r in keep if 0 < st["agents"][r["name"]]["dry"] < CFG["retire_after_rounds"]
             and r["name"] not in fund and r["name"] not in floor and r["name"] not in probation]
    budgets |= {n: round(min(CFG["probation_usd"], tranche / max(1, len(keep))), 2) for n in retry}  # a second chance
    budgets |= {n: round(min(CFG["floor_usd"], tranche / max(1, len(keep))), 2) for n in floor if n not in fund}
    rest = tranche - sum(budgets.values())
    tot = sum(fund.values()) or 1
    for n, v in fund.items():
        budgets[n] = round(min(CFG["max_share"] * rest, rest * v / tot), 2)
    for r in keep:
        st["agents"][r["name"]]["budget"] = budgets.get(r["name"], 0.0)
    apply_bonuses(st, keep)
    log("allocated", round=st["round"] + 1, pool=round(pool, 2), tranche=round(tranche, 2),
        budgets={n: st["agents"][n]["budget"] for n in st["agents"] if n in {r["name"] for r in keep}})
    lines = ", ".join(f"{n} ${b:.2f}" for n, b in sorted(budgets.items(), key=lambda x: -x[1]) if b > 0) or "nobody"
    scores = ", ".join(f"{n} {st['agents'][n]['value']:.2f}" + (f" (best {st['agents'][n]['best']['id']})" if st['agents'][n]['best'] else "")
                       for n in sorted([r["name"] for r in keep], key=lambda n: -st["agents"][n]["value"]))
    bus.post("funder", "note", f"Round {st['round']} scores (value): {scores}. Details: mem/funding_state.json"[:400], tags=["funding"])
    bus.post("funder", "note", f"Round {st['round'] + 1} funding (referee + peer scores): {lines}. "
             "Unfunded agents had no novel, promising finding this round."[:400], tags=["funding"])
    return keep


def start_round(st, roster):
    """Open the next round, or carry on one that was interrupted before it was scored. An
    interrupted round keeps its number and start time, so what was posted in it still gets
    scored, and each agent gets only what it had not yet spent."""
    resuming = st.get("round_open", False)
    if not resuming:
        st["round"] += 1
        st["round_start"] = time.time()
        for r in roster:
            st["agents"][r["name"]]["spent_at_round"] = spent(r["name"])
        st["round_open"] = True
    save_state(st)   # before anyone starts, so a kill from here on is seen as an interrupted round
    for r in roster:
        s = st["agents"][r["name"]]
        left = s["budget"] - (spent(r["name"]) - s["spent_at_round"])
        if left >= 0.1:
            # not captured: spawn.sh may start long-lived servers that would hold a captured pipe open
            subprocess.run(["./spawn.sh", "start", r["name"]], cwd=ROOT, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                           env={**os.environ, "BUDGET_USD": f"{left:.2f}"})


def running():
    r = subprocess.run(["./spawn.sh", "status"], cwd=ROOT, capture_output=True, text=True)
    return [l.split()[0] for l in r.stdout.splitlines() if " running " in l or " paused " in l]


def run():
    st = load_state()
    if not ROSTER_F.exists():
        write_roster(read_roster(ROOT / "agents.tsv"))
    roster = read_roster(ROSTER_F)
    for r in roster:
        st["persona_of"].setdefault(r["name"], r["persona"])
        st["agents"].setdefault(r["name"], {"dry": 0, "budget": CFG["seed_usd"], "value_total": 0,
                                            "probation": False})
    st.setdefault("baseline", raw_spent(st))  # earlier runs don't count against this cap
    st["cap"] = CFG["team_budget_usd"]          # remembered, so status and the dashboard show the real cap
    seed = CFG["seed_usd"] * len(roster)
    if st["round"] == 0 and seed > CFG["team_budget_usd"] - team_spent(st):   # a resumed run is past its seed round
        sys.exit("team budget too small for the seed round")
    log("run_started", cap=CFG["team_budget_usd"], baseline=round(st["baseline"], 2))
    while True:
        start_round(st, roster)
        print(f"round {st['round']}: started {sum(st['agents'][r['name']]['budget'] >= 0.1 for r in roster)} agents")
        deadline = time.time() + CFG["round_minutes"] * 60
        while running() and time.time() < deadline and not (bus.MEM / "STOP_FUNDING").exists():
            time.sleep(20)
        subprocess.run(["./spawn.sh", "stop"], cwd=ROOT, capture_output=True)  # round over; conversations resume next round
        res = score_round(st)
        st["round_open"] = False
        if res is None:   # unscored: same budgets again after a pause, nobody's record changes
            log("round_unscored", round=st["round"])
            bus.post("funder", "note", f"Round {st['round']} could not be scored (referee unavailable); "
                     "nobody is judged on it. Budgets repeat next round.", tags=["funding"])
            for r in roster:
                st["agents"][r["name"]]["budget"] = max(st["agents"][r["name"]]["budget"], CFG["seed_usd"])
            save_state(st)
            if cap(st) - team_spent(st) < sum(st["agents"][r["name"]]["budget"] for r in roster) \
                    or (bus.MEM / "STOP_FUNDING").exists():
                log("run_ended", spent=round(team_spent(st), 2), rounds=st["round"])
                print("done"); end_of_run(); return
            time.sleep(900)
            continue
        nominate(st)
        roster = allocate(st, res)
        save_state(st)
        left = cap(st) - team_spent(st)
        print(f"round {st['round']} scored; ${left:.2f} left")
        if (bus.MEM / "STOP_FUNDING").exists() or left < 1.0 or not any(st["agents"][r["name"]]["budget"] >= 0.1 for r in roster):
            log("run_ended", spent=round(team_spent(st), 2), rounds=st["round"])
            print("done"); end_of_run(); return


def end_of_run():
    """Rewrite the theory and repoint the panel. Outside the budget: it is the run's output,
    not a round of it, and skipping it because the cap was reached is how v3 ended up being
    written by hand. Failure here is reported and does not touch the pointer."""
    r = subprocess.run([sys.executable, str(ROOT / "revise.py"), "run"], cwd=ROOT)
    if r.returncode:
        print("theory revision failed; the panel still reads the previous version", file=sys.stderr)


def status():
    st = load_state()
    print(f"round {st['round']} · team ${team_spent(st):.2f} of ${cap(st):.2f} · referee ${st['referee_usd']:.2f}")
    for n, s in sorted(st["agents"].items(), key=lambda x: -x[1].get("value_total", 0)):
        tag = "retired" if n in st["retired"] else ""
        print(f"{n:8} {st['persona_of'].get(n, ''):24} spent ${spent(n):5.2f}  next ${s.get('budget', 0):4.2f}  "
              f"value {s.get('value', 0):5.2f} (total {s.get('value_total', 0):5.2f})  dry {s.get('dry', 0)} {tag}")
    done = {g["id"] for g in rewards()}
    free = sum(spent(f"free/{g['agent']}") for g in {g["agent"]: g for g in rewards()}.values())
    if done:
        print(f"rewards: bonus ${st.get('bonus_usd', 0):.2f} applied, free time ${free:.2f} spent "
              f"(pool ${sum(g['bonus'] + g['free'] for g in rewards()):.2f} granted of ${BT['reward_pool_usd']})")
    for i, n in st.get("nominees", {}).items():
        print(f"nominee {i} by {n['by']} + {', '.join(n['supporters'])}: {n['why']} "
              f"[{'rewarded' if i in done else 'awaiting your review: python3 fund.py reward ' + i}]")


if __name__ == "__main__":
    {"run": run, "status": status,
     "score": lambda: print(json.dumps(score_round(load_state()), indent=1)),
     "reward": lambda: reward(sys.argv[2:])}[sys.argv[1] if len(sys.argv) > 1 else "status"]()
