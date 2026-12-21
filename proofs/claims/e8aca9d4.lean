/-
Claim e8aca9d4 (P12 range from the core). Gas gap m = λ²/(4g); tunnelling length
ξ = √(K/m) = 2√(K g)/|λ|. Lock needs E_J(d) = E0·exp(-d/ξ) > T, which holds
exactly when d < d* = ξ·log(E0/T).
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Range

/-- ξ = √(K/m) with m = λ²/(4g) equals 2√(K g)/|λ|. -/
theorem xi_formula (K g lam : ℝ) (hK : 0 ≤ K) (hg : 0 < g) (hl : lam ≠ 0) :
    Real.sqrt (K / (lam ^ 2 / (4 * g))) = 2 * Real.sqrt (K * g) / |lam| := by
  have hl2 : 0 < lam ^ 2 := by positivity
  have h1 : K / (lam ^ 2 / (4 * g)) = (2 * Real.sqrt (K * g) / |lam|) ^ 2 := by
    rw [div_pow, mul_pow, Real.sq_sqrt (by positivity), sq_abs]
    field_simp
    ring
  rw [h1, Real.sqrt_sq (by positivity)]

/-- Lock threshold: E0·exp(-d/ξ) > T iff d < ξ·log(E0/T). -/
theorem lock_iff (E0 T ξ d : ℝ) (hE : 0 < E0) (hT : 0 < T) (hξ : 0 < ξ) :
    T < E0 * Real.exp (-d / ξ) ↔ d < ξ * Real.log (E0 / T) := by
  have hpos : 0 < E0 * Real.exp (-d / ξ) := by positivity
  rw [← Real.log_lt_log_iff hT hpos, Real.log_mul hE.ne' (Real.exp_pos _).ne',
    Real.log_exp, Real.log_div hE.ne' hT.ne']
  constructor
  · intro h
    have : -d / ξ > Real.log T - Real.log E0 := by linarith
    rw [gt_iff_lt, lt_div_iff₀ hξ] at this
    nlinarith
  · intro h
    have : Real.log T - Real.log E0 < -d / ξ := by
      rw [lt_div_iff₀ hξ]
      nlinarith
    linarith

end Range
