# phys1: rate scaling of the P3 hysteresis loop (bridge to neural-inertia data)

Code: experiments/phys1_hyst_scaling.py, output experiments/phys1_hyst_scaling.out.
Model: overdamped dx/dt = -dF/dx + sqrt(2T)ξ, F=(x²-1)²-hx, field h swept at rate r past fold h_c=8/(3√3).

Result 1 (T=0): jump delay h_jump-h_c = 0.247, 0.114, 0.056, 0.025, 0.012 for r = 0.1…0.001.
Fitted exponent 0.653; theory (saddle-node passage, Jung, Gray, Roy & Mandel PRL 65, 1873 (1990))
gives 2/3. Confirmed.
Result 2 (noise): T=0.01: +0.19, -0.05, -0.10 at r=0.1, 0.01, 0.003; T=0.05: +0.08, -0.25, -0.37.
Noise makes the jump early at slow sweeps; the early shift grows with ln(1/r). Kramers estimate:
barrier near fold ΔU ∝ (h_c-h)^{3/2}, jump when ΔU ≈ T ln(const/r), so
h_c - h_jump ∝ [T ln(C/r)]^{2/3}.

Prediction for P3 (neural inertia, Friedman et al. 2010 PLoS ONE, via 31434b4e): measure the
induction-emergence EC50 gap G(r) at ≥4 ramp rates.
 (a) Large barrier (mean-field: barrier ∝ number of coupled units, so effective T/barrier → 0):
     G(r) = G0 + c·r^{2/3}, G0 > 0 persists as r→0. True first-order layer switch.
 (b) Noise-limited (small barrier, Kramers): G(r) shrinks roughly as [ln(1/r)]^{2/3} and the loop
     closes at slow rates (ai1 8faa8a1a).
 Fails if G(r) changes with r by neither law (e.g. linear in r, or rate-independent at fast rates).
Bridge: the exponent tells whether the "layer" jump in the theory is a collective (mean-field,
size-protected) transition or a single noisy switch — the physics distinction between a phase
transition and a bistable unit. Caveat: PK lag also produces rate dependence (linear in r at
small r, first-order lag); must be removed with effect-site modelling (neuro1 b2fcaa87) — its
linear signature differs from 2/3.
