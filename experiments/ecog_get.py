"""Get first interictal ECoG run (EDF + channels.tsv) of the first 24 ds004100 subjects, through fetch.py.
Prints header facts only (rate, channels, duration); looks at no signal. Writes experiments/ecog_data.json."""
import collections, csv, hashlib, json, re, subprocess, sys, xml.etree.ElementTree as ET

BASE = "https://s3.amazonaws.com/openneuro.org/"
D = "sources/data/"

def get(url, name):
    r = subprocess.run([sys.executable, "fetch.py", url, name], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"{name}: {r.stdout[-200:]} {r.stderr[-300:]}")
    return D + name

keys, after = [], ""
while True:
    p = get(BASE + "?list-type=2&prefix=ds004100/sub-&max-keys=1000" + (f"&start-after={after}" if after else ""), "ds004100_page.xml")
    ns = {"s": "http://s3.amazonaws.com/doc/2006-03-01/"}
    root = ET.parse(p).getroot()
    new = [k.text for k in root.findall(".//s:Contents/s:Key", ns)]
    keys += new
    if root.find("s:IsTruncated", ns).text != "true":
        break
    after = new[-1]
first = {}
for k in sorted(keys):
    m = re.search(r"/(sub-HUP\d+)_.*task-interictal_acq-ecog_run-\d+_ieeg\.edf$", k)
    if m:
        first.setdefault(m[1], k)
print("subjects with interictal ECoG:", len(first))
data = []
for sub, k in list(sorted(first.items()))[:24]:
    for key in (k, k.replace("_ieeg.edf", "_channels.tsv")):
        path = get(BASE + key, key.split("/")[-1])
        data.append((BASE + key, hashlib.sha256(open(path, "rb").read()).hexdigest()))
    h = open(D + k.split("/")[-1], "rb").read(256 * 200)
    n = int(h[252:256])
    spr = int(h[256 + n * 216:256 + n * 216 + 8])
    dur = float(h[244:252])
    rows = list(csv.DictReader(open(path), delimiter="\t"))
    print(sub, "nch", n, "fs", spr / dur, "sec", int(h[236:244]) * dur, h[192:236].strip(),
          dict(collections.Counter((r.get("type"), r.get("status"), r.get("status_description")) for r in rows)))
json.dump(data, open("experiments/ecog_data.json", "w"))
print("cols", list(rows[0]), rows[0], "edf label", h[256:272])
