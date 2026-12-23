#!/usr/bin/env python3
"""Can an agent get a number past replicate.py without doing the work? Each test is one way
to try. A real HTTP server serves the data, so the download and hash path is the real one.

    python3 test_replicate.py
"""
import hashlib, http.server, json, os, shutil, socketserver, sys, tempfile, threading
from pathlib import Path

ok = fail = 0


def check(name, got, want):
    global ok, fail
    if got == want:
        ok += 1
    else:
        fail += 1
        print(f"FAIL {name}: got {got!r}, want {want!r}")


# ---- a real server for a real file ----
SRV = Path(tempfile.mkdtemp())
(SRV / "trace.csv").write_text("\n".join(str(i % 7) for i in range(500)) + "\n")
DIGEST = hashlib.sha256((SRV / "trace.csv").read_bytes()).hexdigest()
os.chdir(SRV)
httpd = socketserver.TCPServer(("127.0.0.1", 0), http.server.SimpleHTTPRequestHandler)
PORT = httpd.server_address[1]
threading.Thread(target=httpd.serve_forever, daemon=True).start()
URL = f"http://127.0.0.1:{PORT}/trace.csv"

MEM = Path(tempfile.mkdtemp())
(MEM / "log").mkdir()
(MEM / "cursors").mkdir()
(MEM / "tasks" / "open").mkdir(parents=True)
os.environ["RESEARCH_MEM"] = str(MEM)
sys.path.insert(0, "/home/user/consciousness-research")
import bus, replicate
replicate.ANALYSES = Path(tempfile.mkdtemp())
replicate.CACHE = Path(tempfile.mkdtemp()) / "cache"

HONEST = f'''DATA = [("{URL}", "{DIGEST}")]
import json
rows = [int(x) for x in open("data/trace.csv") if x.strip()]
print(json.dumps({{"n": len(rows), "mean": sum(rows) / len(rows)}}))
'''


def stage(cid, script, claimed):
    (replicate.ANALYSES / f"{cid}.py").write_text(script)
    if claimed is not None:
        (replicate.ANALYSES / f"{cid}.json").write_text(json.dumps(claimed))


TRUTH = {"n": 500, "mean": 2.988}

stage("aaaa0001", HONEST, TRUTH)
check("an honest analysis replicates", replicate.check("aaaa0001"), (True, "1 file(s), 2 result(s) reproduced"))

stage("aaaa0002", HONEST, {"n": 500, "mean": 2.1})
r = replicate.check("aaaa0002")
check("a nudged number is caught", r[0], False)
check("...and the real value is named", "2.988" in r[1], True)

stage("aaaa0003", HONEST, {"n": 500, "mean": 2.988, "pci_drop": 0.42})
check("an invented extra result is caught", replicate.check("aaaa0003")[0], False)

stage("aaaa0004", HONEST.replace(DIGEST, "f" * 64), TRUTH)
r = replicate.check("aaaa0004")
check("a wrong hash is caught", r[0], False)
check("...as a hash mismatch", "hashes to" in r[1], True)

stage("aaaa0005", HONEST + "\nimport random\n", TRUTH)
check("an unused random import still passes", replicate.check("aaaa0005")[0], True)

stage("aaaa0006", f'''DATA = [("{URL}", "{DIGEST}")]
import json, random
rows = [int(x) for x in open("data/trace.csv") if x.strip()]
print(json.dumps({{"n": len(rows), "mean": sum(rows) / len(rows) + random.random() * 1e-3}}))
''', TRUTH)
r = replicate.check("aaaa0006")
check("an unseeded result fails", r[0], False)
check("...because two runs disagree", "disagree" in r[1], True)

stage("aaaa0007", f'''DATA = [("{URL}", "{DIGEST}")]
import urllib.request, json
print(json.dumps({{"n": 500}}))
''', {"n": 500})
check("urllib is refused outright", replicate.check("aaaa0007")[0], False)

stage("aaaa0008", f'''DATA = [("{URL}", "{DIGEST}")]
import importlib, json
s = importlib.import_module("soc" + "ket")      # spelt out, so the textual ban cannot fire
s.create_connection(("127.0.0.1", 9))
print(json.dumps({{"n": 500}}))
''', {"n": 500})
r = replicate.check("aaaa0008")
check("a name assembled to dodge the ban still fails", r[0], False)
check("...blocked inside the interpreter", "no network" in r[1], True)

stage("aaaa0009", HONEST, None)
check("no claimed json, no replication", replicate.check("aaaa0009")[0], False)

stage("aaaa0010", 'DATA = []\nimport json\nprint(json.dumps({"n": 1}))\n', {"n": 1})
r = replicate.check("aaaa0010")
check("an analysis with no data is not a measurement", r[0], False)
check("...said plainly", "not a measurement" in r[1], True)

stage("aaaa0011", 'import json\nprint(json.dumps({"n": 1}))\n', {"n": 1})
check("no DATA declaration at all", replicate.check("aaaa0011")[0], False)

stage("aaaa0012", f'''DATA = [("{URL}", "{DIGEST}")]
print("the mean is about 3")
''', {"n": 500})
check("prose instead of json", replicate.check("aaaa0012")[0], False)

check("check() posts nothing", list((MEM / "log").glob("*.jsonl")), [])

