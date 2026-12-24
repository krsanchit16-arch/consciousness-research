"""Vijnana Bhairava (GRETIL e-text): do verses naming agitation (ksobha / samksubdha) also name an end?
POST HOC: verses 69, 111, 112 were read before these lists were written. Descriptive, not a blind test.
END co-occurrence is lexical. END_ON_AGITATION keeps only an end-word attached to the agitation itself,
or to the shakti-absorption the agitated state belongs to (v69 avasana)."""
DATA = [("https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_vijJAnabhairava.txt",
         "c1875210523d846d9053dd0c80e02680f2f8acabf265cf13c62056b50eb4abb0")]
import json, re, sys
from math import comb

AGIT = re.compile(r"kṣobh|kṣubdh")
END = re.compile(r"[aā]nte\b|avasān|āvasān|virām|kṣay")
END_ON_AGIT = re.compile(r"kṣobhānte|kṣobha\w*virām|kṣubdha\w*vasān")

verses, buf = {}, []
path = sys.argv[1] if len(sys.argv) > 1 else "data/sa_vijJAnabhairava.txt"
for line in open(path, encoding="utf-8"):
    line = line.strip()
    if "|" not in line:
        buf = []
        continue
    buf.append(line)
    m = re.search(r"\|\|\s*(\d+)\s*\|\|", line)
    if m:
        verses[int(m.group(1))] = " ".join(buf)
        buf = []

def has(rx):
    return {n for n, t in verses.items() if rx.search(t)}

agit, end, direct = has(AGIT), has(END), has(END_ON_AGIT)
rest = set(verses) - agit
a, n, m, k = len(agit & end), len(agit), len(rest), len(end)
p = sum(comb(n, i) * comb(m, k - i) for i in range(a, min(n, k) + 1)) / comb(n + m, k)
print(json.dumps({"verses": len(verses), "agitation": sorted(agit), "agitation_with_end": sorted(agit & end),
                  "end_on_agitation": sorted(direct), "rest_n": m, "rest_end_n": len(rest & end),
                  "p_one_sided": round(p, 5)}))
