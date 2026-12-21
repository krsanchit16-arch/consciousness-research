/-
Claim ac1c3bd7: Mexican hat V(ρ) = -μ²ρ + λρ², λ > 0. Proved:
* V(ρ) = V(v²) + λ(ρ - v²)², v² = μ²/(2λ): v² is the strict global minimum, V(v²) = -μ⁴/(4λ).
* for μ ≠ 0 the even state ρ = 0 is not the minimum (V(v²) < V(0) = 0).
* fixed-N point (task prove-contested): for densities ρ_i on cells of volume a summing to N,
  Σ a·(-μ²ρ_i) = -μ²N whatever the profile, so μ² cannot select a configuration at fixed N.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity

namespace Hat

def V (μ lam ρ : ℝ) : ℝ := -μ ^ 2 * ρ + lam * ρ ^ 2

theorem V_square (μ lam ρ : ℝ) (hl : 0 < lam) :
    V μ lam ρ = -(μ ^ 4 / (4 * lam)) + lam * (ρ - μ ^ 2 / (2 * lam)) ^ 2 := by
  unfold V
  field_simp
  ring

theorem V_min_strict (μ lam ρ : ℝ) (hl : 0 < lam) (hρ : ρ ≠ μ ^ 2 / (2 * lam)) :
    V μ lam (μ ^ 2 / (2 * lam)) < V μ lam ρ := by
  rw [V_square μ lam ρ hl, V_square μ lam _ hl]
  have h1 : ρ - μ ^ 2 / (2 * lam) ≠ 0 := sub_ne_zero.mpr hρ
  have : 0 < lam * (ρ - μ ^ 2 / (2 * lam)) ^ 2 := by positivity
  simp only [sub_self, ne_eq, OfNat.ofNat_ne_zero, not_false_eq_true, zero_pow, mul_zero,
    add_zero]
  linarith

theorem even_state_not_min (μ lam : ℝ) (hl : 0 < lam) (hμ : μ ≠ 0) :
    V μ lam (μ ^ 2 / (2 * lam)) < V μ lam 0 := by
  have hv : μ ^ 2 / (2 * lam) ≠ 0 := by positivity
  exact V_min_strict μ lam 0 hl (Ne.symm hv)

/-- At fixed N the linear term is the same constant for every profile. -/
theorem linear_term_fixed_N {n : ℕ} (μ a N : ℝ) (ρ : Fin n → ℝ)
    (hN : ∑ i, a * ρ i = N) : ∑ i, a * (-μ ^ 2 * ρ i) = -μ ^ 2 * N := by
  rw [← hN, Finset.mul_sum]
  refine Finset.sum_congr rfl (fun i _ => ?_)
  ring

end Hat
