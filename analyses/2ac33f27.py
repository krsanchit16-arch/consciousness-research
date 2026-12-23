"""2ac33f27: how the Vijnana Bhairava (GRETIL e-text) uses laya (dissolution) and shunya (void).
Verses holding each term, and how many also hold a goal word (Bhairava, Shiva, para, tanmaya /
tanmanas, prakash-) from a fixed list, against all other verses as baseline.
Vocative 'bhairavi' is not counted. Co-occurrence within a verse, not a reading of its syntax.
Term lists were written after a grep of the text but before any count was seen."""
DATA = [("https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_vijJAnabhairava.txt",
         "c1875210523d846d9053dd0c80e02680f2f8acabf265cf13c62056b50eb4abb0")]
import json, re
from math import comb

LAYA = re.compile(r"(?<!ni)(?<!ā)(?<!va)(?<!ka)lay[aāoe]|līy|līn")
VOID = re.compile(r"śūny")
GOAL = re.compile(r"bhairav(?!i\b|y)|śiv[aāoe]|\bpar(?:ā|aṃ|a|o|e|ayā|asya|āyāḥ)\b|tanmay|tanman|prakāś")
MIND = re.compile(r"man[ao]s|mano|manā|citta")

verses, buf = {}, []
for line in open("data/sa_vijJAnabhairava.txt", encoding="utf-8"):
    line = line.strip()
    if "|" not in line:
        buf = []            # headings and speaker lines
        continue
    buf.append(line)
    m = re.search(r"\|\|\s*(\d+)\s*\|\|", line)
    if m:
        verses[int(m.group(1))] = " ".join(buf)
        buf = []

def has(rx):
    return {n for n, t in verses.items() if rx.search(t)}

laya, void, goal, mind = has(LAYA), has(VOID), has(GOAL), has(MIND)
rest = set(verses) - laya - void

def p_vs_rest(s):
    a, b = len(s & goal), len(rest & goal)
    n, m, k = len(s), len(rest), a + b      # two-sided Fisher exact
    w = [comb(n, i) * comb(m, k - i) if k >= i else 0 for i in range(n + 1)]
    return round(sum(x for x in w if x <= w[a]) / comb(n + m, k), 3)

print(json.dumps({
    "verses": len(verses),
    "laya": sorted(laya), "laya_goal": sorted(laya & goal), "laya_mind": sorted(laya & mind),
    "void": sorted(void), "void_goal": sorted(void & goal),
    "rest_n": len(rest), "rest_goal_n": len(rest & goal),
    "p_laya_vs_rest": p_vs_rest(laya), "p_void_vs_rest": p_vs_rest(void)}))
