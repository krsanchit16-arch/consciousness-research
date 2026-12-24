# usage: exp1_ou_build.py CLAIM_ID -- writes analyses/CLAIM_ID.py = DATA list + exp1_ou_body.py
import re, sys
base = "https://physionet-open.s3.amazonaws.com/meditation/1.0.0/"
med = re.findall(r'"(https?://[^"]+\.(?:med|pre))",\s*"([0-9a-f]{64})"', open("analyses/de55e7db.py").read())
ctl = [(base + p, h) for h, p in (l.split() for l in open("sources/data/med_sums_all.txt") if len(l.split()) == 2)
       if re.fullmatch(r"data/(normal/N|ironman/I)\d+", p)]
print(len(med), len(ctl))
rows = "".join(f'    ("{u}", "{h}"),\n' for u, h in med + sorted(ctl))
open(f"analyses/{sys.argv[1]}.py", "w").write("DATA = [\n" + rows + "]\n" + open("experiments/exp1_ou_body.py").read())
