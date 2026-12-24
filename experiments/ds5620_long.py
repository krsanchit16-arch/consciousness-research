"""5-min propofol test: finds the preregistered id in neuro1's log, downloads sed rest run-1, adapts 41b380e7.py, runs."""
import hashlib, json, pathlib, subprocess, sys
msgs = [json.loads(l) for l in open("mem/log/neuro1.jsonl")]
cid = [m["id"] for m in msgs if m["kind"] == "prediction" and m["text"].startswith("Stronger c08 test")][-1]
keys = {l.split()[0] for l in open("experiments/ds5620_keys.txt")}
old = json.load(open("experiments/ds5620_data.json"))
B, data = "https://s3.amazonaws.com/openneuro.org/", []
for s in [u.split("/")[-1].split("_")[0] for u, _ in old if "awake" in u and u.endswith(".eeg")]:
    k = f"ds005620/{s}/eeg/{s}_task-sed_acq-rest_run-1_eeg"
    if k + ".eeg" not in keys:
        print("no file", s); continue
    data += [d for d in old if f"/{s}_task-awake" in d[0]]
    for e in (".eeg", ".vhdr"):
        n = k.split("/")[-1] + e
        if not pathlib.Path("sources/data/" + n).exists():
            for t in range(3):
                r = subprocess.run([sys.executable, "fetch.py", B + k + e, n], capture_output=True, text=True)
                if r.returncode == 0:
                    break
            else:
                sys.exit(r.stderr[-300:])
        h = hashlib.sha256()
        with open("sources/data/" + n, "rb") as g:
            while c := g.read(1 << 22):
                h.update(c)
        data.append((B + k + e, h.hexdigest()))
src = pathlib.Path("analyses/41b380e7.py").read_text()
body = src[src.index("import cmath"):]
def sub(a, b):
    global body
    assert a in body, a
    body = body.replace(a, b)
sub("25, 40, 60, 250, 125 ", "25, 40, 240, 250, 125 ")
sub("Pool()", "Pool(2)")
sub('"sed2" in e', '"task-sed_" in e')
sub("sh = list(range(nw)); rng.shuffle(sh)", "SH = [rng.sample(range(nw), nw) for _ in range(5)]")
sub("null[i].append(abs(sum((x[w] * y[sh[w]].conjugate()).imag for w in range(nw)) / nw))",
    "null[i].append(mean(abs(sum((x[w] * y[sh[w]].conjugate()).imag for w in range(nw)) / nw) for sh in SH))")
sub('    return out\n\ndef ci', '    out |= {"E_" + b: band(im, *r) - band(null, *r) for b, r in BANDS.items()}\n    return out\n\ndef ci')
sub("    print(json.dumps({", '''    T = [s["E_all_1_30"] - a["E_all_1_30"] / 2 for a, s in zip(A, S)]
    t = ci(T)
    print(json.dumps({"E_sed_minus_half_awake_ci": t, "people_above": sum(v > 0 for v in T), ''')
sub('"void" if res["lz"]["change_ci"][2] >= 0 else "held" if res["L_all_1_30"]["change_ci"][2] < 0 else "failed"',
    '"void" if res["front_alpha_db"]["change_ci"][1] <= 0 or t[1] <= 0 <= t[2] else "held" if t[1] > 0 else "failed"')
decl = "DATA = [\n" + "".join(f'    ("{u}",\n     "{h}"),\n' for u, h in data) + "]\n"
A = pathlib.Path("analyses")
(A / f"{cid}.py").write_text('"""Does the front-back lagged link survive 4 min of propofol sedation? OpenNeuro ds005620."""\n' + decl + body)
r = subprocess.run([sys.executable, str((A / f"{cid}.py").resolve())], cwd="experiments/ecog_run", capture_output=True, text=True)
if r.returncode:
    sys.exit(r.stderr[-800:])
(A / f"{cid}.json").write_text(r.stdout)
print(cid, r.stdout)