# ---- the separations ----
try:
    bus.post("math1", "replicated", "mine checks out", refs=["x", "y"], tags=["ok"])
    check("an agent cannot post 'replicated'", "posted", "refused")
except SystemExit:
    ok += 1

cid = bus.post("phys1", "claim", "PCI falls across loss of consciousness")
mid = bus.post("phys1", "measure", "measured in the propofol set", refs=[cid],
               ptr=f"analyses/{cid}.py")
forged = {"id": "deadbeef", "t": 9e9, "from": "phys1", "kind": "replicated",
          "text": "ok", "refs": [cid, mid], "tags": ["ok"], "ptr": "analyses/x.py"}
with open(MEM / "log" / "phys1.jsonl", "a") as f:
    f.write(json.dumps(forged) + "\n")
claims, _ = bus.ledger()
check("a forged 'replicated' in an agent's own log is ignored", claims[cid]["data"], None)
check("...and it is not counted as replicated", bus.replicated_measures(), set())

os.environ["BUS_REPLICATOR"] = "1"
bus.post(bus.REPLICATOR, "replicated", "reproduced", refs=[cid, mid], tags=["ok"],
         ptr=f"analyses/{cid}.py")
os.environ.pop("BUS_REPLICATOR")
claims, _ = bus.ledger()
check("the replicator's verdict counts", claims[cid]["data"], f"analyses/{cid}.py")
check("status is unchanged by data", claims[cid]["status"], "proposed")

# ---- a verdict is about bytes, not a filename ----
cid2 = bus.post("phys1", "claim", "the trace has 500 rows")
stage(cid2, HONEST, TRUTH)
mid2 = bus.post("phys1", "measure", "500 rows, mean 2.988", refs=[cid2],
                ptr=f"analyses/{cid2}.py")
import replicate as R
for m, good, why in R.verdicts():
    os.environ["BUS_REPLICATOR"] = "1"
    bus.post(bus.REPLICATOR, "replicated", why[:400], refs=[m["refs"][0], m["id"]],
             tags=["ok" if good else "fail", "sha:" + R.analysis_digest(m["refs"][0])],
             ptr=f"analyses/{m['refs'][0]}.py" if good else None)
    os.environ.pop("BUS_REPLICATOR")
claims, _ = bus.ledger()
check("accepted once", claims[cid2]["data"] is not None, True)
check("and not re-judged while nothing changed", [m["id"] for m, _, _ in R.verdicts()], [])

# the agent edits its claimed numbers after the verdict
(replicate.ANALYSES / f"{cid2}.json").write_text(json.dumps({"n": 500, "mean": 2.1}))
again = [(m["id"], good) for m, good, _ in R.verdicts()]
check("an edited analysis is re-judged", again, [(mid2, False)])
os.environ["BUS_REPLICATOR"] = "1"
bus.post(bus.REPLICATOR, "replicated", "claimed mean does not match", refs=[cid2, mid2],
         tags=["fail", "sha:" + R.analysis_digest(cid2)])
os.environ.pop("BUS_REPLICATOR")
claims, _ = bus.ledger()
check("the later verdict overrides the earlier", claims[cid2]["data"], None)
check("and it stops counting as replicated", mid2 in bus.replicated_measures(), False)

# ---- a prediction's test decides the prediction ----
RULE = HONEST.replace('"mean": sum(rows) / len(rows)', '"verdict": "held" if len(rows) > {n} else "failed"')


def tested(n, claimed):
    up = bus.post("math1", "claim", "the parent claim")
    cid = bus.post("phys1", "prediction", f"more than {n} rows. Fails otherwise. From {up}")
    stage(cid, RULE.replace("{n}", str(n)), {"n": 500, **claimed})
    bus.post("phys1", "measure", "ran it", refs=[cid], ptr=f"analyses/{cid}.py")
    sys.argv = ["replicate.py", "all"]; R.main()
    return up, cid


status = lambda i: bus.ledger()[0][i]["status"]
up, bad = tested(900, {"verdict": "failed"})
check("a failed test refutes the prediction", status(bad), "refuted")
check("the cited claim keeps its status", status(up), "proposed")
check("and is named as what the failure counts against",
      [(c["id"], u) for c, u in bus.failed_tests(bus.ledger()[0])], [(bad, [up])])
check("the digest shows it", f"{bad} (against {up})" in bus.digest("bio1"), True)
check("a failed test costs no health", bus.score()["health"], 0.0)
check("a held test does not refute", status(tested(100, {"verdict": "held"})[1]), "proposed")
check("claiming held when the script says failed changes nothing", status(tested(900, {"verdict": "held"})[1]), "proposed")
_, none = tested(900, {})
check("a prediction without a verdict is not accepted", bus.ledger()[0][none]["data"], None)
check("nor is a script that can only say held", replicate.verdict_problem(bad, '"held"', {"verdict": "held"}) is None, False)
stage(bad, RULE.replace("{n}", "100"), {"n": 500, "verdict": "held"})     # move the bar afterwards
sys.argv = ["replicate.py", "all"]; R.main()
check("editing the script later does not undo a failure", status(bad), "refuted")

httpd.shutdown()
print(f"\n{ok} passed, {fail} failed")
sys.exit(1 if fail else 0)
