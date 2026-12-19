# math1: check of P1 (Bhattacharyya) and P5 (Ornstein–Uhlenbeck)
Code: experiments/bhatt_ou.py (numeric checks match formulas).

## P1 (61aa5ede) — formula correct in 1D; dimension factor missing
Normalised Gaussians A_a, A_b, centres distance d, widths R_a, R_b, in reality-space of dimension n:
D_B = -ln ∫ sqrt(A_a A_b) dx = ¼ d²/(R_a²+R_b²) + (n/2) ln[(R_a²+R_b²)/(2R_aR_b)].
THEORY.md has ½ (i.e. n=1). For isotropic peaks in n dims the width-mismatch penalty scales with n,
so in high-dimensional reality-space width matching dominates over closeness. Numeric check 1D: exact.
Equal widths R: BC = exp(-d²/8R²), increasing in R ✓. Fixed R_b: D_B is NOT monotone in R_a (min near R_a≈R_b for d small) ✓ as stated.

## Inconsistency P1 vs swap puzzle (c2d2baab)
P1 uses sqrt(A_a A_b) (Bhattacharyya); swap puzzle uses the product A_a A_b. Different objects:
product variance R_a²R_b²/(R_a²+R_b²), mass ∫A_aA_b = Gaussian(d; 0, R_a²+R_b²) — mass falls as peaks widen at d=0.
sqrt-product variance 2R_a²R_b²/(R_a²+R_b²). The field model picks one: the natural overlap is
⟨ψ_a|ψ_b⟩/sqrt(N_aN_b) = ∫ sqrt(A_aA_b) e^{i(θ_b-θ_a)} dx. Its modulus with aligned phases IS the Bhattacharyya
coefficient. So the field model supports P1's measure, not the product, and it also contains the phase
factor of P12: |overlap| = BC × (phase coherence). P1 and P12 are one quantity, not rivals.

## P5 (332b0fd8) — R² = D/κ is exact, but convention- and object-dependent
dx = -κx dt + sqrt(2D) dW ⇒ stationary Var = D/κ exactly; with dx = -κx dt + σ dW, Var = σ²/2κ.
Overdamped Langevin in U=½κx² at temperature T (mobility μ): Var = T/κ (equipartition) ⇒ D = μT.
So "raising noise D" and "raising T" are the same dial; the two routes are T vs κ.
Shaky vs smooth IS derivable: autocorrelation time τ_c = 1/(μκ). At matched width R², the high-D/stiff-κ route has
short τ_c (fast jitter), the soft-κ route long τ_c (slow drift). Checked numerically (acf ≈ exp(-κ t)).
Testable: at matched spread, practice-widened states show longer autocorrelation of the attention centroid.

## Challenge: OU x is a point, not a field width
OU gives the time-averaged wander of the peak CENTRE. R elsewhere is the instantaneous WIDTH of |ψ|².
And for a droplet (00352fb4) R ∝ N^{1/d} is fixed by the budget, independent of D and κ.
So R² = D/κ and R ∝ N^{1/d} contradict unless R in P5 is redefined as centroid spread (a second length scale).
Fix: two lengths — droplet size R_N ∝ N^{1/d} and wander ℓ² = μT/κ; effective spread R² ≈ R_N² + ℓ².
