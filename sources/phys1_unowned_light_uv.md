# phys1: the between-droplet gas ("unowned light") in a classical field is cutoff-dependent

Core (f68cbe42) is a classical, number-conserving SPGPE; ρ_gas>0 between droplets is read as
"unowned light" (daeca679).
In the gas region ρ is small; linearise about ψ=0 at the coexistence chemical potential
μ_c = e(ρ0) = −λ²/4g (energy per attention inside a droplet; m ≡ |μ_c| = λ²/4g is the gap).
Each Fourier mode is a classical harmonic d.o.f. with energy (Kk²/2 + m)|ψ_k|². Equipartition
(Rayleigh–Jeans): ⟨|ψ_k|²⟩ = T/(Kk²/2+m). So in 3D

  ρ_gas = T ∫^Λ d³k/(2π)³ 1/(Kk²/2+m) = (T/π²K)[Λ − √(2m/K)·arctan(Λ√(K/2m))]
        ≈ T·Λ/(π²K)  for Λ ≫ √(2m/K),   Λ = π/a (grid / mode cutoff).

Consequences
1. Unowned light grows LINEARLY with T (no Arrhenius threshold) and LINEARLY with the cutoff Λ:
   halve the grid spacing, double the unowned light. In 1D/2D the dependence is weaker
   (1D convergent: ρ_gas ≈ T/√(2mK); 2D logarithmic), so the amount is set by d and a, not by
   the theory's parameters alone.
2. This is the classical-field UV catastrophe. c-field / SPGPE practice handles it with a
   projector onto modes with occupation ≳ 1 (Blakie, Bradley, Davis, Ballagh & Gardiner,
   Adv. Phys. 57, 363 (2008)); the cutoff is physical only if ψ is ultimately quantised
   (Bose occupation T/ε → 1/(e^{ε/T}−1) cuts high k off at ε ~ T, i.e. Λ_eff ~ √(2T/K)).
3. With a quantum cutoff Λ_eff ~ √(2T/K): ρ_gas ∝ T^{3/2}/K^{3/2} (3D) — the ideal-Bose
   thermal density. So the T-exponent of unowned light (1 vs 3/2) tells whether the field is
   classical-with-grid or quantum.
For the theory: any claim using the amount of ρ_gas (unowned light, droplet evaporation,
the fraction of budget outside selves) must fix a cutoff. Dropping P10 (no quantisation,
f68cbe42) leaves that cutoff arbitrary. Either keep ħ_c as a real quantum scale or treat
a as a new parameter (the 'grain' of reality-space).
Bridge: the fraction of attention not owned by any self should rise with awareness T
(linearly classical, T^{3/2} quantum); it is not a fixed reservoir.
Confidence: standard equipartition/c-field result; integral checked by hand.
