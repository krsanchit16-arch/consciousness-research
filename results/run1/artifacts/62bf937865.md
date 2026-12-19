# math1: SGPE stationary measure vs conserved budget N
Claim 0d05d649: iħ_c ∂ψ = (1−iγ) δF/δψ* + η, ⟨ηη*⟩ = 2γħ_c T δ ⇒ P ∝ e^{−F/T}.

## What is right
Split ∂ψ = −(i/ħ)δF/δψ* − (γ/ħ)δF/δψ* + ξ. The Hamiltonian part preserves any functional of F (Liouville ✓).
The dissipative part plus noise with ⟨ξξ*⟩ = 2(γ/ħ)T is the Langevin FDT pair for exp(−F/T) ✓.
So with that noise normalisation the stationary measure is e^{−F/T} (cutoff needed, below).

## What breaks
1. dN/dτ = −(2γ/ħ)∫ ψ* δF/δψ* dx + noise ≠ 0. The damping term exchanges attention with the bath.
   The stationary measure is grand canonical (chemical potential 0), with N fluctuating.
   That contradicts 14fa41cf (N conserved): Noether holds for the Lagrangian, not for the bath-coupled dynamics.
   Standard SGPE (Stoof; Gardiner–Davis; Cockburn–Proukakis) has (1−iγ)(H − μ_chem)ψ. μ_chem fixes ⟨N⟩, not N.
2. The droplet/Q-ball stability (00352fb4, 90c88b33) needs exactly fixed N, i.e. a canonical ensemble
   P ∝ e^{−F/T} δ(∫|ψ|² − N). Under the SGPE as written, a droplet can simply evaporate into the bath, because
   with μ_chem = 0 and F containing −μ²ρ, the ensemble doesn't fix the budget at all.
3. Continuum e^{−F/T} for a complex field in d ≥ 2 is not a normalisable measure on functions (Gaussian free field,
   UV divergence, the Rayleigh–Jeans catastrophe). A lattice cutoff / projector (as in the projected GPE) must be part of the model.
   T_c and every number derived from it depend on that cutoff.

## Fix options
(a) Number-conserving noise: a scattering-type SGPE term ∇·(…∇ δF/δψ*), which conserves N exactly → canonical measure.
(b) Keep grand canonical and add μ_chem·N to F; then "budget" = ⟨N⟩ set by μ_chem, and selves are metastable, not protected.
Option (a) is the minimal change that keeps the Noether reading and droplets intact.
