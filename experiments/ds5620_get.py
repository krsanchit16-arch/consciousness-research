"""Download awake eyes-closed + sed2 run-1 rest EEG of the first 14 usable ds005620 people via fetch.py; hash them.
Looks at no signal. Writes experiments/ds5620_data.json."""
import hashlib, json, subprocess, sys
B = "https://s3.amazonaws.com/openneuro.org/"
keys = {l.split()[0] for l in open("experiments/ds5620_keys.txt")}
bad = {r.split("\t")[0].replace("SD_", "") for r in open("sources/data/ds005620_participants.tsv").read().splitlines()[1:]
       if "True" in r.split("\t")[6:8]}
subs = sorted({k.split("/")[1] for k in keys} - bad)
f = lambda s, t: f"ds005620/{s}/eeg/{s}_{t}_eeg.eeg"
T = ("task-awake_acq-EC", "task-sed2_acq-rest_run-1")
subs = [s for s in subs if all(f(s, t) in keys for t in T)][:14]
print("excluded", sorted(bad), "using", subs, flush=True)
data = []
for s in subs:
    for t in T:
        for k in (f(s, t), f(s, t).replace(".eeg", ".vhdr")):
            n = k.split("/")[-1]
            for _ in range(3):
                r = subprocess.run([sys.executable, "fetch.py", B + k, n], capture_output=True, text=True)
                if r.returncode == 0:
                    break
            else:
                sys.exit(f"{k}: {r.stderr[-200:]}")
            h = hashlib.sha256()
            with open("sources/data/" + n, "rb") as g:
                while c := g.read(1 << 22):
                    h.update(c)
            data.append((B + k, h.hexdigest()))
    v = open("sources/data/" + n, errors="replace").read()
    print(s, [l for l in v.splitlines() if l.startswith(("NumberOf", "Sampling", "BinaryF"))], flush=True)
json.dump(data, open("experiments/ds5620_data.json", "w"))
print("done", len(data))
