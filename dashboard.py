#!/usr/bin/env python3
"""Live dashboard for the research panel. Stdlib only.

    python3 dashboard.py                 # http://127.0.0.1:8800
    python3 dashboard.py --port 9000
    python3 dashboard.py --snapshot out.html   # one self-contained static page

Reads, never writes, except POST /api/post, which lets the human steer by posting
to the bus as `human` (tasks, questions, claims, evidence, support, challenge), and
POST /api/ctl, which runs `spawn.sh start|pause|resume|stop` for one agent or all.

Before exposing it beyond localhost (e.g. through a tunnel), set a key:
    DASH_KEY=$(openssl rand -hex 16) python3 dashboard.py   # open http://host:8800/?key=$DASH_KEY
"""
import argparse, hmac, json, os, re, subprocess, time, urllib.parse, urllib.request
from collections import deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

import bus

ROOT = Path(__file__).parent
LOGS = ROOT / "logs"
KEEP = 300  # activity events kept per agent


def roster():
    out = []
    f = bus.MEM / "roster.tsv"  # fund.py's active roster, if a funded run has started
    for line in (f if f.exists() else ROOT / "agents.tsv").read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            name, persona, model, tags = (line.split("\t") + [""] * 4)[:4]
            out.append({"name": name, "persona": persona, "model": model, "tags": tags.split(",")})
    return out


class Tail:
    """Incrementally parse an agent's stream-json log: recent activity + token totals."""
    def __init__(self, path):
        self.path, self.off = path, 0
        self.events = deque(maxlen=KEEP)
        self.tokens = {"in": 0, "out": 0, "cache_read": 0}
        self.cost, self.seen, self.last_t, self.model = 0.0, set(), 0.0, None

    def update(self):
        if not self.path.exists() or self.path.stat().st_size < self.off:
            return self
        with open(self.path, "rb") as f:
            f.seek(self.off)
            chunk = f.read()
        end = chunk.rfind(b"\n") + 1  # only complete lines
        self.off += end
        for raw in chunk[:end].splitlines():
            try:
                self._event(json.loads(raw))
            except (ValueError, KeyError, TypeError):
                continue
        if end:
            self.last_t = self.path.stat().st_mtime
        return self

    def _add(self, kind, text):
        self.events.append({"k": kind, "t": time.time(), "x": text[:2000]})

    def _event(self, e):
        typ = e.get("type")
        if typ == "system" and e.get("subtype") == "init":
            self.model = e.get("model")
            self._add("start", f"session started · {self.model}")
        elif typ == "assistant":
            m = e["message"]
            if m.get("id") not in self.seen and m.get("usage"):
                self.seen.add(m.get("id"))
                u = m["usage"]
                self.tokens["in"] += u.get("input_tokens", 0) + u.get("cache_creation_input_tokens", 0)
                self.tokens["cache_read"] += u.get("cache_read_input_tokens", 0)
                self.tokens["out"] += u.get("output_tokens", 0)
            for b in m.get("content", []):
                if b.get("type") == "thinking" and b.get("thinking"):
                    self._add("think", b["thinking"])
                elif b.get("type") == "text" and b.get("text"):
                    self._add("say", b["text"])
                elif b.get("type") == "tool_use":
                    i = b.get("input", {})
                    desc = i.get("command") or i.get("file_path") or i.get("pattern") or i.get("query") or json.dumps(i)[:300]
                    self._add("tool", f"{b.get('name')}: {desc}")
        elif typ == "user":
            for b in e.get("message", {}).get("content", []):
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    c = b.get("content")
                    if isinstance(c, list):
                        c = " ".join(x.get("text", "") for x in c if isinstance(x, dict))
                    self._add("err" if b.get("is_error") else "result", str(c or ""))
        elif typ == "result":
            self.cost = e.get("total_cost_usd", self.cost)
            self._add("end", f"run ended ({e.get('subtype')}) · {e.get('num_turns')} turns · ${self.cost:.2f}")


