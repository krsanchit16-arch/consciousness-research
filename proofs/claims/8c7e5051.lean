/-
# "Coldest is best" and "middle is best" are one formula, split by distance d

Context: contradiction 1 (a1687c5b), claims 9fc5ed83 and 3e9b33cd.
Overlap × coherence, with coupling J held fixed:
    O(T) = exp (-κ d² / (8T)) * exp (-T / (2J)).

* `peak`          : for d > 0, O has a unique maximum at T* = (d/2) √(κJ), linear in d.
* `zero_distance` : for d = 0, O strictly falls with T, so colder is always better.
Statements about the formula only.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

noncomputable section

namespace OnenessDistance

def oneness (κ J d T : ℝ) : ℝ :=
  Real.exp (-(κ * d ^ 2 / (8 * T))) * Real.exp (-(T / (2 * J)))

def Tbest (κ J d : ℝ) : ℝ := d / 2 * Real.sqrt (κ * J)

theorem peak {κ J d T : ℝ} (hκ : 0 < κ) (hJ : 0 < J) (hd : 0 < d) (hT : 0 < T)
    (hne : T ≠ Tbest κ J d) :
    oneness κ J d T < oneness κ J d (Tbest κ J d) := by
  unfold Tbest at *
  have hs : 0 < Real.sqrt (κ * J) := Real.sqrt_pos.mpr (mul_pos hκ hJ)
  have hsq : Real.sqrt (κ * J) ^ 2 = κ * J := Real.sq_sqrt (mul_pos hκ hJ).le
  generalize Real.sqrt (κ * J) = s at *
  have hk : κ = s ^ 2 / J := by rw [hsq]; field_simp
  subst hk
  unfold oneness
  rw [← Real.exp_add, ← Real.exp_add]
  apply Real.exp_lt_exp.mpr
  have e : (-(s ^ 2 / J * d ^ 2 / (8 * (d / 2 * s))) + -(d / 2 * s / (2 * J)))
      - (-(s ^ 2 / J * d ^ 2 / (8 * T)) + -(T / (2 * J)))
      = (T - d / 2 * s) ^ 2 / (2 * J * T) := by
    field_simp
    ring
  have p : 0 < (T - d / 2 * s) ^ 2 / (2 * J * T) :=
    div_pos (pow_pos_of_ne hne) (by positivity)
  linarith
where
  pow_pos_of_ne {a b : ℝ} (h : a ≠ b) : 0 < (a - b) ^ 2 := by
    have := sub_ne_zero.mpr h
    positivity

theorem zero_distance {κ J : ℝ} (hJ : 0 < J) :
    StrictAnti (oneness κ J 0) := by
  intro a b hab
  have h : a / (2 * J) < b / (2 * J) := div_lt_div_of_pos_right hab (by positivity)
  simpa [oneness] using h

end OnenessDistance
