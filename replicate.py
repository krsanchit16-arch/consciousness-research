#!/usr/bin/env python3
"""Re-run an agent's analysis from the raw data and check it produces the numbers it claimed.

Why this exists: verify.py gives mathematical claims a check nobody can argue with -- it
compiles or it does not. Empirical claims had no such check. An agent could write "PCI falls
from 0.43 to 0.21 across loss of consciousness in the propofol set" and the panel's only
recourse was to believe it. Peers supporting it are taking its word; the referee reading it
cold is rating prose. That is the weakest link in the whole programme, and it sits exactly
where the theory most needs to be strong.

So: an empirical claim comes with a script, and the machine runs the script.

Protocol
  agent:      analyses/<claim_id>.py    the analysis. Declares DATA = [(url, sha256), ...]
                                        and prints ONE json object of results to stdout.
              analyses/<claim_id>.json  the numbers it says that script produces.
                                        Each declared file is placed at data/<filename>, so the
                                        script opens "data/trace.csv", not a path of its own.
              python3 replicate.py check <claim_id>     # as often as it likes, posts nothing
              bus.py post <me> measure "<what the data shows>" --refs <claim_id> \
                      --ptr analyses/<claim_id>.py
  replicator: python3 replicate.py all
              -> appends one 'replicated' message per measure, tagged ok or fail.

What the machine establishes, without any judgement:
  - the data is the data. Each file is downloaded here, from the URL the script declares, and
    its sha256 must match the declaration. An agent cannot point at a file it edited, and
    cannot quietly swap the dataset later: the hash is in the committed script.
  - the numbers are the script's. The claimed json must equal the script's own stdout. An agent
    cannot round a result toward the theory on the way into the message.
  - the script does the work. It runs twice, in a scratch directory holding only the declared
    data, with the network cut off inside Python. Both runs must agree exactly, so a result
    that depends on an unseeded random draw -- or on anything the script fetches while running
    -- fails instead of passing by luck.
  - whether a prediction passed. Its script must also print "verdict": held, failed or void,
    computed from the rule the prediction stated. A failed prediction becomes `refuted`.

What it does NOT establish, and nobody should read it as establishing: that the analysis is the
right analysis for the claim. A script can faithfully compute something irrelevant. This checks
that the number is real, not that it means what the claim says it means. Same limit verify.py
has, and it is worth stating twice.

Only this script may write 'replicated' (bus.post refuses it otherwise), and the ledger honours
'replicated' only from the author name `replicator`.
"""
import ast, hashlib, json, os, re, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

import bus

ROOT = Path(__file__).parent
ANALYSES = ROOT / "analyses"
CACHE = ROOT / "sources" / "data" / ".cache"
TIMEOUT = 1800
MAXBYTES = 400 * 1024 * 1024
RTOL = 1e-6
VERDICTS = ("held", "failed", "void")
UA = "consciousness-research/1.0 (automated research agent)"

# Ways to make a script "agree with itself" without doing the analysis, or to reach outside the
# scratch directory it is given. None has a use in an analysis of a declared dataset.
BANNED = ["subprocess", "socket", "urllib", "requests", "httpx", "os.system", "eval(", "exec(",
          "__import__", "ctypes", "sys.path", "/home/", "shutil.copy", "open('/", 'open("/']

# Blocks the network inside the child: imported automatically from PYTHONPATH at interpreter
# start, before the analysis runs. Belt and braces with the BANNED list, which a script could
# otherwise dodge with importlib.
SITE = """import socket
def _no(*a, **k): raise OSError("replicate.py: no network inside an analysis")
socket.socket = _no; socket.create_connection = _no; socket.getaddrinfo = _no
"""


