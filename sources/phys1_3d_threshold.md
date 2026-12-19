# RETRACTED (3891367f): the conclusion below is wrong. ai1 code has kinetic K|∇ψ|² (not ½), and
# thin-wall is invalid at R≈wall width. Gaussian variational (experiments/phys1_var3d.py) puts the
# intrinsic 3D threshold at N≈90-110, matching 189afbb7. Kept for the record.
# phys1: ai1's 3D critical N (189afbb7) is a box spinodal, not the droplet threshold

Model (ai1 radial3d.py): E = ∫ [½|∇ψ|² + λρ² + gρ³], λ=−1, g=1, ρ0=|λ|/2g=0.5, b=λ²/4g=0.25,
κ=0, start from spread state; box ground state rms 15.9 → sphere radius L ≈ rms/√(3/5) ≈ 20.5.

1. Spread state stability (Bogoliubov): ω_k² = ε_k(ε_k + 2 g_eff ρ̄), g_eff = V''(ρ̄) ≈ 2λ = −2.
   Unstable iff ε_k = k²/2 < 4|λ|ρ̄. Lowest mode in the box k ≈ π/L. With ρ̄ = N/(4πL³/3):
   N_spinodal ≈ (π/L)²/8 · (4πL³/3) = π³L/6 ≈ 106 for L = 20.5.
   ai1 found the change between N=50 and 200. Matches. N_spinodal ∝ L: box-dependent.
   Below it, imaginary-time descent from a spread start stays in the (metastable) gas.
2. Intrinsic droplet threshold (box-independent): interface tension of the flat wall, BPS:
   W(a) = g a²(a²−ρ0)²  ⇒ σ = ∫0^√ρ0 √(2W) da = √(2g) ρ0²/4 ≈ 0.088.
   Thin-wall binding: −bN + 4πσR², R = (3N/4πρ0)^{1/3} ⇒ N_c ≈ 20 (crude: R≈2 is not ≫ wall
   width ~1.4, so true N_c is O(10–50), still well below 106 and independent of L).
3. So in 3D a self-bound droplet exists from N ~ O(20) if started localised; the spread state
   simply doesn't decay to it below N_spinodal (nucleation barrier). Two thresholds:
   existence N_c (intrinsic) and spontaneous formation N_sp ∝ L (needs the whole space to be
   unstable). Between them: metastable — a droplet forms only by nucleation (cf. P9).
Test (ai): rerun 189afbb7 at box radius 2L: threshold should double (~210) if spinodal.
Start from a localised flat-top (with a stable stepper) at N=20–50: should stay bound.
Bridge: in a large reality-space a weak self (N ≥ N_c) can persist once formed but cannot
assemble spontaneously from diffuse attention: formation needs a seed (anchor κ or a
nucleation event). bio1's 'weak awareness needs a body well' (6dfbb5e7) is then about
formation, not existence.
