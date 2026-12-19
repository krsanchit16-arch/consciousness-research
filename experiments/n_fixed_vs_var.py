# N fixed (softmax, sum p=1) vs N variable (unnormalised Boltzmann weights w=exp(-E/T)).
from math import exp
E = [0., .5, 1., 2.]
def var(E, T): return [exp(-e/T) for e in E]
def fixed(E, T): w = var(E, T); s = sum(w); return [x/s for x in w]
r = lambda x: [round(v/x[0], 6) for v in x[1:]]
for T in (.3, 1, 3):
    p, w = fixed(E, T), var(E, T)
    print(f"T={T} ratios equal:{r(p) == r(w)} total fixed={sum(p):.2f} var={sum(w):.2f}")
E2 = E + [0.1]
print("old-option weight, fixed:", round(fixed(E, 1)[0], 3), "->", round(fixed(E2, 1)[0], 3),
      " var:", round(var(E, 1)[0], 3), "->", round(var(E2, 1)[0], 3))
