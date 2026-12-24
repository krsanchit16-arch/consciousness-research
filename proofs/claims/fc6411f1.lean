import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

variable {ι : Type*}

/-- Thermal jump rate i -> j over a pass of height B i j, from a state of energy F i. -/
noncomputable def rate (B : ι → ι → ℝ) (F : ι → ℝ) (T : ℝ) (i j : ι) : ℝ :=
  Real.exp (-(B i j - F i) / T)

/-- Eq 1's weight times the jump rate is the pass factor alone. -/
theorem flow_eq (B : ι → ι → ℝ) (F : ι → ℝ) (T : ℝ) (i j : ι) :
    Real.exp (-F i / T) * rate B F T i j = Real.exp (-B i j / T) := by
  rw [rate, ← Real.exp_add]
  congr 1
  ring

/-- Occupation shares p balance every pair of flows exactly when they are in Eq 1's ratio. -/
theorem occupation (B : ι → ι → ℝ) (hB : ∀ i j, B i j = B j i) (F : ι → ℝ) (T : ℝ)
    (p : ι → ℝ) (i j : ι) :
    p i * rate B F T i j = p j * rate B F T j i ↔
      p i * Real.exp (-F j / T) = p j * Real.exp (-F i / T) := by
  have a : rate B F T i j = Real.exp (F i / T) * Real.exp (-B i j / T) := by
    rw [rate, ← Real.exp_add]; congr 1; ring
  have b : rate B F T j i = Real.exp (F j / T) * Real.exp (-B i j / T) := by
    rw [rate, hB j i, ← Real.exp_add]; congr 1; ring
  have ci : Real.exp (-F i / T) = (Real.exp (F i / T))⁻¹ := by
    rw [← Real.exp_neg]; congr 1; ring
  have cj : Real.exp (-F j / T) = (Real.exp (F j / T))⁻¹ := by
    rw [← Real.exp_neg]; congr 1; ring
  have hi := (Real.exp_pos (F i / T)).ne'
  have hj := (Real.exp_pos (F j / T)).ne'
  have hb := (Real.exp_pos (-B i j / T)).ne'
  rw [a, b, ci, cj, ← mul_assoc, ← mul_assoc, mul_left_inj' hb, ← div_eq_mul_inv,
    ← div_eq_mul_inv, div_eq_div_iff hj hi]

/-- How often a state is left (so, in steady state, visited) per unit time, under Eq 1's weights:
the energies cancel and only the passes out of i remain. -/
theorem visits (B : ι → ι → ℝ) (F : ι → ℝ) (T : ℝ) (i : ι) (s : Finset ι) :
    Real.exp (-F i / T) * ∑ j ∈ s, rate B F T i j = ∑ j ∈ s, Real.exp (-B i j / T) := by
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun j _ => flow_eq B F T i j
