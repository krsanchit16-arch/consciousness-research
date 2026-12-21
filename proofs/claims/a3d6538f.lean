import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

/-! a3d6538f predicts η = T/(2πKρ0) ≤ 1/4 throughout the BKT quasi-ordered phase.
Under the theory's F = K|∇ψ|², the phase stiffness is J = 2Kρ0 and the BKT point is
T_BKT = πJ/2 = πKρ0 (universal jump). Part 1: the correct η = T/(2πJ) = T/(4πKρ0) equals
1/4 at T_BKT. Part 2 (refutation): a3d6538f's formula exceeds 1/4 inside the ordered phase
(it reaches 1/2 at T_BKT), so formula and bound are inconsistent; it is off by a factor 2. -/

theorem eta_correct_at_bkt (K ρ0 : ℝ) (hK : 0 < K) (hρ : 0 < ρ0) :
    (Real.pi * K * ρ0) / (2 * Real.pi * (2 * K * ρ0)) = 1 / 4 := by
  have hpi := Real.pi_pos
  field_simp
  ring

theorem a3d6538f_refuted (K ρ0 : ℝ) (hK : 0 < K) (hρ : 0 < ρ0) :
    ¬ (∀ T : ℝ, 0 < T → T ≤ Real.pi * K * ρ0 → T / (2 * Real.pi * K * ρ0) ≤ 1 / 4) := by
  intro h
  have hpi := Real.pi_pos
  have hpos : 0 < Real.pi * K * ρ0 := by positivity
  have h1 := h (Real.pi * K * ρ0) hpos le_rfl
  have h2 : Real.pi * K * ρ0 / (2 * Real.pi * K * ρ0) = 1 / 2 := by
    rw [div_eq_iff (by positivity)]
    ring
  rw [h2] at h1
  norm_num at h1
