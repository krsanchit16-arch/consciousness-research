import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Real

/-- Thin-wall energy of a flat (2D) droplet, E(R) = -bπR² + 2πσR, is zero for R > 0
exactly at R = 2σ/b. -/
theorem edge_2d_zero (b σ R : ℝ) (hb : 0 < b) (hR : 0 < R) :
    -(b * π * R ^ 2) + 2 * π * σ * R = 0 ↔ R = 2 * σ / b := by
  have e : -(b * π * R ^ 2) + 2 * π * σ * R = π * R * (2 * σ - R * b) := by ring
  rw [eq_div_iff hb.ne', e, mul_eq_zero, or_iff_right (mul_pos pi_pos hR).ne', sub_eq_zero]
  exact eq_comm

/-- It is negative (the droplet holds itself together) exactly above that radius. -/
theorem edge_2d_bound (b σ R : ℝ) (hb : 0 < b) (hR : 0 < R) :
    -(b * π * R ^ 2) + 2 * π * σ * R < 0 ↔ 2 * σ / b < R := by
  have e : -(b * π * R ^ 2) + 2 * π * σ * R = π * R * (2 * σ - R * b) := by ring
  have hpR := mul_pos pi_pos hR
  rw [div_lt_iff₀ hb, e]
  constructor
  · intro h
    by_contra hc
    have hc' := not_lt.mp hc
    linarith [mul_nonneg hpR.le (sub_nonneg.mpr hc')]
  · intro h
    have := mul_pos hpR (sub_pos.mpr h)
    linarith

/-- At fixed areal density ρ, a disc holding budget N has R = √(N/(πρ)). -/
theorem size_2d (N ρ R : ℝ) (hρ : 0 < ρ) (hR : 0 ≤ R) (h : ρ * (π * R ^ 2) = N) :
    R = √(N / (π * ρ)) := by
  have hp := pi_pos
  have e : N / (π * ρ) = R ^ 2 := by
    rw [← h, div_eq_iff (by positivity)]
    ring
  rw [e, Real.sqrt_sq hR]

/-- So multiplying the budget by s multiplies the radius by √s: exponent 1/2, not 1/3. -/
theorem scaling_2d (N ρ s : ℝ) (hs : 0 ≤ s) :
    √(s * N / (π * ρ)) = √s * √(N / (π * ρ)) := by
  rw [mul_div_assoc, Real.sqrt_mul hs]
