import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! 3D droplet, κ = 0: E(R) = 4πσR² − (4π/3) b R³. For R, σ, b > 0: E(R) < 0 ↔ R > 3σ/b. -/

theorem droplet_binds (σ b R : ℝ) (hb : 0 < b) (hR : 0 < R) :
    4 * Real.pi * σ * R ^ 2 - 4 * Real.pi / 3 * b * R ^ 3 < 0 ↔ 3 * σ / b < R := by
  have hpi : 0 < Real.pi := Real.pi_pos
  have hk : 0 < 4 * Real.pi / 3 * R ^ 2 := by positivity
  have key : 4 * Real.pi * σ * R ^ 2 - 4 * Real.pi / 3 * b * R ^ 3
      = 4 * Real.pi / 3 * R ^ 2 * (3 * σ - b * R) := by ring
  rw [key, div_lt_iff₀ hb]
  constructor
  · intro h
    have : 3 * σ - b * R < 0 := by
      by_contra hc
      push_neg at hc
      have := mul_nonneg hk.le hc
      linarith
    linarith
  · intro h
    have : 3 * σ - b * R < 0 := by linarith
    exact mul_neg_of_pos_of_neg hk this
