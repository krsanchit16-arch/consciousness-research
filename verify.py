#!/usr/bin/env python3
"""Machine-check Lean proofs attached to claims. Stdlib only. No model is consulted.

Why this exists: every other signal in this project is a judgement -- a referee
score, a peer support, an audit axis -- and an agent that writes well can move a
judgement without being right. A proof obligation cannot be moved that way. It
compiles or it does not.

Protocol
  agent:    writes proofs/claims/<claim_id>.lean, then
            python3 verify.py check proofs/claims/<claim_id>.lean <claim_id>   # as often as it likes
            bus.py post <me> proof "<what it proves>" --refs <claim_id> --ptr proofs/claims/<claim_id>.lean
  verifier: python3 verify.py all
            -> appends one 'verified' message per proof, tagged ok or fail.

`check` runs exactly the same test as `all` but writes nothing, so an agent can
iterate against the kernel until it compiles instead of posting blind.

A proof may cut either way. Posted plain, it proves the claim (status: proved).
Posted with `--tags refutes`, it proves the negation (status: refuted) -- which is
worth exactly as much, and is the more common outcome for a claim stated loosely.

Only this script may write 'verified' (bus.post refuses it otherwise), and the
ledger honours 'verified' only from the author name `verifier`. So an agent can
assert a proof but cannot assert that it checks.

Accepted only if ALL of:
  1. the path is under proofs/claims/ and names the claim it refs;
  2. every `import` is Mathlib* (so it cannot import its own axioms, and cannot lean on
     work someone else already did -- proofs/Derrick.lean is to read, not to apply);
  3. the source contains none of BANNED (sorry, axiom, native_decide, ...);
  4. it declares at least one theorem or lemma;
  5. `lake env lean` exits 0 with no error and no 'sorry' warning.
"""
import hashlib, json, os, re, subprocess, sys
from pathlib import Path
import bus

ROOT = Path(__file__).parent
PROOFS = ROOT / "proofs"
CLAIMS = PROOFS / "claims"
TIMEOUT = 900

# Ways to make `lean` accept a non-proof. Each is an escape from the kernel or a
# hole in it; none has a legitimate use in a one-file lemma about real numbers.
BANNED = ["sorry", "admit", "axiom", "native_decide", "implemented_by", "@[extern",
          "unsafe", "Lean.ofReduceBool", "Lean.trustCompiler", "opaque"]


def check(path: Path, claim_id: str):
    """Return (ok, reason). Pure: reads the file, runs lean, writes nothing."""
    try:
        rel = path.resolve().relative_to(CLAIMS.resolve())
    except ValueError:
        return False, f"must live under proofs/claims/, not {path}"
    if rel.stem != claim_id:
        return False, f"file is {rel.stem}.lean but refs claim {claim_id}"
    src = path.read_text()
    for imp in re.findall(r"^\s*import\s+(\S+)", src, re.M):
        if not imp.startswith("Mathlib"):
            return False, f"import {imp} is not allowed (Mathlib only)"
    for b in BANNED:
        if re.search(rf"(?<![A-Za-z0-9_]){re.escape(b)}(?![A-Za-z0-9_])", src):
            return False, f"source contains {b!r}"
    if not re.search(r"^\s*(theorem|lemma)\s", src, re.M):
        return False, "declares no theorem or lemma"
    env = {**os.environ, "PATH": f"{Path.home()}/.elan/bin:" + os.environ.get("PATH", "")}
    try:
        r = subprocess.run(["lake", "env", "lean", str(path.resolve())], cwd=PROOFS,
                           capture_output=True, text=True, timeout=TIMEOUT, env=env)
    except FileNotFoundError:
        return False, "lake not installed; run proofs/fetch.sh"
    except subprocess.TimeoutExpired:
        return False, f"lean did not finish in {TIMEOUT}s"
    out = (r.stdout + r.stderr).strip()
    if "sorry" in out:
        return False, "lean reports a sorry: " + out[:200]
    if r.returncode != 0:
        return False, "lean failed: " + (out[:300] or f"exit {r.returncode}")
    return True, "checks against the kernel"


def digest_of(ptr):
    f = ROOT / (ptr or "")
    return hashlib.sha256(f.read_bytes()).hexdigest()[:16] if f.is_file() else "gone"


def pending():
    """Proof messages still to rule on, newest last: never judged, or judged against a file
    that has since changed. A verdict is about a file, not a filename -- without the second
    case an agent could get a proof accepted and then edit it, and the claim would keep its
    'proved' status over a file that no longer compiles. (An agent did exactly that, by
    accident, while rewriting one of its own.)"""
    _, msgs = bus.ledger()
    judged = {}
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["kind"] == "verified" and m["from"] == bus.VERIFIER and len(m["refs"]) == 2:
            judged[m["refs"][1]] = next((t[4:] for t in m["tags"] if t.startswith("sha:")), None)
    out = []
    for m in sorted(msgs.values(), key=lambda m: m["t"]):
        if m["kind"] != "proof":
            continue
        if m["id"] not in judged or judged[m["id"]] != digest_of(m.get("ptr")):
            out.append(m)
    return out


def verify(m):
    claim = m["refs"][0] if m["refs"] else ""
    ptr = m.get("ptr") or ""
    if not claim:
        ok, why = False, "a proof must ref exactly one claim id"
    elif not ptr:
        ok, why = False, "no --ptr: attach the .lean file"
    elif not (ROOT / ptr).exists():
        ok, why = False, f"{ptr} does not exist"
    else:
        ok, why = check(ROOT / ptr, claim)
    prev = os.environ.get("BUS_VERIFIER")
    os.environ["BUS_VERIFIER"] = "1"          # scoped: do not leave the gate open
    try:
        bus.post(bus.VERIFIER, "verified", why[:bus.MAX_TEXT],
                 refs=[claim or m["id"], m["id"]],
                 tags=["ok" if ok else "fail", "sha:" + digest_of(ptr)],
                 ptr=ptr or None)
    finally:
        os.environ.pop("BUS_VERIFIER", None) if prev is None else os.environ.update(BUS_VERIFIER=prev)
    return ok, why


if __name__ == "__main__":
    CLAIMS.mkdir(parents=True, exist_ok=True)
    arg = sys.argv[1] if len(sys.argv) > 1 else "all"
    if arg == "check":                      # dry run: same test, no message posted
        if len(sys.argv) != 4:
            sys.exit("usage: verify.py check <path.lean> <claim_id>")
        ok, why = check(Path(sys.argv[2]), sys.argv[3])
        print(("ok   " if ok else "FAIL ") + why)
        sys.exit(0 if ok else 1)
    if arg == "all":
        todo = pending()
    else:
        _, msgs = bus.ledger()
        todo = [msgs[arg]]
    for m in todo:
        ok, why = verify(m)
        print(f"{'ok  ' if ok else 'FAIL'} {m['id']} by {m['from']} -> {m['refs'][:1]}: {why}")
    if not todo:
        print("(no unverified proofs)")
