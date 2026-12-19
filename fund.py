#!/usr/bin/env python3
"""Merit funding: budget follows novel, worth-pursuing findings, under a hard team cap.

The funder is not in the research loop: agents never wait on it and it never tells them
what to study. Between rounds it scores what each agent produced, then decides who gets
money next round, who is retired, and which field gets an extra seat.

    python3 fund.py run       # rounds until the team budget is spent (or mem/STOP_FUNDING exists)
    python3 fund.py status    # spend, scores, budgets, roster
    python3 fund.py score     # score the current round now (calls the referee), no allocation

Settings: funding.json. State: mem/funding_state.json. Audit trail: mem/funding_log.jsonl.

Scoring, per agent per round
  1. An independent referee (a separate Claude call with no tools, not one of the agents)
     rates each new claim, prediction, challenge and evidence post against THEORY_v2.md
     and earlier findings: novelty 0-3, promise 0-3 (worth investigating further), sound 0-2.
  2. value(item) = novelty*promise/9 * peer, where peer = 1 + 0.5*(supports from agents
     of OTHER fields, max 3), halved while a challenge is open. Unsound (0) items score 0.
  3. An agent is fundable only if at least one item meets fund_if (default novelty>=2,
     promise>=2, sound>=1). Otherwise it gets nothing, however much it posted.
  4. Next round's tranche (tranche_fraction of what is left) is split among fundable agents
     in proportion to value per dollar spent, at most max_share each.
  5. Not fundable for retire_after_rounds rounds in a row: retired (unless protected).
     Its seat goes to a new instance of the field with the most value so far
     (at most max_per_role seats per field), which starts on probation_usd.
"""
import json, os, re, subprocess, sys, time
from pathlib import Path

import bus

