# Minimal consistent core (math1, task core-minimal)

## Setup
- Reality-space x: bounded region Ω ⊂ R³ (d=3), volume |Ω|; mean density ρ̄=N/|Ω|>0 (92a5ae93, ed638dd6).
- Field ψ on a lattice (UV cutoff; T_c depends on it). F[ψ]=∫ K/2|∇ψ|² + V(|ψ|²) + U|ψ|², U=½κ|x−x_body|².
  V(ρ)=−μ²ρ+λρ²+gρ³, g>0, μ²=a(T_c−T), λ<0 below T_m.
- Dynamics: number-conserving (energy-damping) SPGPE (e91d91c0, 660c01a0). N=∫|ψ|² is exact.
  Stationary measure P ∝ e^{−F/T} δ(N−N0) (canonical); Eq1 holds with E_i=F[ψ_i] at fixed N.
  Classical field: there is no tunnelling route.
- Noise/temperature: one dial, D=μT (μ = mobility) by fluctuation–dissipation.
- Excitations: one gapless Bogoliubov branch ħω=√(ε_k(ε_k+2V''ρ̄)), ε_k=Kk²/2; c_s=√(2λρ̄K)/ħ_c on the hat (30698180, fe2d1d75).
  There is no separate massive brightness field.
- Pull between peaks: static density response gives a Yukawa e^{−√2 d/ξ}/d; Eq3 is retired (f2d4be88).
- Subject: a region with phase coherence r_Ω≈1 plus its own anchor x_body (d421150b).
  Overlap between subjects is O=∫√(A_aA_b)e^{iΔθ} (998658bb); the self is self-overlap.
- Lengths: trap ℓ_0=(K/κ)^{1/4}; droplet size R_N≈(N/ρ0)^{1/3}; wander ℓ_T²=T/κ. Spread² ≈ R_static² + ℓ_T².
  Gaussian regime if R_N≪ℓ_0, droplet regime if R_N≫ℓ_0.
- Gaps between droplets: a dilute coexisting gas, ρ_gas>0 (light everywhere; 5c27e3c8).

## P1–P12 status
| P | Status | Change |
|---|---|---|
| 1 | modified | log term ×3/2 in d=3; resonance = |O| = BC × phase coherence |
| 2 | unchanged | Kramers τ≈τ0 e^{U/T} (classical thermal crossing) |
| 3 | unchanged | needs a first-order transition; untested (no up/down sweep data) |
| 4 | unchanged | now backed by exact N |
| 5 | modified | routes are T vs κ (not D vs κ); R is wander ℓ_T; marker τ_c=1/(μκ) (bfa8240c) |
| 6 | unchanged | qualitative; cite issue a9aecb7c |
| 7 | unchanged | the self-reflection term is still unspecified |
| 8 | modified | α≈2/3 for uniform return, >1 for a front (d58829b3) |
| 9 | modified | thermal r_c=2σ/ε, ΔF=16πσ³/3ε² (043d1873) |
| 10 | dropped | classical SPGPE has no tunnelling; needs quantised ψ |
| 11 | unchanged | LSW t^{1/3} in d=3 with conserved N: consistent |
| 12 | modified | J∝e^{−d/ξ} (Yukawa/tunnelling); oneness peaks at T*=(d/2)√(κJ) (9fc5ed83) |
Swap puzzle: the product A_aA_b is replaced by O.

Surviving unchanged: P2, P3, P4, P6, P7, P11. Modified: P1, P5, P8, P9, P12. Dropped: P10.
Open: the self-reflection (vimarsha) term for P7; the 'unowned light' second quantity (daeca679) — in this core it is ρ_gas.
