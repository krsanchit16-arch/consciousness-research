"""2aeee290: focus on branch j = lowering E_j by a. Compare with raising T. stdlib only."""
import sys
sys.path.insert(0, __file__.rsplit("/", 1)[0])
from eq1_eq2 import softmax_T, entropy

E = [0.0, 0.5, 1.0, 2.0, 4.0]
j = 3  # focus on a branch that is not the default winner
print("T=1.0 baseline:   p_j=%.3f S=%.3f" % (softmax_T(E, 1.0)[j], entropy(softmax_T(E, 1.0))))
for a in (1, 2, 4):
    E2 = E[:]; E2[j] -= a
    p = softmax_T(E2, 1.0)
    print(f"focus a={a}:        p_j={p[j]:.3f} S={entropy(p):.3f}   (T=1, E_j lowered)")
for T in (3, 10):
    p = softmax_T(E, T)
    print(f"raise T={T:>2}:       p_j={p[j]:.3f} S={entropy(p):.3f}   (no focus)")
