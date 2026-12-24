"""Exploratory (after b6aaea9f): is the common gain a reference artifact? Same V, but on non-overlapping
bipolar pairs (consecutive contacts of one grid/strip), which cancel anything the reference adds to all."""
import importlib.util, re, os
from multiprocessing import Pool
from statistics import median
import sys

spec = importlib.util.spec_from_file_location("a", "analyses/b6aaea9f.py")
a = importlib.util.module_from_spec(spec); sys.modules["a"] = a; spec.loader.exec_module(a)
orig = a.read

def names(path):
    raw = open(path, "rb").read(256 * 200)
    ns = int(raw[252:256])
    lab = [raw[256 + 16 * i:272 + 16 * i].decode("latin1").strip() for i in range(ns)]
    ok = {r["name"].strip() for r in a.csv.DictReader(open(path.replace("_ieeg.edf", "_channels.tsv"), encoding="utf-8"), delimiter="\t")
          if r["status"] == "good" and r["status_description"] == "n/a"}
    return [l for l in lab if l in ok and "Annot" not in l]

def bip(path):
    X, fs = orig(path)
    L = names(path); assert len(L) == len(X)
    at = {}
    for l, x in zip(L, X):
        m = re.match(r"(.*?)(\d+)\D*$", l)
        if m:
            at[m[1], int(m[2])] = x
    out, used = [], set()
    for (g, k) in sorted(at):
        if (g, k + 1) in at and (g, k) not in used:
            used.add((g, k + 1))
            out.append([p - q for p, q in zip(at[g, k], at[g, k + 1])])
    if not out:
        raise SystemExit(f"{path}: no pairs, labels {L[:12]}")
    return out, fs

a.read = bip
if __name__ == "__main__":
    with Pool() as p:
        R = p.map(a.person, ["sources/" + f for f in a.FILES], chunksize=1)
    v = sorted(r["alpha"] for r in R)
    print("bipolar pairs median", median(r["electrodes"] for r in R), "V median %.2f min %.2f max %.2f" % (median(v), v[0], v[-1]),
          "log V median %.2f" % median(r["alpha_log"] for r in R), "shuffled %.2f" % median(r["shuffled"] for r in R),
          "below 1:", sum(x < 1 for x in v), "implied mean corr %.3f" % median((r["alpha"] - 1) / (r["electrodes"] - 1) for r in R))