ROOT = Path(__file__).parent
CFG = json.loads((ROOT / "funding.json").read_text())
CFG["team_budget_usd"] = float(os.environ.get("TEAM_BUDGET_USD", CFG["team_budget_usd"]))  # env overrides the file
STATE_F, LOG_F = bus.MEM / "funding_state.json", bus.MEM / "funding_log.jsonl"
ROSTER_F = bus.MEM / "roster.tsv"   # active roster; spawn.sh and dashboard.py prefer it to agents.tsv
LOGS = ROOT / "logs"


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
- sound 0-2: 0 = wrong or incoherent; 1 = plausible, unchecked; 2 = checked (derivation, citation or simulation shown).
- why: at most 20 words.
Return one rating per item id."""


def referee(items, prior, st, batch=40):
    """Rate items in batches, so one busy round can't exceed a call's spending limit."""
    out = {}
    for i in range(0, len(items), batch):
        out |= referee_call(items[i:i + batch], prior, st)
    return out


def referee_call(items, prior, st):
    theory = (ROOT / "THEORY_v2.md").read_text() if (ROOT / "THEORY_v2.md").exists() else (ROOT / "THEORY.md").read_text()
    prompt = (RUBRIC + "\n\n# THEORY\n" + theory +
              "\n\n# EARLIER FINDINGS (not new)\n" + "\n".join(f"- {p['text'][:200]}" for p in prior[-80:]) +
              "\n\n# NEW ITEMS\n" + "\n".join(f"[{m['id']}] ({m['kind']}, by {m['from']}) {m['text']}" for m in items))
    r = subprocess.run(["claude", "-p", "--model", CFG["referee"]["model"], "--tools", "",
                        "--max-budget-usd", str(CFG["referee"]["max_usd_per_call"]),
                        "--output-format", "json", "--json-schema", json.dumps(SCHEMA)],
                       input=prompt, capture_output=True, text=True, timeout=900, cwd=ROOT)
    try:
        out = json.loads(r.stdout)
    except ValueError:
        log("referee_failed", err=(r.stderr or r.stdout)[-400:]); return {}
    st["referee_usd"] += out.get("total_cost_usd", 0.0)
    res = out.get("structured_output") or out.get("result")
    if isinstance(res, str):
        m = re.search(r"\{.*\}", res, re.S); res = json.loads(m.group(0)) if m else {}
    ratings = {x["id"]: x for x in (res or {}).get("ratings", [])}
    with open(bus.MEM / "referee.jsonl", "a") as f:
        for x in ratings.values():
            f.write(json.dumps({"round": st["round"], **x}) + "\n")
    return ratings


# ---------- scoring ----------
def score_round(st):
    claims, msgs = bus.ledger()
    since = st["round_start"]
    role = st["persona_of"]
    new = [m for m in msgs.values() if m["t"] >= since and m["from"] in role
           and m["kind"] in ("claim", "prediction", "challenge", "evidence")]
    prior = [m for m in msgs.values() if m["t"] < since and m["kind"] in ("claim", "prediction")]
    ratings = referee(new, prior, st)
    res = {}
    for m in new:
        r = ratings.get(m["id"])
        if not r:
            continue
        a = res.setdefault(m["from"], {"value": 0.0, "fundable": False, "best": None, "items": 0})
        a["items"] += 1
        c = claims.get(m["id"])
        others = {s for s in (c["sup"] if c else ()) if role.get(s) and role[s] != role[m["from"]]}
        peer = (1 + 0.5 * min(3, len(others))) * (0.5 if c and c["open_ch"] else 1)
        v = 0 if r["sound"] == 0 else r["novelty"] * r["promise"] / 9 * peer
        a["value"] += v
        f = CFG["fund_if"]
        if r["novelty"] >= f["novelty"] and r["promise"] >= f["promise"] and r["sound"] >= f["sound"]:
            a["fundable"] = True
            if not a["best"] or v > a["best"]["v"]:
                a["best"] = {"id": m["id"], "v": round(v, 2), "why": r["why"]}
    return res


# ---------- allocation ----------
def allocate(st, res):
    roster = read_roster(ROSTER_F)
    pool = st.get("cap", CFG["team_budget_usd"]) - team_spent(st)
    reserve = 2 * CFG["referee"]["max_usd_per_call"]  # for scoring the coming round
    tranche = max(0.0, min(pool - reserve, max(CFG["tranche_fraction"] * pool, 1.0)))
    for r in roster:
        st["agents"][r["name"]]["probation"] = False  # probation lasts one round
        n, a = r["name"], res.get(r["name"], {"value": 0, "fundable": False, "best": None, "items": 0})
        s = st["agents"].setdefault(n, {"dry": 0, "budget": 0, "value_total": 0, "probation": False})
        used = max(0.2, spent(n) - s.get("spent_at_round", 0))
        s |= {"value": round(a["value"], 3), "fundable": a["fundable"], "best": a["best"],
              "items": a["items"], "vpd": a["value"] / used}
        s["value_total"] = round(s["value_total"] + a["value"], 3)
        s["dry"] = 0 if a["fundable"] else s["dry"] + 1
        st["roles"][r["persona"]] = round(st["roles"].get(r["persona"], 0) + a["value"], 3)
    # retire agents with nothing fundable for retire_after_rounds rounds, give the seat to the best field
    keep = []
    for i, r in enumerate(roster):
        s = st["agents"][r["name"]]
        if s["dry"] < CFG["retire_after_rounds"] or r["name"] in CFG["protected"]:
            keep.append(r); continue
        subprocess.run(["./spawn.sh", "stop", r["name"]], cwd=ROOT, capture_output=True)
        st["retired"].append(r["name"]); log("retired", agent=r["name"], persona=r["persona"], dry_rounds=s["dry"])
        msg = f"Round {st['round']}: retired {r['name']} ({r['persona']}): no novel, promising finding for {s['dry']} rounds."
        active = keep + roster[i + 1:]
        seats = lambda p: sum(x["persona"] == p for x in active)
        tmpl = next((x for p in sorted(st["roles"], key=lambda p: -st["roles"][p]) if st["roles"][p] > 0
                     and seats(p) < CFG["max_per_role"] for x in active if x["persona"] == p), None)
        if tmpl:
            prefix, k = re.sub(r"\d+$", "", tmpl["name"]), 2
            while f"{prefix}{k}" in st["persona_of"]:
                k += 1
            new = {**tmpl, "name": f"{prefix}{k}"}
            keep.append(new); st["persona_of"][new["name"]] = new["persona"]
            st["agents"][new["name"]] = {"dry": 0, "budget": 0, "value_total": 0, "probation": True,
                                         "fundable": False, "vpd": 0, "value": 0, "best": None, "items": 0}
            log("added", agent=new["name"], persona=new["persona"], replaces=r["name"])
            msg += f" Seat goes to {new['name']} ({new['persona']}), the field adding most value."
        bus.post("funder", "note", msg[:400], tags=["funding"])
    write_roster(keep)
    # split the tranche
    fund = {r["name"]: st["agents"][r["name"]]["vpd"] for r in keep if st["agents"][r["name"]]["fundable"]}
    probation = [r["name"] for r in keep if st["agents"][r["name"]]["probation"]]
    budgets = {n: min(CFG["probation_usd"], tranche / max(1, len(keep))) for n in probation}
    rest = tranche - sum(budgets.values())
    tot = sum(fund.values()) or 1
    for n, v in fund.items():
        budgets[n] = round(min(CFG["max_share"] * rest, rest * v / tot), 2)
    for r in keep:
        st["agents"][r["name"]]["budget"] = budgets.get(r["name"], 0.0)
    log("allocated", round=st["round"] + 1, pool=round(pool, 2), tranche=round(tranche, 2),
        budgets={n: st["agents"][n]["budget"] for n in st["agents"] if n in {r["name"] for r in keep}})
    lines = ", ".join(f"{n} ${b:.2f}" for n, b in sorted(budgets.items(), key=lambda x: -x[1]) if b > 0) or "nobody"
    bus.post("funder", "note", f"Round {st['round'] + 1} funding (referee + peer scores): {lines}. "
             "Unfunded agents had no novel, promising finding this round."[:400], tags=["funding"])
    return keep


def start_round(st, roster):
    st["round"] += 1
    st["round_start"] = time.time()
    for r in roster:
        s = st["agents"][r["name"]]
        s["spent_at_round"] = spent(r["name"])
        if s["budget"] >= 0.1:
            subprocess.run(["./spawn.sh", "start", r["name"]], cwd=ROOT, capture_output=True,
                           env={**os.environ, "BUDGET_USD": f"{s['budget']:.2f}"})
    save_state(st)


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
    if seed > CFG["team_budget_usd"] - team_spent(st):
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
        roster = allocate(st, res)
        save_state(st)
        left = st["cap"] - team_spent(st)
        print(f"round {st['round']} scored; ${left:.2f} left")
        if (bus.MEM / "STOP_FUNDING").exists() or left < 1.0 or not any(st["agents"][r["name"]]["budget"] >= 0.1 for r in roster):
            log("run_ended", spent=round(team_spent(st), 2), rounds=st["round"])
            print("done"); return


def status():
    st = load_state()
    print(f"round {st['round']} · team ${team_spent(st):.2f} of ${st.get('cap', CFG['team_budget_usd'])} · referee ${st['referee_usd']:.2f}")
    for n, s in sorted(st["agents"].items(), key=lambda x: -x[1].get("value_total", 0)):
        tag = "retired" if n in st["retired"] else ""
        print(f"{n:8} {st['persona_of'].get(n, ''):24} spent ${spent(n):5.2f}  next ${s.get('budget', 0):4.2f}  "
              f"value {s.get('value', 0):5.2f} (total {s.get('value_total', 0):5.2f})  dry {s.get('dry', 0)} {tag}")


if __name__ == "__main__":
    {"run": run, "status": status,
     "score": lambda: print(json.dumps(score_round(load_state()), indent=1))}[sys.argv[1] if len(sys.argv) > 1 else "status"]()