TAILS = {}

# Crosswalk heatmap: which theory quantity is being discussed, in which field.
# Patterns are matched (JS-side) against message text; columns against message tags + author's field.
TERM_PATTERNS = {
    "T, awareness": r"\bT\b|awareness|temperature",
    "p_i, branch weights": r"\bp_i\b|branch weight|branches",
    "E_i = F[ψ_i]": r"\bE_i\b|free energy|F\[ψ",
    "S, entropy": r"\bS\b|entropy",
    "R, boundary width": r"\bR\b|boundary|width",
    "N, attention budget": r"\bN\b|budget|normalis|normaliz",
    "κ, anchor stiffness": r"κ|kappa|anchor",
    "D, noise": r"\bD\b|noise",
    "ψ = √ρ e^{iθ}": r"ψ|\bpsi\b|order parameter|Lagrangian",
    "ρ, light": r"ρ|\brho\b|prakasha|\blight\b",
    "θ, phase": r"θ|theta|\bphase\b|vimarsha",
    "T_c, symmetry break": r"T_c|symmetry.break|Mexican hat|Goldstone|critical",
    "Droplet (self)": r"droplet|Q-ball|self-bound|purusha",
    "Knot (matter)": r"\bknots?\b|vortex|vortices|winding|Kibble",
    "Layers / minima of F": r"\blayers?\b|minima|tattva",
    "Layer jump": r"\bjumps?\b|tunnel|Kramers|Coleman|bubble|shaktipata",
    "Phase lock (oneness)": r"phase.lock|oneness|synchron",
    "Gaussian overlap (swap puzzle)": r"Gaussian|overlap|swap|Bhattacharyya",
}
COLUMN_FIELDS = {"Math / physics": ["math", "physics"], "Neuroscience": ["neuro"], "Biology": ["bio"],
                 "AI / ML": ["ai"], "Kashmir Shaivism": ["shaivism"], "Other philosophy": ["philosophy"]}


def crosswalk():
    rows = [l for l in (ROOT / "CROSSWALK.md").read_text().splitlines() if l.startswith("|")]
    cells = lambda l: [c.strip() for c in l.strip().strip("|").split("|")]
    head, body = cells(rows[0]), [cells(l) for l in rows[2:]]
    cols = [{"name": h, "fields": COLUMN_FIELDS.get(h, [])} for h in head[1:]]
    terms = [{"label": r[0], "pattern": TERM_PATTERNS.get(r[0], re.escape(r[0])), "cells": r[1:]} for r in body]
    return {"cols": cols, "terms": terms}


def history(since=0.0):
    _, msgs = bus.ledger()
    return [{k: m[k] for k in ("id", "t", "from", "kind", "refs", "tags", "text")} | {"ptr": m.get("ptr")}
            for m in sorted(msgs.values(), key=lambda m: m["t"]) if m["t"] > since]


def alive(name):
    """None if not running, else "paused" or "running"."""
    try:
        pid = int((LOGS / f"{name}.pid").read_text())
        os.kill(pid, 0)
        st = (Path("/proc") / str(pid) / "stat").read_text().rsplit(")", 1)[1].split()[0]
        return "paused" if st == "T" else "running"
    except (OSError, ValueError, IndexError):
        return None


def jev_up():
    try:
        with urllib.request.urlopen("http://127.0.0.1:8017/health", timeout=0.5) as r:
            return json.load(r).get("status") == "ready"
    except Exception:
        return False


