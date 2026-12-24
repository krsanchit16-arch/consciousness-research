import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

variable {ι : Type*} [Fintype ι]

/-- Product weighted by the equilibrium weights w of the hidden states outside the marked state. -/
def ip (w x y : ι → ℝ) : ℝ := ∑ i, w i * (x i * y i)

/-- One step among the outside states: P i j is the chance of i -> j. -/
def op (P : ι → ι → ℝ) (x : ι → ℝ) (i : ι) : ℝ := ∑ j, P i j * x j

/-- Rate of gaps lasting n+1 epochs. h i is the chance of stepping from i back into the marked
state; by detailed balance (see `entry`) w i * h i is also the rate of entering the gap at i. -/
def gapRate (w : ι → ℝ) (P : ι → ι → ℝ) (h : ι → ℝ) (n : ℕ) : ℝ := ip w h ((op P)^[n] h)

omit [Fintype ι] in
theorem entry {ρ : Type*} [Fintype ρ] (v : ρ → ℝ) (w : ι → ℝ) (A : ρ → ι → ℝ) (B : ι → ρ → ℝ)
    (bal : ∀ r i, v r * A r i = w i * B i r) (i : ι) :
    ∑ r, v r * A r i = w i * ∑ r, B i r := by
  rw [Finset.mul_sum]
  exact Finset.sum_congr rfl fun r _ => bal r i

