# Power check for 519aa621: apply the OU test to single 5-min windows of the meditation set.
src = open("experiments/math1_ou_body.py").read().split("def ci(d)")[0]
src = src.replace('"data/" + name', '"sources/data/med_" + name')
ns = {}
exec(src, ns)
median, tau_min, interp, ou = ns["median"], ns["tau_min"], ns["interp"], ns["ou"]
subj = ["C%d" % i for i in range(1, 9)] + ["Y%d" % i for i in range(1, 5)]
for e in (".pre", ".med"):
    share, mins, count = [], [], []
    for s in subj:
        w = ns["windows"](s + e)[:12]
        hit = 0
        for x in w:
            tau, mn = tau_min(x)
            t = interp(tau, ns["CAL"], ns["GRID"])
            hit += (1 + sum(tau_min(ou(t))[1] <= mn for _ in range(100))) / 101 < 0.05
            mins.append(mn)
        share.append(hit / len(w))
        count.append(len(w))
    print(e, "windows", sum(count), "expected people of 12 rejected from one window each",
          round(sum(share), 2), "median acf min", round(median(mins), 3))
