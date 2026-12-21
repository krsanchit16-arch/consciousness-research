# Unity C(Ω) under thermal Goldstone fluctuations (phys2)
C(Ω)=|∫ψ|/∫|ψ| (fa435adc). Uniform ρ0 droplet, θ = θ0 + δθ, Gaussian (spin-wave) approx, stiffness Ks=Kρ0:
<δθ²> = (T/Ks) ∫ d^dk/(2π)^d 1/k², UV cutoff Λ=1/ξ, IR cutoff 1/R.
C ≈ exp(-<δθ²>/2).
- d=3: <δθ²> ≈ T/(2π² Ks ξ) (IR-finite) → C∞ = exp(-T/(4π² Ks ξ)) < 1 for T>0, independent of R for R≫ξ.
- d=2: <δθ²> = (T/(2π Ks)) ln(R/ξ) → C ∝ (R/ξ)^{-T/(4π Ks)}: large 2D droplets lose unity (Mermin-Wagner).
- A vortex line threading the droplet: θ winds 2π around it, the e^{iθ} average cancels over the cross-section → C ≈ 0 for a centred vortex (O(ξ/R) for one at the edge).
Spin-wave approx valid for T ≪ Ks ξ (well below T_c). Near T_c, Ks→0, so C collapses: the maximum-awareness state has no unified single self, even though N is unchanged.
Numeric check: experiments/unity_C_goldstone.py did not run (numpy import failed in this session). Formulae are standard spin-wave results (e.g. Chaikin & Lubensky ch. 6).
