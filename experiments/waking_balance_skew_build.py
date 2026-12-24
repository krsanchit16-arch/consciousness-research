"""Usage: waking_balance_skew_build.py CLAIM_ID. Derives the skew-proof test (S041-S080) from the first builder."""
import os, sys
here = os.path.dirname(os.path.abspath(__file__))
src = open(here + "/waking_balance_build.py").read()

def sub(a, b):
    global src
    assert a in src, a
    src = src.replace(a, b)

sub("range(1, 41)", "range(41, 81)")
sub("such a failure is void if the implied lag (median over people) is under one sample.",
    "per-channel delays are fitted and removed first; void if planted 1-sample skew also gives >=28.")
sub("    r, w = dot(*A) / dot(*S), 2 * math.pi * 10.5\n"
    "    return r, 1000 * math.asin(min(1, math.sqrt(max(r, 0)) / math.sin(w * LAG / fs))) / w\n",
    "    raw = dot(*A) / dot(*S)\n"
    "    R = [undelay(a, s, n) for a, s in zip(A, S)]\n"
    "    return dot(*R) / dot(*S), raw\n\n"
    "def undelay(A, S, n):\n"
    '    """Residual of A after the least-squares fit A_ij = S_ij (d_i - d_j)."""\n'
    "    G = [[0.0 if i == j else S[i * n + j] ** 2 for j in range(n)] for i in range(n)]\n"
    "    rhs = [dot(S[i * n:i * n + n], A[i * n:i * n + n]) for i in range(n)]\n"
    "    d = [0.0] * n\n"
    "    for _ in range(1000):\n"
    "        for i in range(n):\n"
    "            d[i] = (rhs[i] + dot(G[i], d)) / sum(G[i])\n"
    "    return [A[i * n + j] - S[i * n + j] * (d[i] - d[j]) for i in range(n) for j in range(n)]\n")
sub("Cross-validated antisymmetric power ratio, and the rms lag in ms it implies at 10.5 Hz.",
    "Cross-validated antisymmetric power ratio after removing channel delays, and before.")
sub("real, null, lags, rates = [], [], [], set()", "real, null, skew, before, rates = [], [], [], [], set()")
sub("a, lag = stat(y, fs)", "a, b = stat(y, fs)")
sub("lags.append(lag)", "before.append(b)")
sub("    null.append(stat(shifted(y, rng), fs)[0])\n",
    "    z = shifted(y, rng)\n"
    "    null.append(stat(z, fs)[0])\n"
    "    late = [rng.random() < 0.5 for _ in z]  # planted skew: about half the channels 1 sample late\n"
    "    skew.append(stat([c[:-1] if q else c[1:] for q, c in zip(late, z)], fs))\n")
i, j = src.index("pos, lag = "), src.index("'''\nout = ")
src = src[:i] + '''def up(v):
    return sum(a > 0 for a in v)
planted = up([s[0] for s in skew])
verdict = "void" if planted >= 28 else ("failed" if up(real) >= 28 else "held")
print(json.dumps({"people": len(real), "positive": up(real), "positive_before_removal": up(before),
                  "null_positive": up(null), "planted_skew_positive": planted,
                  "planted_skew_positive_before_removal": up([s[1] for s in skew]),
                  "median_ratio": round(median(real), 5), "median_ratio_before_removal": round(median(before), 5),
                  "planted_median_ratio": round(median(s[0] for s in skew), 5),
                  "planted_median_ratio_before_removal": round(median(s[1] for s in skew), 5),
                  "verdict": verdict}))
''' + src[j:]
sub("4d706999", sys.argv[1])
exec(compile(src, here + "/waking_balance_build.py", "exec"), {"__file__": here + "/waking_balance_build.py", "__name__": "x"})
