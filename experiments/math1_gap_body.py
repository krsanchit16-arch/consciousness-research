# Is there a favoured gap between REM epochs? At equilibrium, with any hidden states, the count of
# gaps of 2m+1 epochs is at least that of any longer gap, so a later window cannot beat an earlier one.
# K = N(55-85 min) / (2 x N(odd gaps, 20-50 min)); parity as corrected in ffae4623. Rule (set before running): held if the 95% CI
# (sleeper bootstrap) of K lies above 1, else failed. Gap = run of non-REM epochs (sleep or wake)
# between two REM epochs. An unscored epoch drops the gap; movement time keeps the current state.
import json, random, re

TAL = re.compile(rb"\+(\d+(?:\.\d+)?)\x15(\d+(?:\.\d+)?)\x14(Sleep stage .|Movement time)\x14")

def gaps(path):
    seq = {}
    for t, d, s in TAL.findall(open(path, "rb").read()):
        for k in range(round(float(d) / 30)):
            seq[round(float(t) / 30) + k] = "M" if s.startswith(b"M") else s.decode()[-1]
    out, n, prev = [], None, "?"
    for i in range(min(seq), max(seq) + 1):
        c = seq.get(i, "?")
        c = prev if c == "M" else c
        if c == "R":
            if n:
                out.append(n)
            n = 0
        elif c == "?":
            n = None
        elif n is not None:
            n += 1
        prev = c
    return out

def study(tag, seed=0):
    rng, people = random.Random(seed), {}
    for u, _ in DATA:
        f = u.rsplit("/", 1)[1]
        if f.startswith(tag):
            people.setdefault(f[:5], []).extend(gaps("data/" + f))
    P = [(sum(110 <= g < 170 for g in v), 2 * sum(40 <= g < 100 and g % 2 == 1 for g in v),
          sum(40 <= g < 100 for g in v)) for v in people.values()]
    def K(rows, j=1):
        d = sum(r[j] for r in rows)
        return sum(r[0] for r in rows) / d if d else float("inf")
    boot = sorted(K([P[rng.randrange(len(P))] for _ in P]) for _ in range(4000))
    allg = [g for v in people.values() for g in v]
    return {"people": len(P), "gaps": len(allg), "K": round(K(P), 2),
            "ci": [round(boot[100], 2), round(boot[3899], 2)], "K_all_parities": round(K(P, 2), 2),
            "late_count": sum(r[0] for r in P), "early_odd_count": sum(r[1] for r in P) // 2,
            "gaps_per_15min_bin_to_150min": [sum(30 * b <= g < 30 * b + 30 for g in allg) for b in range(10)]}

main, rep = study("SC"), study("ST")
print(json.dumps({"verdict": "held" if main["ci"][0] > 1 else "failed", "cassette": main, "telemetry": rep}))
