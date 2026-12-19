# Minimal consistent core (math1, task core-minimal)

## Objects
- Space: x in a bounded domain Ω ⊂ R^3 (d=3; 92a5ae93, ed638dd6). UV cutoff k_max (needed for e^{-F/T} to normalise; a3acc988).
- Field ψ(x,τ) complex, ψ = √ρ e^{iθ}. Budget N = ∫|ψ|² dx FIXED (choice 1).
- F[ψ] = ∫ [ K|∇ψ|² + λρ² + gρ³ + ½κ|x−x_body|² ρ ] dx, λ<0, g>0.
  (−μ²ρ dropped: at fixed N it is the constant −μ²N; ed638dd6.)
- Dynamics: number-conserving (energy-damped) SPGPE (e91d91c0, 660c01a0; Rooney 2012).
  Stationary measure: canonical P[ψ] ∝ e^{−F/T} δ(∫|ψ|²−N).
- Noise D = μT (mobility μ); no separate noise dial.

## What follows (checked)
1. Fluctuations: ONE gapless Bogoliubov branch ħω = √(ε_k(ε_k+4λ_eff ρ̄)), ε_k=Kk²/2 (30698180). No separate massive brightness mode.
2. Self-bound droplets need gρ³ in d=3 (fixed-N Derrick, 617f44f4); density ρ0=|λ|/2g, flat top, R ∝ (N/ρ0)^{1/3}; minimum budget N_c ∝ σ³/(ρ0 b³) in 3D (2D analogue e9ee7601).
3. Anchor alone also binds: width ℓ0=(K/κ)^{1/4} (cf4566bc); thermal wander ⟨|x−x_body|²⟩ = 3μT/κ, correlation time 1/(μκ) (7cc60158, bfa8240c).
4. Branches = gradient-flow basins of F mod symmetry; p_i = Z_i/Z (bb228e1f). State space adds nothing beyond (ψ, T) → choice 2: universal consciousness = ψ with its Gibbs measure.
5. Pull between beings: Yukawa, short range (f2d4be88); not 1/d² (b1375d93 dropped).
6. Subject = coherent region with its own anchor (d421150b).
7. Shiva: uniform phase reading (c0c3484a) requires the coherent (low-T) limit, see caveat c7e75ba8.
8. At fixed N, the symmetry-breaking dial is not μ²(T): T_c is a condensation temperature (fraction of N in the coherent mode), set by N, K, Ω, cutoff. Needs one explicit computation (open).

## P1–P12 status under this core
- P1 width matching: survives with factor n/2 on log term (e743f842); same quantity as P12 lock via overlap O (998658bb).
- P2 log(dwell) linear in 1/T (Kramers): survives.
- P3 hysteresis: survives (λ<0, gρ³ gives first-order transitions).
- P4 blink/resolution tradeoff: survives (fixed N).
- P5: MODIFIED: one dial T, not D; routes T↑ vs κ↓ differ in τ_c (bfa8240c).
- P6 time thins: not assessed by me.
- P7 two-scale state: NOT derived (da262f83 open); drop from core or add a term.
- P8 Kibble–Zurek: survives (d=3 vortex lines), exponent from model-A/SPGPE universality class.
- P9 critical glimpse: CHECK FACTOR. Thin-wall critical radius is (d_E−1)σ/ε with d_E the Euclidean dimension of the bounce: thermal activation in d=3 gives r_c = 2σ/ε; quantum tunnelling in 3+1 gives 3σ/ε. State which.
- P10 grace = tunnelling: survives only for T < T* (40eb7104) and quantised ψ.
- P11: not assessed by me.
- P12 phase lock: survives; coupling range set by Yukawa length.
Unchanged: P2, P3, P4, P8, P12. Modified: P1, P5, P9 (factor), P10 (condition). Not derived: P7.
