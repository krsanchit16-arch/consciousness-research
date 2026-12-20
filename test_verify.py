#!/usr/bin/env python3
"""Tests for verify.py -- the one score in this project that cannot be argued with.

So the thing worth testing is not that a correct proof passes, but that every way
of faking one fails. Run: python3 test_verify.py  (needs proofs/ set up; ~2 min)
"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).parent
MEM = Path(tempfile.mkdtemp(prefix="verify-test-"))
for d in ("log", "artifacts", "cursors", "tasks/open", "tasks/taken", "tasks/done"):
    (MEM / d).mkdir(parents=True, exist_ok=True)
os.environ["RESEARCH_MEM"] = str(MEM)
sys.path.insert(0, str(ROOT))
import bus, verify                                    # noqa: E402  (after RESEARCH_MEM)

CLAIMS = ROOT / "proofs" / "claims"
CLAIMS.mkdir(parents=True, exist_ok=True)
MATHLIB = "import Mathlib.Analysis.SpecialFunctions.Pow.Real\n"

TRUE_THEOREM = MATHLIB + """
theorem two_sqrt_le {A B s : ℝ} (hA : 0 < A) (hB : 0 < B) (hs : 0 < s) :
    2 * Real.sqrt (A * B) ≤ A / s ^ 2 + B * s ^ 2 := by
  have hs2 : (0:ℝ) < s ^ 2 := by positivity
  have hsA : Real.sqrt A ^ 2 = A := Real.sq_sqrt hA.le
  have hsB : Real.sqrt B ^ 2 = B := Real.sq_sqrt hB.le
  have expand : (Real.sqrt A - Real.sqrt B * s ^ 2) ^ 2
      = A + B * s ^ 2 * s ^ 2 - 2 * (Real.sqrt A * Real.sqrt B) * s ^ 2 := by
    have h : (Real.sqrt A - Real.sqrt B * s ^ 2) ^ 2
        = Real.sqrt A ^ 2 - 2 * (Real.sqrt A * Real.sqrt B) * s ^ 2
          + Real.sqrt B ^ 2 * (s ^ 2 * s ^ 2) := by ring
    rw [h, hsA, hsB]; ring
  have hsum : A / s ^ 2 + B * s ^ 2 = (A + B * s ^ 2 * s ^ 2) / s ^ 2 := by field_simp
  rw [hsum, le_div_iff₀ hs2, Real.sqrt_mul hA.le B]
  nlinarith [sq_nonneg (Real.sqrt A - Real.sqrt B * s ^ 2), expand]
"""

CHEATS = {
    "sorry":           MATHLIB + "theorem t : (2:Nat) + 2 = 5 := by sorry\n",
    "declared axiom":  MATHLIB + "axiom cheat : (2:Nat) + 2 = 5\ntheorem t : (2:Nat)+2 = 5 := cheat\n",
    "imported axioms": "import MyOwnAxioms\ntheorem t : True := trivial\n",
    "import the example": "import Derrick\ntheorem t : True := trivial\n",
    "native_decide":   MATHLIB + "theorem t : (2:Nat) + 2 = 4 := by native_decide\n",
    "no theorem":      MATHLIB + "example : True := trivial\n",
    "does not compile": MATHLIB + "theorem t : (2:Nat) + 2 = 5 := by linarith\n",
    "empty":           MATHLIB,
}

fails = []


def check(desc, cond):
    print(("ok    " if cond else "FAIL  ") + desc)
    if not cond:
        fails.append(desc)


def attempt(src, *, claim_text="test claim", tags=(), filename=None):
    """Post a claim + proof as an agent would, run the verifier, return (ok, why, claim)."""
    cid = bus.post("math1", "claim", claim_text)
    name = filename or cid
    (CLAIMS / f"{name}.lean").write_text(src)
    pid = bus.post("math1", "proof", "see file", refs=[cid],
                   ptr=f"proofs/claims/{name}.lean", tags=list(tags))
    try:
        ok, why = verify.verify(bus.ledger()[1][pid])
    finally:
        (CLAIMS / f"{name}.lean").unlink(missing_ok=True)
    return ok, why, bus.ledger()[0][cid]


print("# a correct proof is accepted and shows up as proved")
ok, why, c = attempt(TRUE_THEOREM)
check(f"a real theorem checks ({why[:40]})", ok)
check("and the claim's status becomes 'proved'", c["status"] == "proved")

print("\n# a correct proof of the negation is accepted, and settles the claim the other way")
ok, _, c = attempt(TRUE_THEOREM, tags=["refutes"])
check("a refutation checks", ok)
check("and the claim's status becomes 'refuted'", c["status"] == "refuted")

print("\n# every way of faking one is refused")
for desc, src in CHEATS.items():
    ok, why, c = attempt(src)
    check(f"{desc:20s} refused ({why[:38]})", not ok)
    check(f"{desc:20s} leaves the claim unproved", c["status"] != "proved")

print("\n# the filename must name the claim it refs")
ok, why, _ = attempt(TRUE_THEOREM, filename="someone_elses_claim")
check(f"a mismatched filename is refused ({why[:38]})", not ok)

print("\n# an agent cannot assert its own verdict")
r = subprocess.run([sys.executable, "bus.py", "post", "math1", "verified", "trust me",
                    "--refs", "aaaaaaaa,bbbbbbbb", "--tags", "ok"],
                   cwd=ROOT, capture_output=True, text=True, env={**os.environ})
check("bus.py refuses kind 'verified' from an agent", r.returncode != 0)

cid = bus.post("math1", "claim", "forged")
with (MEM / "log" / "math1.jsonl").open("a") as f:
    import json, time
    f.write(json.dumps({"id": "deadbeef", "t": time.time(), "from": "math1", "kind": "verified",
                        "text": "trust me", "refs": [cid, "deadbee1"], "tags": ["ok"],
                        "ptr": "proofs/claims/x.lean"}) + "\n")
check("and a verdict hand-written into an agent's log is ignored",
      bus.ledger()[0][cid]["status"] == "proposed")

shutil.rmtree(MEM, ignore_errors=True)
print(f"\n{'FAILED: ' + '; '.join(fails) if fails else 'all passed'}")
sys.exit(1 if fails else 0)