def declared_data(src):
    """The DATA = [(url, sha256), ...] literal, read without executing the script."""
    for node in ast.parse(src).body:
        if isinstance(node, ast.Assign) and any(getattr(t, "id", "") == "DATA" for t in node.targets):
            try:
                v = ast.literal_eval(node.value)
            except ValueError:
                return None, "DATA must be a plain literal list of (url, sha256) pairs"
            if not v:
                return None, "DATA is empty: an analysis with no data is not a measurement"
            for item in v:
                if not (isinstance(item, (list, tuple)) and len(item) == 2):
                    return None, f"DATA entry {item!r} is not a (url, sha256) pair"
                u, h = item
                if not str(u).startswith(("http://", "https://")):
                    return None, f"{u!r} is not an http(s) url"
                if not re.fullmatch(r"[0-9a-f]{64}", str(h)):
                    return None, f"{h!r} is not a sha256 hex digest"
            return v, None
    return None, "no DATA = [(url, sha256), ...] at the top level"


def obtain(url, want):
    """Download (or reuse a cached copy) and check the digest. Returns (path, None) or (None, why)."""
    CACHE.mkdir(parents=True, exist_ok=True)
    dest = CACHE / want
    if not dest.exists():
        req = urllib.request.Request(url, headers={"User-Agent": UA})
        try:
            with urllib.request.urlopen(req, timeout=300) as r, open(dest, "wb") as f:
                n = 0
                while chunk := r.read(1 << 20):
                    n += len(chunk)
                    if n > MAXBYTES:
                        f.close(); dest.unlink(); return None, f"{url} exceeds {MAXBYTES} bytes"
                    f.write(chunk)
        except Exception as e:
            dest.unlink(missing_ok=True)
            return None, f"could not fetch {url}: {str(e)[:120]}"
    got = hashlib.sha256(dest.read_bytes()).hexdigest()
    if got != want:
        dest.unlink()
        return None, f"{url} hashes to {got[:16]}..., not the declared {want[:16]}..."
    return dest, None


def run_once(script, work, env):
    # Not -I/-S: those ignore PYTHONPATH and skip site, which would skip sitecustomize and
    # leave the network open inside the analysis. The environment is clean because it is built
    # from scratch below, not because the interpreter is isolating us from it.
    r = subprocess.run([sys.executable, str(work / "analysis.py")], cwd=work, env=env,
                       capture_output=True, text=True, timeout=TIMEOUT)
    if r.returncode:
        return None, f"the analysis exited {r.returncode}: {(r.stderr or '')[-300:]}"
    try:
        out = json.loads(r.stdout.strip())
    except ValueError:
        return None, f"stdout is not one json object: {r.stdout[:200]!r}"
    if not isinstance(out, dict) or not out:
        return None, "the analysis must print a non-empty json object of results"
    return out, None


def compare(claimed, got):
    if set(claimed) != set(got):
        miss, extra = set(claimed) - set(got), set(got) - set(claimed)
        return f"claimed keys {sorted(miss)} absent, {sorted(extra)} unclaimed" if (miss or extra) else None
    for k, c in claimed.items():
        g = got[k]
        if isinstance(c, (int, float)) and isinstance(g, (int, float)) and not isinstance(c, bool):
            if abs(g - c) > RTOL * max(1.0, abs(g)):
                return f"claimed {k}={c}, the script produces {g}"
        elif c != g:
            return f"claimed {k}={c!r}, the script produces {g!r}"
    return None


