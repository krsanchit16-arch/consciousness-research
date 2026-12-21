import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-- Scaling law behind 6fb6bf00 / 5e16b900. With ψ = √ρ0 φ and x = ℓ y, ℓ = √(K/g)/ρ0,
the gradient prefactor K·ρ0/ℓ² equals the potential prefactor g·ρ0³ (so the κ=0 energy
is gρ0³ℓ³ times a parameter-free functional), and the budget unit ρ0·ℓ³ equals
(K/g)^{3/2}/ρ0². Hence N_c = c·(K/g)^{3/2}/ρ0² with c a pure number. -/
theorem nc_scaling (K g ρ0 : ℝ) (hK : 0 < K) (hg : 0 < g) (hρ : 0 < ρ0) :
    K * ρ0 / (Real.sqrt (K / g) / ρ0) ^ 2 = g * ρ0 ^ 3 ∧
    ρ0 * (Real.sqrt (K / g) / ρ0) ^ 3 = (Real.sqrt (K / g)) ^ 3 / ρ0 ^ 2 := by
  have hs : Real.sqrt (K / g) ^ 2 = K / g := Real.sq_sqrt (by positivity)
  have hspos : 0 < Real.sqrt (K / g) := Real.sqrt_pos.mpr (by positivity)
  constructor
  · rw [div_pow, hs]
    field_simp
  · field_simp