def state(detail_all=False):
    claims, msgs = bus.ledger()
    now = time.time()
    taken = {p.stem.rsplit("@", 1)[1]: p.stem.rsplit("@", 1)[0]
             for p in (bus.MEM / "tasks" / "taken").glob("*@*.md")}
    agents = []
    for a in roster():
        n = a["name"]
        t = TAILS.setdefault(n, Tail(LOGS / f"{n}.jsonl")).update()
        notes = bus.MEM / "notes" / f"{n}.md"
        posts = [m for m in msgs.values() if m["from"] == n]
        last_tool = next((e["x"] for e in reversed(t.events) if e["k"] in ("tool", "say", "think", "end")), "")
        run = alive(n)
        agents.append({**a, "running": run,
                       "status": "paused" if run == "paused" else
                                 "running" if run and now - t.last_t < 120 else "quiet" if run else
                                 ("stopped" if t.last_t else "not started"),
                       "idle_s": int(now - t.last_t) if t.last_t else None,
                       "task": taken.get(n), "last": last_tool[:240], "tokens": t.tokens, "cost": t.cost,
                       "posts": len(posts), "notes": notes.read_text() if notes.exists() else "",
                       "activity": list(t.events) if detail_all else None})
    tasks = {k: [p.stem for p in sorted((bus.MEM / "tasks" / k).glob("*.md"))] for k in ("open", "taken", "done")}
    feed = sorted(msgs.values(), key=lambda m: -m["t"])[:150]
    cl = [{"id": c["id"], "from": c["from"], "kind": c["kind"], "text": c["text"], "status": c["status"],
           "sup": sorted(c["sup"]), "chal": len(c["open_ch"]), "ev": len(c["ev"]), "tags": c["tags"],
           "proof": c["proof"], "refuted": c["refuted"]}
          for c in sorted(claims.values(), key=lambda c: (c["status"] not in ("contested", "refuted"), -c["t"]))]
    fs = bus.MEM / "funding_state.json"
    funding = None
    if fs.exists():
        import fund  # lazy: only for funded runs
        st = json.loads(fs.read_text())
        funding = {"round": st["round"], "cap": round(fund.cap(st), 2), "spent": round(fund.team_spent(st), 2),
                   "agents": {n: {k: a.get(k) for k in ("budget", "value", "value_total", "fundable", "dry", "best")}
                              for n, a in st["agents"].items()}, "retired": st["retired"]}
    try:
        import questions
        qs = questions.status()
        qrows = sorted(qs.values(), key=lambda q: (questions.RANK[q["label"]], q["rung"], q["id"]))
        qbank = {"coverage": questions.coverage(qs),
                 "rows": [{k: q[k] for k in ("id", "name", "label", "rung", "section")} for q in qrows]}
    except Exception:
        qbank = None
    out = {"t": now, "score": bus.score(), "funding": funding, "jev": jev_up(), "agents": agents, "live": True,
           "questions": qbank,
           "budget": float(os.environ.get("BUDGET_USD", "2")), "tasks": tasks,
           "feed": feed, "claims": cl}
    if detail_all:
        out |= {"history": history(), "crosswalk": crosswalk()}
    return out


def activity(name):
    t = TAILS.setdefault(name, Tail(LOGS / f"{name}.jsonl")).update()
    return {"name": name, "activity": list(t.events)}


KEY = os.environ.get("DASH_KEY", "")
ACTIONS = ("start", "pause", "resume", "stop")


def control(agent, action):
    """Run spawn.sh for one agent or all ("all")."""
    names = [a["name"] for a in roster()]
    if action not in ACTIONS or (agent != "all" and agent not in names):
        raise ValueError(f"action must be one of {ACTIONS}; agent 'all' or one of {names}")
    r = subprocess.run(["./spawn.sh", action] + ([] if agent == "all" else [agent]), cwd=ROOT,
                       capture_output=True, text=True, timeout=60, start_new_session=False)
    return (r.stdout + r.stderr).strip() or "nothing to do"


