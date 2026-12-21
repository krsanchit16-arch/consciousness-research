/-
Claim 00352fb4: with V = -μ²ρ + lamρ² + gρ³, lam<0, g>0, the energy per unit attention
e(ρ) = V/ρ = -μ² + lamρ + gρ² is minimal at ρ0 = |lam|/(2g) = -lam/(2g), with
e(ρ0) - e(0) = -lam²/(4g) < 0 (binding: gathering beats spreading thin).
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring

namespace Droplet

/-- Energy per unit attention. -/
def e (μ lam g ρ : ℝ) : ℝ := -μ ^ 2 + lam * ρ + g * ρ ^ 2

/-- Completing the square: e(ρ) = e(ρ0) + g (ρ - ρ0)². -/
theorem e_square (μ lam g ρ : ℝ) (hg : 0 < g) :
    e μ lam g ρ = (-μ ^ 2 - lam ^ 2 / (4 * g)) + g * (ρ - (-lam / (2 * g))) ^ 2 := by
  unfold e
  field_simp
  ring

/-- Value at ρ0. -/
theorem e_at_rho0 (μ lam g : ℝ) (hg : 0 < g) :
    e μ lam g (-lam / (2 * g)) = -μ ^ 2 - lam ^ 2 / (4 * g) := by
  rw [e_square μ lam g _ hg]
  ring

/-- ρ0 is a global minimum of e. -/
theorem e_min (μ lam g ρ : ℝ) (hg : 0 < g) :
    e μ lam g (-lam / (2 * g)) ≤ e μ lam g ρ := by
  rw [e_at_rho0 μ lam g hg, e_square μ lam g ρ hg]
  have : 0 ≤ g * (ρ - (-lam / (2 * g))) ^ 2 := by positivity
  linarith

/-- The minimum is strict: any other density costs more. -/
theorem e_min_strict (μ lam g ρ : ℝ) (hg : 0 < g) (hρ : ρ ≠ -lam / (2 * g)) :
    e μ lam g (-lam / (2 * g)) < e μ lam g ρ := by
  rw [e_at_rho0 μ lam g hg, e_square μ lam g ρ hg]
  have h1 : ρ - (-lam / (2 * g)) ≠ 0 := sub_ne_zero.mpr hρ
  have : 0 < g * (ρ - (-lam / (2 * g))) ^ 2 := by positivity
  linarith

/-- With lam < 0, ρ0 > 0 (a physical density) and binding e(ρ0) - e(0) = -lam²/(4g) < 0. -/
theorem binding (μ lam g : ℝ) (hg : 0 < g) (hl : lam < 0) :
    0 < -lam / (2 * g) ∧
    e μ lam g (-lam / (2 * g)) - e μ lam g 0 = -(lam ^ 2 / (4 * g)) ∧
    e μ lam g (-lam / (2 * g)) - e μ lam g 0 < 0 := by
  have hρ : 0 < -lam / (2 * g) := by
    apply div_pos <;> linarith
  have hv : e μ lam g (-lam / (2 * g)) - e μ lam g 0 = -(lam ^ 2 / (4 * g)) := by
    rw [e_at_rho0 μ lam g hg]
    unfold e
    ring
  refine ⟨hρ, hv, ?_⟩
  rw [hv]
  have : 0 < lam ^ 2 / (4 * g) := by
    have : 0 < lam ^ 2 := by nlinarith
    positivity
  linarith

end Droplet
