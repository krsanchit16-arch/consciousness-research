# Writes math1_split_body.py: the 8236e878 parser with a sleeper-versus-neighbour split.
src = open("experiments/math1_pairs_body.py").read()
head, rest = src.split("def share(c):")
tail = '''# share = (joint - product) / (P(>2a) - product), as in 8236e878. Split of its numerator:
# sleeper part = joint expected if bouts are re-paired at random within each sleeper;
# neighbour part = what is left (n/(n-1) corrects for re-pairing a bout with its own partner).
def split(cs):
    n, j, x, y, d = [sum(v) for v in zip(*cs)]
    base = d - x * y / n
    nb = sum((c[1] - c[2] * c[3] / c[0]) * c[0] / (c[0] - 1) for c in cs)
    total = (j - x * y / n) / base
    return total, nb / base, nb / base / total

def analyse(groups, a):
    cs = [counts(g, a) for g in groups]
    bs = list(zip(*(split(rng.choices(cs, k=len(cs))) for _ in range(NB))))
    out = {}
    for name, v, b in zip(("total", "neighbour", "neighbour_fraction"), split(cs), bs):
        b = sorted(b)
        out[name] = [round(v, 3), round(b[int(.025 * NB)], 3), round(b[int(.975 * NB)], 3)]
    return out

def control():  # depth fixed per sleeper: neighbour part should be 0
    out = []
    for g in groups:
        r = max(rng.gammavariate(0.6, 0.2), 1e-6)
        out.append([tuple(1 + int(min(rng.expovariate(r), 1e6)) for _ in "xy") for _ in g])
    return out

by = defaultdict(list)
for u, _ in DATA:
    f = u.rsplit("/", 1)[1]
    by[f[3:5]] += pairs("data/" + f)
groups = [g for g in by.values() if len(g) > 1]
out = {"sleepers": len(groups), "pairs": sum(map(len, groups))}
out["data"] = {k: analyse(groups, a) for k, a in AGES.items()}
c = analyse(control(), AGES["5min"])
out["control_sleeper_only"] = {k: c[k] for k in ("total", "neighbour")}
print(json.dumps(out))
'''
open("experiments/math1_split_body.py", "w").write(head + tail)
