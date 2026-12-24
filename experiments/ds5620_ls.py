"""Summarise the ds005620 (propofol EEG) listing: file kinds, counts, sizes in MB."""
import re, collections, subprocess, sys
B = "https://s3.amazonaws.com/openneuro.org/"
it, after = [], ""
while True:
    subprocess.run([sys.executable, "fetch.py", B + "?list-type=2&prefix=ds005620/sub-&max-keys=1000" + (f"&start-after={after}" if after else ""), "ds005620_page.xml"], check=True, capture_output=True)
    t = open("sources/data/ds005620_page.xml").read()
    new = re.findall(r"<Key>([^<]+)</Key>.*?<Size>(\d+)</Size>", t, re.S)
    it += new
    if "<IsTruncated>true" not in t:
        break
    after = new[-1][0]
c = collections.defaultdict(list)
for k, s in it:
    c[re.sub(r"^sub-[^_]+_", "", k.split("/")[-1])].append(int(s) / 1e6)
for b, v in sorted(c.items()):
    if b.endswith((".eeg", ".fdt", ".set", ".edf", ".bdf")):
        print(b, len(v), "MB %.0f-%.0f" % (min(v), max(v)))
open("experiments/ds5620_keys.txt", "w").write("\n".join(f"{k} {s}" for k, s in it))
k = next(k for k, _ in it if "sed" in k and k.endswith("_eeg.json"))
for x in (k, k.replace(".json", ".vhdr")):
    subprocess.run([sys.executable, "fetch.py", B + x, "ds5620_" + x.split("/")[-1]], capture_output=True)
    print(x); print(open("sources/data/ds5620_" + x.split("/")[-1], errors="replace").read()[:1500])
print(open("sources/data/ds005620_participants.tsv").read()[:500])
print(open("sources/data/ds005620_desc.json").read()[:900])
