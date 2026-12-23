/-
Claim 264e716a: 2D thin-wall droplet.
E(R) = -b·π·R² + 2·π·σ·R. For R > 0, E(R) = 0 iff R = 2σ/b (b > 0).
The droplet is bound (E < 0) iff R > 2σ/b.
At fixed areal density ρ0 > 0, N = π·ρ0·R² gives R = √(N/(π·ρ0)), so R scales as N^(1/2):
R(4N) = 2·R(N).
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Sqrt
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity

noncomputable section

namespace Edge2D

def E (b σ R : ℝ) : ℝ := -b * Real.pi * R ^ 2 + 2 * Real.pi * σ * R

theorem E_factor (b σ R : ℝ) : E b σ R = Real.pi * R * (2 * σ - b * R) := by
  unfold E; ring

/-- Zero-energy radius in 2D is 2σ/b. -/
theorem E_zero_iff {b σ R : ℝ} (hb : 0 < b) (hR : 0 < R) :
    E b σ R = 0 ↔ R = 2 * σ / b := by
  rw [E_factor]
  have hp : Real.pi * R ≠ 0 := by positivity
  constructor
  · intro h
    have h2 : 2 * σ - b * R = 0 := by
      rcases mul_eq_zero.mp h with h1 | h1
      · exact absurd h1 hp
      · exact h1
    field_simp
    linarith
  · intro h
    rw [h]
    field_simp
    ring

/-- Bound (negative energy) iff R exceeds 2σ/b. -/
theorem E_neg_iff {b σ R : ℝ} (hb : 0 < b) (hR : 0 < R) :
    E b σ R < 0 ↔ 2 * σ / b < R := by
  rw [E_factor]
  have hp : 0 < Real.pi * R := by positivity
  rw [div_lt_iff₀ hb]
  constructor
  · intro h
    have : 2 * σ - b * R < 0 := by
      by_contra hc
      push_neg at hc
      have := mul_nonneg hp.le hc
      linarith
    linarith
  · intro h
    have : 2 * σ - b * R < 0 := by linarith
    exact mul_neg_of_pos_of_neg hp this

/-- Radius at fixed areal density. -/
def Rad (ρ0 N : ℝ) : ℝ := Real.sqrt (N / (Real.pi * ρ0))

theorem Rad_spec {ρ0 N : ℝ} (hρ : 0 < ρ0) (hN : 0 ≤ N) :
    Real.pi * ρ0 * (Rad ρ0 N) ^ 2 = N := by
  unfold Rad
  have hd : 0 ≤ N / (Real.pi * ρ0) := by positivity
  rw [Real.sq_sqrt hd]
  field_simp

/-- Square-root scaling: quadrupling N doubles R. -/
theorem Rad_four {ρ0 N : ℝ} (hρ : 0 < ρ0) (hN : 0 ≤ N) :
    Rad ρ0 (4 * N) = 2 * Rad ρ0 N := by
  unfold Rad
  have hd : 0 ≤ N / (Real.pi * ρ0) := by positivity
  rw [show 4 * N / (Real.pi * ρ0) = 2 ^ 2 * (N / (Real.pi * ρ0)) by ring]
  rw [Real.sqrt_mul (by norm_num) _, Real.sqrt_sq (by norm_num)]

end Edge2D
