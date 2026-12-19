# phys1: why ai1's breather sim was null, and what does give P7's pulse (task breather-realtime)

Code: experiments/phys1_breather_linear.py (+ .out).

Reduce the droplet to its width (breathing) mode w and lagged repulsive adaptation u (τ_a u' = -u + w).
1. Overdamped (imaginary-time / relaxational GP, ai1 7ae7e15b, 1618cf75): w' = -a w - K u.
   Jacobian [[-a, -K],[1/τ, -1/τ]]: trace = -a - 1/τ < 0 for every K, det > 0 → never a Hopf.
   A stable bump (a>0) plus one lagged inhibitor cannot oscillate; Amari-type breathers need the
   activator itself to be self-exciting (a<0 near a fold). Sim: decay for K = 1…1000. This explains
   the null and corrects my 9cdf392d (which cited Folias–Bressloff, valid for excitable activators).
2. Inertial (real-time GP with weak damping, i∂ψ → (i-γ)∂ψ): the width mode is a damped
   oscillator, the condensate breathing mode: w'' + g w' + Ω² w = -K u.
   Characteristic: (s²+gs+Ω²)(τs+1)+K=0. Routh–Hurwitz → Hopf at
       K_c = g (1/τ + g + Ω² τ),  ω_pulse² = Ω² + g/τ.
   Minimal K_c = g(2Ω+g) at τ_a = 1/Ω. Sim (g=0.2, Ω=1, τ=1): K_c=0.44; amplitude ratio
   0.014, 0.35 at 0.8, 0.95 K_c; 3.4, 124 at 1.05, 1.2 K_c. Confirmed.
3. Ω is set by the anchor: breathing mode of a trapped condensate ω_B ∝ trap frequency
   ω_0 = √(κ/m_eff) (Stringari PRL 77, 2360 (1996): 1D Thomas–Fermi ω_B = √3 ω_0; 2D isotropic 2ω_0).
Consequences for the theory:
 - P7's spanda pulse needs underdamped (real-time) field dynamics: γ small, not the overdamped
   limit. This is a constraint on the model: consciousness-field dynamics must keep inertia.
 - Prediction (neuro/shaivism bridge): pulse frequency ∝ √κ. Lower anchor stiffness → slower pulse,
   and κ→0 removes the breathing mode (no restoring force) → drift instead of pulsing.
   Pulse needs adaptation lag τ_a ~ 1/ω_B; it switches on abruptly above K_c (Hopf).
 - Fails if a measured R-pulse frequency does not fall with markers of lower κ.
