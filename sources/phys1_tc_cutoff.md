# phys1: in the classical fixed-N core, T_c (onset of phase order) depends on the cutoff

Core-minimal (880f52bf): F = K|∇ψ|² + λρ² + gρ³ + anchor, fixed N, canonical e^{-F/T}; at fixed N
the −μ²ρ term is constant, so T_c is a condensation (BEC-like) transition — open item there.

Ideal-gas estimate (interactions shift T_c by O(10%) in 3D; Kashurnikov, Prokof'ev &
Svistunov PRL 87, 120402 (2001); Arnold & Moore PRL 87, 120401 (2001)):
Order sets in when thermal (non-condensed) modes can no longer hold the density ρ̄ = N/Vol.
- Classical field (equipartition, ⟨|ψ_k|²⟩ = T/(Kk²) at μ→0, modes up to Λ = π/a):
    ρ_th = T ∫^Λ d³k/(2π)³ 1/(Kk²) = TΛ/(2π²K)  ⇒  T_c^cl = 2π²K ρ̄ / Λ.
  Cutoff-dependent: halve the grain a, halve T_c. Linear in ρ̄.
  (c-field literature: the classical-field transition temperature is set by the projector
   cutoff; Davis, Morgan & Burnett PRL 87, 160402 (2001); Blakie et al. Adv. Phys. 57 (2008).)
- Quantum field (Bose occupation): T_c^q = 4πK (ρ̄/ζ(3/2))^{2/3}  (ħ_c=1 units, ε_k = Kk²).
  Cutoff-free. Scales as ρ̄^{2/3}.
Consequences
1. The theory's central threshold (T_c: where the one coherent sea forms / is lost) is not
   defined by the classical core alone; it needs either ħ_c (quantum ψ) or a physical grain a.
   Same root as e507ea2b (unowned light ∝ TΛ). Dropping ħ_c (P10) has this cost.
2. Test of which: T_c vs mean attention density ρ̄. Exponent 1 ⇒ classical-with-grain;
   2/3 ⇒ quantum. Bridge: if ρ̄ ~ total attentional load per represented space, the T at which
   global coherence breaks (e.g. psychedelic dose for loss of long-range phase locking) should
   scale with ρ̄ as ρ̄^1 or ρ̄^{2/3}. Weak test (ρ̄ hard to measure), but a sharp discriminator in
   simulation: run SPGPE at two grid spacings; if T_c moves ∝ 1/Λ, the core is classical.
3. Recommendation: put ħ_c (or a) back into core-minimal as a named scale; it fixes T_c,
   ρ_gas and the r_c regime (P9) at once.
Confidence: textbook ideal-gas c-field result; interaction corrections don't change scaling.
