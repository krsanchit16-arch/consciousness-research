/-
Claim c711f719 (precarious window). With N_c(λ) = a/λ² (a = c K^{3/2} g^{1/2} > 0),
the lower edge N_c(λ)(λ/λ_eff)² equals N_c(λ_eff). If the learned well deepens the
attraction (|λ_eff| > |λ|), the window N_c(λ_eff) < N < N_c(λ) is non-empty, and its
relative width (N_c(λ) - N_c(λ_eff))/N_c(λ) = 1 - (λ/λ_eff)², with no units.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Window

noncomputable def Nc (a lam : ℝ) : ℝ := a / lam ^ 2

theorem lower_edge (a lam le : ℝ) (hl : lam ≠ 0) (he : le ≠ 0) :
    Nc a lam * (lam / le) ^ 2 = Nc a le := by
  unfold Nc
  field_simp

theorem window_nonempty (a lam le : ℝ) (ha : 0 < a) (hl : lam ≠ 0)
    (hdeep : |lam| < |le|) : Nc a le < Nc a lam := by
  unfold Nc
  have h1 : 0 < lam ^ 2 := by positivity
  have h2 : lam ^ 2 < le ^ 2 := by
    rw [← sq_abs lam, ← sq_abs le]
    have : 0 ≤ |lam| := abs_nonneg _
    nlinarith
  exact div_lt_div_of_pos_left ha h1 h2

theorem rel_width (a lam le : ℝ) (ha : 0 < a) (hl : lam ≠ 0) (he : le ≠ 0) :
    (Nc a lam - Nc a le) / Nc a lam = 1 - (lam / le) ^ 2 := by
  unfold Nc
  field_simp

end Window