def human_post(d):
    """Post to the bus as `human`: a task (name, text, for) or any message kind."""
    split = lambda s: [x.strip() for x in (s or "").split(",") if x.strip()]
    if d["kind"] == "task":
        name = "".join(ch if ch.isalnum() or ch == "-" else "-" for ch in d.get("name") or "")[:40].strip("-")
        if not name:
            raise ValueError("a task needs a short name")
        return bus.task_new(name, d["text"], split(d.get("for")))
    if d["kind"] not in bus.KINDS:
        raise ValueError(f"kind must be task or one of {bus.KINDS}")
    if len(d["text"]) > bus.MAX_TEXT:
        raise ValueError(f"max {bus.MAX_TEXT} chars; put detail in an artifact")
    return bus.post("human", d["kind"], d["text"], split(d.get("refs")), split(d.get("tags")))


class H(BaseHTTPRequestHandler):
    def _send(self, code, body, ctype="application/json", cookie=None):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        if cookie:
            self.send_header("Set-Cookie", f"key={cookie}; Path=/; HttpOnly; SameSite=Strict; Max-Age=2592000")
        self.end_headers()
        self.wfile.write(data)

    def _authed(self):
        """With DASH_KEY set, every request needs it: ?key= once, then the cookie."""
        if not KEY:
            return True
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query).get("key", [""])[0]
        c = dict(x.strip().split("=", 1) for x in (self.headers.get("Cookie") or "").split(";") if "=" in x).get("key", "")
        return hmac.compare_digest(q, KEY) or hmac.compare_digest(c, KEY)

    def do_GET(self):
        if not self._authed():
            return self._send(401, b"locked: open the link with ?key=...", "text/plain")
        if urllib.parse.urlparse(self.path).path == "/":
            return self._send(200, (ROOT / "dashboard.html").read_bytes(), "text/html; charset=utf-8", cookie=KEY or None)
        if self.path == "/api/state":
            return self._send(200, state())
        if self.path.startswith("/api/history"):
            q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
            return self._send(200, history(float(q.get("since", ["0"])[0])))
        if self.path == "/api/crosswalk":
            return self._send(200, crosswalk())
        if urllib.parse.urlparse(self.path).path == "/nerve.html":
            import nerve                       # imported late: corpus() is not cheap
            return self._send(200, nerve.page().encode(), "text/html; charset=utf-8")
        if self.path.startswith("/api/agent/"):
            return self._send(200, activity(self.path.rsplit("/", 1)[1]))
        self._send(404, {"error": "not found"})

    def do_POST(self):
        if not self._authed():
            return self._send(401, {"error": "locked"})
        if self.path not in ("/api/post", "/api/ctl"):
            return self._send(404, {"error": "not found"})
        try:
            d = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            if self.path == "/api/ctl":
                return self._send(200, {"ok": control(d["agent"], d["action"])})
            return self._send(200, {"ok": human_post(d)})
        except (ValueError, KeyError, TypeError, subprocess.TimeoutExpired) as e:
            self._send(400, {"error": str(e)})

    def log_message(self, *a):
        pass


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--port", type=int, default=8800)
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--snapshot", help="write a self-contained static HTML page and exit")
    ap.add_argument("--relay", type=int, metavar="MIN", help="with --snapshot: page for claude.ai that queues "
                    "commands for relay.py; MIN = minutes between refreshes")
    a = ap.parse_args()
    if a.snapshot:
        html = (ROOT / "dashboard.html").read_text()
        st = state(detail_all=True) | {"live": False, "relay": a.relay}
        for ag in st["agents"]:  # keep the page small: recent activity only
            ag["activity"] = [e | {"x": e["x"][:600]} for e in ag["activity"][-80:]]
        snap = json.dumps(st).replace("</", "<\\/")
        Path(a.snapshot).write_text(html.replace("<!--SNAPSHOT-->", f"<script>window.SNAPSHOT={snap}</script>"))
        import nerve                           # sibling file: the nerve panel's iframe loads it
        nerve.build(Path(a.snapshot).with_name("nerve.html"))
        return print(f"wrote {a.snapshot}")
    print(f"dashboard on http://{a.host}:{a.port}")
    ThreadingHTTPServer((a.host, a.port), H).serve_forever()


if __name__ == "__main__":
    main()