theorem ip_op (w : ι → ℝ) (P : ι → ι → ℝ) (bal : ∀ i j, w i * P i j = w j * P j i)
    (x y : ι → ℝ) : ip w x (op P y) = ip w (op P x) y := by
  have l : ip w x (op P y) = ∑ i, ∑ j, (w i * P i j) * (x i * y j) := by
    unfold ip op
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum, Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  have r : ip w (op P x) y = ∑ i, ∑ j, (w i * P i j) * (x j * y i) := by
    unfold ip op
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.sum_mul, Finset.mul_sum]
    exact Finset.sum_congr rfl fun j _ => by ring
  rw [l, r, Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
  rw [bal j i]

theorem contract (w : ι → ℝ) (P : ι → ι → ℝ) (hw : ∀ i, 0 ≤ w i) (hP : ∀ i j, 0 ≤ P i j)
    (hs : ∀ i, ∑ j, P i j ≤ 1) (bal : ∀ i j, w i * P i j = w j * P j i) (x : ι → ℝ) :
    ip w (op P x) (op P x) ≤ ip w x x := by
  have jensen : ∀ i, op P x i * op P x i ≤ ∑ j, P i j * (x j * x j) := by
    intro i
    have hn : 0 ≤ ∑ j, P i j * (x j * x j) :=
      Finset.sum_nonneg fun j _ => mul_nonneg (hP i j) (mul_self_nonneg _)
    have c : (∑ j, P i j * x j) ^ 2 ≤ (∑ j, P i j) * ∑ j, P i j * (x j * x j) :=
      Finset.sum_sq_le_sum_mul_sum_of_sq_le_mul Finset.univ (fun j _ => hP i j)
        (fun j _ => mul_nonneg (hP i j) (mul_self_nonneg _))
        (fun j _ => le_of_eq (by ring))
    have d := mul_le_mul_of_nonneg_right (hs i) hn
    rw [one_mul] at d
    calc op P x i * op P x i = (∑ j, P i j * x j) ^ 2 := by unfold op; ring
      _ ≤ _ := c.trans d
  calc ip w (op P x) (op P x) ≤ ∑ i, w i * ∑ j, P i j * (x j * x j) :=
        Finset.sum_le_sum fun i _ => mul_le_mul_of_nonneg_left (jensen i) (hw i)
    _ = ∑ i, ∑ j, (w i * P i j) * (x j * x j) := by
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [Finset.mul_sum]
        exact Finset.sum_congr rfl fun j _ => by ring
    _ = ∑ j, w j * (x j * x j) * ∑ i, P j i := by
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [Finset.mul_sum]
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [bal i j]; ring
    _ ≤ ip w x x := by
        refine Finset.sum_le_sum fun j _ => ?_
        have := mul_le_mul_of_nonneg_left (hs j) (mul_nonneg (hw j) (mul_self_nonneg (x j)))
        rwa [mul_one] at this

theorem ip_iter (w : ι → ℝ) (P : ι → ι → ℝ) (bal : ∀ i j, w i * P i j = w j * P j i)
    (m : ℕ) (x y : ι → ℝ) : ip w x ((op P)^[m] y) = ip w ((op P)^[m] x) y := by
  induction m generalizing x with
  | zero => rfl
  | succ m ih =>
    rw [Function.iterate_succ_apply', ip_op w P bal, ih, ← Function.iterate_succ_apply]

/-- At equilibrium a gap of 2m+1 epochs is at least as common as any longer gap. -/
theorem no_favoured_gap (w : ι → ℝ) (P : ι → ι → ℝ) (h : ι → ℝ) (hw : ∀ i, 0 ≤ w i)
    (hP : ∀ i j, 0 ≤ P i j) (hs : ∀ i, ∑ j, P i j ≤ 1)
    (bal : ∀ i j, w i * P i j = w j * P j i) (m k : ℕ) :
    gapRate w P h (2 * m + k) ≤ gapRate w P h (2 * m) := by
  let q : ℕ → ℝ := fun n => ip w ((op P)^[n] h) ((op P)^[n] h)
  have step : ∀ n, q (n + 1) ≤ q n := by
    intro n
    show ip w ((op P)^[n + 1] h) ((op P)^[n + 1] h) ≤ _
    rw [Function.iterate_succ_apply']
    exact contract w P hw hP hs bal _
  have anti : ∀ n j, q (n + j) ≤ q n := by
    intro n j
    induction j with
    | zero => exact le_refl _
    | succ j ih => exact (step (n + j)).trans ih
  have even : ∀ n, gapRate w P h (2 * n) = q n := by
    intro n
    show ip w h ((op P)^[2 * n] h) = ip w ((op P)^[n] h) ((op P)^[n] h)
    rw [two_mul, Function.iterate_add_apply, ip_iter w P bal]
  have odd : ∀ n, gapRate w P h (2 * n + 1) ≤ q n := by
    intro n
    have e : gapRate w P h (2 * n + 1) = ip w ((op P)^[n] h) (op P ((op P)^[n] h)) := by
      show ip w h ((op P)^[2 * n + 1] h) = _
      rw [show 2 * n + 1 = n + (n + 1) by ring, Function.iterate_add_apply, ip_iter w P bal,
        Function.iterate_succ_apply']
    rw [e]
    have s := contract w P hw hP hs bal ((op P)^[n] h)
    have am : 2 * ip w ((op P)^[n] h) (op P ((op P)^[n] h)) ≤
        q n + ip w (op P ((op P)^[n] h)) (op P ((op P)^[n] h)) := by
      show 2 * ip w ((op P)^[n] h) (op P ((op P)^[n] h)) ≤
        ip w ((op P)^[n] h) ((op P)^[n] h) + ip w (op P ((op P)^[n] h)) (op P ((op P)^[n] h))
      unfold ip
      rw [Finset.mul_sum, ← Finset.sum_add_distrib]
      refine Finset.sum_le_sum fun i _ => ?_
      have z := mul_nonneg (hw i)
        (mul_self_nonneg (((op P)^[n] h) i - op P ((op P)^[n] h) i))
      linarith
    have s' : ip w (op P ((op P)^[n] h)) (op P ((op P)^[n] h)) ≤ q n := s
    linarith
  rw [even m]
  rcases Nat.even_or_odd' k with ⟨j, rfl | rfl⟩
  · rw [← mul_add, even]
    exact anti m j
  · rw [← add_assoc, ← mul_add]
    exact (odd (m + j)).trans (anti m j)
