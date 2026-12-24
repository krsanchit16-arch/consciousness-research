import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-- t* B = (U0-U1) + K log(U0/U1) lies between (U0-U1)(1+K/U0) and (U0-U1)(1+K/U1). -/
theorem lifetime_bounds (U0 U1 K : ℝ) (h1 : 0 < U1) (h : U1 < U0) (hK : 0 ≤ K) :
    (U0 - U1) * (1 + K / U0) ≤ (U0 - U1) + K * Real.log (U0 / U1) ∧
    (U0 - U1) + K * Real.log (U0 / U1) ≤ (U0 - U1) * (1 + K / U1) := by
  have h0 : 0 < U0 := h1.trans h
  have a := Real.log_le_sub_one_of_pos (div_pos h0 h1)
  have b := Real.log_le_sub_one_of_pos (div_pos h1 h0)
  have c : Real.log (U1 / U0) = -Real.log (U0 / U1) := by rw [← Real.log_inv, inv_div]
  rw [c] at b
  have a' := mul_le_mul_of_nonneg_left a hK
  have b' := mul_le_mul_of_nonneg_left b hK
  have e0 : (U0 - U1) * (1 + K / U0) = (U0 - U1) - K * (U1 / U0 - 1) := by
    field_simp
    ring
  have e1 : (U0 - U1) * (1 + K / U1) = (U0 - U1) + K * (U0 / U1 - 1) := by
    field_simp
    ring
  constructor
  · rw [e0]; linarith
  · rw [e1]; linarith