def check(claim_id):
    """(ok, reason). Downloads, runs twice, compares. Writes nothing to the bus."""
    script, claimed_f = ANALYSES / f"{claim_id}.py", ANALYSES / f"{claim_id}.json"
    if not script.exists():
        return False, f"no analyses/{claim_id}.py"
    if not claimed_f.exists():
        return False, f"no analyses/{claim_id}.json saying what that script produces"
    src = script.read_text()
    for b in BANNED:
        if b in src:
            return False, f"the analysis may not use {b!r}"
    data, why = declared_data(src)
    if why:
        return False, why
    try:
        claimed = json.loads(claimed_f.read_text())
    except ValueError as e:
        return False, f"{claim_id}.json is not valid json: {e}"
    if not isinstance(claimed, dict) or not claimed:
        return False, f"{claim_id}.json must be a non-empty object of claimed results"
    if why := verdict_problem(claim_id, src, claimed):
        return False, why

    work = Path(tempfile.mkdtemp(prefix="replicate-"))
    try:
        (work / "data").mkdir()
        for url, h in data:
            src_f, why = obtain(url, h)
            if why:
                return False, why
            # under data/, never beside the script: a declared url ending in .py would
            # otherwise sit on sys.path and be imported by the analysis instead of a module.
            shutil.copy(src_f, work / "data" / Path(url.split("?")[0]).name)
        shutil.copy(script, work / "analysis.py")
        (work / "sitecustomize.py").write_text(SITE)
        env = {"PATH": os.environ.get("PATH", ""), "HOME": str(work), "PYTHONPATH": str(work),
               "PYTHONHASHSEED": "0"}
        first, why = run_once(script, work, env)
        if why:
            return False, why
        second, why = run_once(script, work, env)
        if why:
            return False, f"the second run failed where the first did not: {why}"
        if first != second:
            return False, "two runs of the same script disagree; seed it or remove the randomness"
        if why := compare(claimed, first):
            return False, why
        return True, f"{len(data)} file(s), {len(first)} result(s) reproduced"
    finally:
        shutil.rmtree(work, ignore_errors=True)


def verdict_problem(claim_id, src, claimed):
    """A prediction's analysis must rule on the prediction itself: held, failed or void, computed
    by the script from the rule stated in advance. bus.ledger marks a failed one refuted."""
    c = bus.ledger()[0].get(claim_id)
    if not c or c["kind"] != "prediction":
        return None
    if claimed.get("verdict") not in VERDICTS:
        return f'{claim_id} is a prediction: the results need "verdict", one of {", ".join(VERDICTS)}'
    if "held" not in src or "failed" not in src:
        return "the script must compute the verdict, so it has to be able to print both held and failed"
    return None


def analysis_digest(claim_id):
    """One digest over the script and the claimed numbers: a verdict is about those bytes."""
    h = hashlib.sha256()
    for f in (ANALYSES / f"{claim_id}.py", ANALYSES / f"{claim_id}.json"):
        h.update(f.read_bytes() if f.is_file() else b"gone")
    return h.hexdigest()[:16]


def verdicts():
    """Measure messages still to rule on. Never judged, or judged against an analysis that has
    since changed -- otherwise an agent could get a measurement accepted and then edit the
    script or the claimed numbers underneath it, and the claim would keep resting on 'data'."""
    _, msgs = bus.ledger()
    judged = {}
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["kind"] == "replicated" and m["from"] == bus.REPLICATOR and len(m["refs"]) == 2:
            judged[m["refs"][1]] = next((t[4:] for t in m["tags"] if t.startswith("sha:")), None)
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["kind"] == "measure" and m["refs"]:
            if m["id"] in judged and judged[m["id"]] == analysis_digest(m["refs"][0]):
                continue
            ok, why = check(m["refs"][0])
            yield m, ok, why


def main():
    cmd = sys.argv[1] if len(sys.argv) > 1 else "all"
    if cmd == "check":
        ok, why = check(sys.argv[2])
        print(("ok: " if ok else "not accepted: ") + why)
        sys.exit(0 if ok else 1)
    n = 0
    for m, ok, why in verdicts():
        v = json.loads((ANALYSES / f"{m['refs'][0]}.json").read_text()).get("verdict") if ok else None
        os.environ["BUS_REPLICATOR"] = "1"
        try:
            bus.post(bus.REPLICATOR, "replicated", why[:bus.MAX_TEXT],
                     refs=[m["refs"][0], m["id"]],
                     tags=["ok" if ok else "fail", "sha:" + analysis_digest(m["refs"][0])]
                     + ([f"verdict:{v}"] if v in VERDICTS else []),
                     ptr=f"analyses/{m['refs'][0]}.py" if ok else None)
        finally:
            os.environ.pop("BUS_REPLICATOR", None)
        print(f"{m['refs'][0]} {'ok' if ok else 'FAIL'}: {why}")
        n += 1
    if not n:
        print("nothing new to replicate")


if __name__ == "__main__":
    main()
