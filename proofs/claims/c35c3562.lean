import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Thermal exit rate from i over the pass B i j; E i is the current depth of i. -/
noncomputable def rate (B : ι → ι → ℝ) (E : ι → ℝ) (T : ℝ) (i j : ι) : ℝ :=
  Real.exp (-(B i j - E i) / T)

/-- Total weight of the passes out of i, with no depth in it. -/
noncomputable def W (B : ι → ι → ℝ) (T : ℝ) (i : ι) : ℝ :=
  ∑ k ∈ Finset.univ.erase i, Real.exp (-B i k / T)

/-- Chance that an exit from i goes to j. -/
noncomputable def choice (B : ι → ι → ℝ) (E : ι → ℝ) (T : ℝ) (i j : ι) : ℝ :=
  rate B E T i j / ∑ k ∈ Finset.univ.erase i, rate B E T i k

/-- The depths, hence any habit well and its history, cancel from the choice. -/
theorem choice_eq (B : ι → ι → ℝ) (E : ι → ℝ) (T : ℝ) (i j : ι) :
    choice B E T i j = Real.exp (-B i j / T) / W B T i := by
  have h : ∀ k, rate B E T i k = Real.exp (E i / T) * Real.exp (-B i k / T) := by
    intro k
    rw [rate, ← Real.exp_add]
    congr 1
    ring
  unfold choice W
  simp only [h]
  rw [← Finset.mul_sum, mul_div_mul_left _ _ (Real.exp_pos _).ne']

/-- With symmetric passes, no net loop, even if the depths differ at every step. -/
theorem no_loop (B : ι → ι → ℝ) (hB : ∀ i j, B i j = B j i) (T : ℝ)
    (E1 E2 E3 E4 E5 E6 : ι → ℝ) (a b c : ι) :
    choice B E1 T a b * choice B E2 T b c * choice B E3 T c a =
    choice B E4 T a c * choice B E5 T c b * choice B E6 T b a := by
  simp only [choice_eq]
  rw [hB c a, hB c b, hB b a]
  ring
