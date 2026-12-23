"""Vijnana Bhairava (GRETIL e-text): how are laya (dissolution) and shunya (void) used?
Counts verses holding each term, and how many of those also name an attainment by a fixed word
list (Bhairava, Shiva, para, tanmaya/tanmanas, prakasha). The rest of the verses are the baseline.
Vocatives (bhairavi, devi) are not counted. Co-occurrence in a verse, not a reading of syntax."""
DATA = [("https://gretil.sub.uni-goettingen.de/gretil/corpustei/transformations/plaintext/sa_vijJAnabhairava.txt",
         "c1875210523d846d9053dd0c80e02680f2f8acabf265cf13c62056b50eb4abb0")]
import json, re

LAYA = re.compile(r"(?<!ni)(?<!ā)(?<!va)(?<!ka)lay[aāoe]|līy|līn")
VOID = re.compile(r"śūny")
GOAL = re.compile(r"bhairav(?!i\b|y)|śiv[aāoe](?!ḥ? uvāca)|\bpar(?:ā|aṃ|a|o|e|ayā|asya|āyāḥ)\b|tanmay|tanman|prakāś")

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

laya = sorted(n for n, t in verses.items() if LAYA.search(t))
void = sorted(n for n, t in verses.items() if VOID.search(t))
goal = {n for n, t in verses.items() if GOAL.search(t)}
rest = set(verses) - set(laya) - set(void)
print(json.dumps({
    "verses": len(verses),
    "laya": laya, "laya_n": len(laya), "laya_goal": sorted(goal & set(laya)),
    "void": void, "void_n": len(void), "void_goal": sorted(goal & set(void)),
    "rest_n": len(rest), "rest_goal_n": len(goal & rest)}))
