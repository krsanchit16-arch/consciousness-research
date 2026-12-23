import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Real

/-- Bouts come in two hidden depths, shares p and q, with constant exit rates a ≠ b.
Neither kind ages. The pooled exit rate at bout age t is still strictly below that at any
earlier age s. So a falling exit rate does not show that a state gets stickier with time. -/
theorem pooled_exit_rate_falls (p q a b s t : ℝ) (hp : 0 < p) (hq : 0 < q)
    (hab : a ≠ b) (hst : s < t) :
    (p * a * exp (-(a * t)) + q * b * exp (-(b * t))) /
        (p * exp (-(a * t)) + q * exp (-(b * t))) <
      (p * a * exp (-(a * s)) + q * b * exp (-(b * s))) /
        (p * exp (-(a * s)) + q * exp (-(b * s))) := by
  have key : 0 < (a - b) * (exp (-(a * s)) * exp (-(b * t)) -
      exp (-(a * t)) * exp (-(b * s))) := by
    rw [← exp_add, ← exp_add]
    rcases lt_or_gt_of_ne hab with h | h
    · apply mul_pos_of_neg_of_neg (by linarith)
      apply sub_neg_of_lt
      apply exp_lt_exp.mpr
      nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hst)]
    · apply mul_pos (by linarith)
      apply sub_pos_of_lt
      apply exp_lt_exp.mpr
      nlinarith [mul_pos (sub_pos.mpr h) (sub_pos.mpr hst)]
  have hpq := mul_pos (mul_pos hp hq) key
  rw [div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [hpq]

/-- Same mix. Two bouts sharing one depth both outlast x and y with probability S(x+y),
which is at least S(x) S(y), the value for bouts with unrelated depths. -/
theorem shared_depth_bound (p q a b x y : ℝ) (hp : 0 ≤ p) (hq : 0 ≤ q) (h1 : p + q = 1)
    (hx : 0 ≤ x) (hy : 0 ≤ y) :
    (p * exp (-(a * x)) + q * exp (-(b * x))) * (p * exp (-(a * y)) + q * exp (-(b * y))) ≤
      p * exp (-(a * (x + y))) + q * exp (-(b * (x + y))) := by
  have key : 0 ≤ (exp (-(a * x)) - exp (-(b * x))) * (exp (-(a * y)) - exp (-(b * y))) := by
    rcases le_total a b with h | h
    · apply mul_nonneg <;> apply sub_nonneg_of_le <;> apply exp_le_exp.mpr
      · nlinarith [mul_nonneg (sub_nonneg.mpr h) hx]
      · nlinarith [mul_nonneg (sub_nonneg.mpr h) hy]
    · apply mul_nonneg_of_nonpos_of_nonpos <;> apply sub_nonpos_of_le <;> apply exp_le_exp.mpr
      · nlinarith [mul_nonneg (sub_nonneg.mpr h) hx]
      · nlinarith [mul_nonneg (sub_nonneg.mpr h) hy]
  have ea : exp (-(a * (x + y))) = exp (-(a * x)) * exp (-(a * y)) := by
    rw [← exp_add]; congr 1; ring
  have eb : exp (-(b * (x + y))) = exp (-(b * x)) * exp (-(b * y)) := by
    rw [← exp_add]; congr 1; ring
  rw [ea, eb]
  have hq' : q = 1 - p := by linarith
  subst hq'
  nlinarith [mul_nonneg (mul_nonneg hp hq) key]
