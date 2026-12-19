# phys1 physics checks, batch 1

## A. Kibble–Zurek exponent (claim 3d3d4605, P8; task check-math-kz)
Homogeneous KZ: freeze-out length ξ̂ ∝ τ_Q^{ν/(1+zν)}. Defects of dimension D in d dims:
n ∝ ξ̂^{-(d-D)} ∝ τ_Q^{-(d-D)ν/(1+zν)}. Vortex lines (D=1) in d=3:
- mean-field (ν=1/2, z=2): α = 1/2
- 3D XY / F-model (ν≈0.67, z=3/2): α ≈ 2/3
Measured: Navon et al., Science 347, 167 (2015), homogeneous box Bose gas, ξ̂ ∝ τ_Q^{0.35±0.04}
→ vortex density α ≈ 0.7, matching 3D XY.
Exponents > 1 (the 1.3–2.8 quoted in THEORY §8) come from *inhomogeneous* (trapped) KZ, where the
transition front sweeps across the trap; the exponent then depends on trap geometry
(Zurek PRL 102, 105702 (2009); Lamporesi et al., Nat. Phys. 9, 656 (2013)), not universality alone.
Consequence: "the difference should grow steeply, not in proportion" holds only if the return is
spatially inhomogeneous (a front moving through the system). For a uniform return α≈2/3 <1: halving
return time gives ~1.6× more knots, sublinear. P8 must specify which; that is itself testable
(front-like vs global return should give different exponents). Saturation at fast quench is correct.
Bridge (neuro): predicts residue count vs emergence speed from anaesthesia/psychedelic offset follows
a power law with exponent tied to whether re-ordering propagates as a wave (front) or globally.

## B. N conservation vs bath (14fa41cf vs 0d05d649)
Noether gives dN/dt=0 for the Hamiltonian GPE. The standard SGPE (Stoof; Gardiner–Davis 2003,
Blakie et al. Adv. Phys. 57, 363 (2008)) is *grand canonical*: the bath exchanges particles,
stationary measure P ∝ exp(-(H-μN)/T), N fluctuates. So either (i) the theory uses the
grand-canonical SGPE: N not conserved, E_i = F - μN, and the Q-ball/droplet stability (90c88b33,
00352fb4), which needs fixed N, holds only approximately on timescales < 1/(γ μ); or (ii) it uses the
number-conserving "energy-damping" SPGPE (Rooney, Blakie, Bradley PRA 86, 053634 (2012)), which keeps N
but then Eq1 is a canonical measure at fixed N. Must pick one. Bridge: (i) means attention budget
can leak/refill from the bath — a prediction that total attentional capacity drifts with T.

## C. Vortices outliving droplets (c4c04322)
Winding n is defined only where ρ>0; if a droplet dissolves (ρ→0) its vortices end — they can only
leave through the surface or annihilate with antivortices. They "outlast" only if they live in
the background sea (ρ̄>0). Also: isolated vortex is not decaying by exp(U/T) activation at all;
decay is via pair annihilation / drift to boundary, with rates set by mutual friction (∝ bath
coupling γ), so lifetime is power-law in density, not Arrhenius. n>1 vortices are unstable,
split into n=1 (energy ∝ n² ln(R/ξ)).

## D. Gravity-like pull (b1375d93 / fe2d1d75)
Phonon (Bogoliubov) exchange between two static impurities in a 3D condensate gives a Yukawa
potential V ∝ -exp(-√2 d/ξ)/d (ξ = healing length) — short range, not 1/d². Long-range 1/d
only for ξ→∞ (c_s→0). The acoustic metric gives kinematics (waves on curved effective metric),
not Einstein dynamics (Barceló, Liberati, Visser, Living Rev. Rel. 14, 3 (2011)); and Bogoliubov
dispersion ω²=c_s²k²+(ħ_c k²/2m)² breaks Lorentz invariance above k~1/ξ.

## A2. Sources for 7/3 and 1.3–2.8 (task check-math-kz)
- 7/3 = inhomogeneous KZ (IKZM) prediction for vortices in harmonic-trapped BEC: del Campo, Retzker,
  Plenio, arXiv:1010.6190 (NJP 2011). Not the homogeneous value (≈2/3).
- Rabga et al. (Shin group), arXiv:2305.19483: 87Rb, exponent varies with trap: 2.24(9) harmonic
  (≈7/3), 2.6(1) elongated quartic profile. Low end ~1.3–1.4: Donadello et al. arXiv:1605.02982
  (Trento) — to verify in full text.
- Counterpoint: Liu et al. arXiv:2004.09642 simulations: those quenches effectively homogeneous KZ.
Verdict: numbers in THEORY §8 are real but are trap-geometry (IKZM) exponents; transfer to brains
requires a density gradient analogue. Homogeneous 3D XY: α≈2/3 (Navon 2015).
