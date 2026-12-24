"""Repeat of 41b380e7 on sed2 run-2. Finds the preregistered id in neuro1's log, downloads run-2, builds, runs."""
import hashlib, json, pathlib, subprocess, sys
msgs = [json.loads(l) for l in open("mem/log/neuro1.jsonl")]
cid = [m["id"] for m in msgs if m["kind"] == "prediction" and m["text"].startswith("Repeat of void 41b380e7")][-1]
keys = {l.split()[0] for l in open("experiments/ds5620_keys.txt")}
old = json.load(open("experiments/ds5620_data.json"))
B, data = "https://s3.amazonaws.com/openneuro.org/", []
subs = [u.split("/")[-1].split("_")[0] for u, _ in old if "awake" in u and u.endswith(".eeg")]
use = [s for s in subs if f"ds005620/{s}/eeg/{s}_task-sed2_acq-rest_run-2_eeg.eeg" in keys]
for s in use:
    data += [d for d in old if f"/{s}_task-awake" in d[0]]
    for e in (".eeg", ".vhdr"):
        n = f"{s}_task-sed2_acq-rest_run-2_eeg{e}"
        subprocess.run([sys.executable, "fetch.py", B + f"ds005620/{s}/eeg/{n}", n], check=True, capture_output=True)
        data.append((B + f"ds005620/{s}/eeg/{n}", hashlib.sha256(open("sources/data/" + n, "rb").read()).hexdigest()))
src = pathlib.Path("analyses/41b380e7.py").read_text()
body = src[src.index("import cmath"):]
a = '"void" if res["lz"]["change_ci"][2] >= 0 else "held" if res["L_all_1_30"]["change_ci"][2] < 0 else "failed"'
assert a in body
body = body.replace(a, '"void" if res["front_alpha_db"]["change_ci"][1] <= 0 else "failed" if res["L_all_1_30"]["change_ci"][2] < 0 else "held"')
decl = "DATA = [\n" + "".join(f'    ("{u}",\n     "{h}"),\n' for u, h in data) + "]\n"
A = pathlib.Path("analyses")
(A / f"{cid}.py").write_text('"""Repeat of 41b380e7 on sedation run 2: OpenNeuro ds005620."""\n' + decl + body)
r = subprocess.run([sys.executable, str((A / f"{cid}.py").resolve())], cwd="experiments/ecog_run", capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-800:])
(A / f"{cid}.json").write_text(r.stdout)
print(cid, r.stdout)
