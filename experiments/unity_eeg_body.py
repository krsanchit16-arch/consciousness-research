

# --- unity: is one awake brain one coherent region, compared with two half-brains spliced together? ---
LEFT = {"FC3": ["F3", "C3", "FC1", "FC5"], "FC5": ["F5", "C5", "FC3", "FT7"],
        "C3": ["FC3", "CP3", "C1", "C5"], "C5": ["FC5", "CP5", "C3", "T7"],
        "CP3": ["C3", "P3", "CP1", "CP5"], "CP5": ["C5", "P5", "CP3", "TP7"],
        "P3": ["CP3", "PO3", "P1", "P5"], "P5": ["CP5", "PO7", "P3", "P7"]}
MIRROR = str.maketrans("1357", "2468")
RIGHT = {k.translate(MIRROR): [c.translate(MIRROR) for c in v] for k, v in LEFT.items()}   # no shared neighbours


def load(path):
    """8 left + 8 right Laplacian sites -> unit-power alpha coefficients over (2 s window, bin)."""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    B = basis(m, fs)
    out = []
    for side in (LEFT, RIGHT):
        for c, nb in side.items():
            lap = [a - (p + q + r + s) / 4 for a, p, q, r, s in zip(X[c], *(X[n] for n in nb))]
            z = [v for i in range(NWIN) for v in coefs(lap[i * m:(i + 1) * m], B)]
            s = math.sqrt(sum(abs(v) ** 2 for v in z))
            out.append([v / s for v in z])
    return out


def cohmat(Z):
    return [[sum(a * b.conjugate() for a, b in zip(x, y)) for y in Z] for x in Z]


def top_share(M):                                               # largest eigenvalue / n, power iteration
    n = len(M)
    v = [complex(1 + .01 * i, .02 * i) for i in range(n)]
    for _ in range(2000):
        w = [sum(a * b for a, b in zip(r, v)) for r in M]
        s = math.sqrt(sum(abs(a) ** 2 for a in w))
        v = [a / s for a in w]
    return s / n


def cross(M, f):                                                # mean over the 64 left-right pairs
    return fmean(abs(f(M[i][j])) for i in range(8) for j in range(8, 16))


NWIN = 29


def main():
    P = [load(p) for p in (f"data/{Path(u).name}" for u, _ in DATA)]
    n = len(P)
    one = [cohmat(p) for p in P]
    two = [cohmat(P[i][:8] + P[(i + 1) % n][8:]) for i in range(n)]
    half = [fmean((top_share([r[:8] for r in M[:8]]), top_share([r[8:] for r in M[8:]]))) for M in one]
    U1, U2 = [top_share(M) for M in one], [top_share(M) for M in two]
    C1, C2 = [cross(M, lambda z: z) for M in one], [cross(M, lambda z: z) for M in two]
    I1, I2 = [cross(M, lambda z: z.imag) for M in one], [cross(M, lambda z: z.imag) for M in two]
    d = [a - b for a, b in zip(U1, U2)]
    di = [a - b for a, b in zip(I1, I2)]
    R = lambda v: round(v, 4)
    print(json.dumps(dict(
        n_subjects=n, U_one_brain_median=R(median(U1)), U_one_brain_min=R(min(U1)), U_one_brain_max=R(max(U1)),
        U_one_brain_subjects_over_half=sum(u > .5 for u in U1),
        U_spliced_median=R(median(U2)), U_diff_median=R(median(d)), U_diff_positive=sum(v > 0 for v in d),
        U_diff_p=round(wilcoxon(d), 6), U_single_hemisphere_median=R(median(half)),
        cross_coh_one_median=R(median(C1)), cross_coh_spliced_median=R(median(C2)),
        cross_imag_one_median=R(median(I1)), cross_imag_spliced_median=R(median(I2)),
        cross_imag_diff_positive=sum(v > 0 for v in di), cross_imag_p=round(wilcoxon(di), 6))))


if __name__ == "__main__":
    main()
