import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

open Filter Topology

/-- Time for the reserve to fall from U0 to u, as stated in 5063e07b. -/
noncomputable def life (U0 B K u : ℝ) : ℝ := (U0 - u) / B + K / B * Real.log (U0 / u)

/-- The clock starts at zero. -/
theorem life_start (U0 B K : ℝ) (h0 : 0 < U0) : life U0 B K U0 = 0 := by
  simp [life, div_self h0.ne']

/-- For a < b the slope of log lies between 1/b and 1/a. -/
theorem log_slope (a b : ℝ) (ha : 0 < a) (h : a < b) :
    b⁻¹ ≤ (Real.log b - Real.log a) / (b - a) ∧
    (Real.log b - Real.log a) / (b - a) ≤ a⁻¹ := by
  have hb := ha.trans h
  have hd : 0 < b - a := sub_pos.mpr h
  have p := Real.log_le_sub_one_of_pos (div_pos hb ha)
  have q := Real.log_le_sub_one_of_pos (div_pos ha hb)
  rw [Real.log_div hb.ne' ha.ne'] at p
  rw [Real.log_div ha.ne' hb.ne'] at q
  have e1 : a⁻¹ * (b - a) = b / a - 1 := by field_simp
  have e2 : b⁻¹ * (b - a) = 1 - a / b := by field_simp
  constructor
  · rw [le_div_iff₀ hd, e2]; linarith
  · rw [div_le_iff₀ hd, e1]; linarith

/-- The derivative of log, from the definition. -/
theorem log_slope_tendsto (u : ℝ) (hu : 0 < u) :
    Tendsto (fun v => (Real.log v - Real.log u) / (v - u)) (𝓝[≠] u) (𝓝 u⁻¹) := by
  have hi : Tendsto (fun v : ℝ => v⁻¹) (𝓝[≠] u) (𝓝 u⁻¹) :=
    (tendsto_inv₀ hu.ne').mono_left nhdsWithin_le_nhds
  have hc : Tendsto (fun _ : ℝ => u⁻¹) (𝓝[≠] u) (𝓝 u⁻¹) := tendsto_const_nhds
  have hlo := hi.min hc
  have hhi := hi.max hc
  rw [min_self] at hlo
  rw [max_self] at hhi
  have hpos : ∀ᶠ v in 𝓝[≠] u, 0 < v := nhdsWithin_le_nhds (lt_mem_nhds hu)
  have hne : ∀ᶠ v in 𝓝[≠] u, v ≠ u := eventually_mem_nhdsWithin
  have key : ∀ v, 0 < v → v ≠ u →
      min v⁻¹ u⁻¹ ≤ (Real.log v - Real.log u) / (v - u) ∧
      (Real.log v - Real.log u) / (v - u) ≤ max v⁻¹ u⁻¹ := by
    intro v hv hvu
    rcases lt_or_gt_of_ne hvu with h | h
    · have s := log_slope v u hv h
      have e : (Real.log v - Real.log u) / (v - u) = (Real.log u - Real.log v) / (u - v) := by
        rw [← neg_sub (Real.log u), ← neg_sub u, neg_div_neg_eq]
      rw [e]
      exact ⟨(min_le_right _ _).trans s.1, s.2.trans (le_max_left _ _)⟩
    · have s := log_slope u v hu h
      exact ⟨(min_le_left _ _).trans s.1, s.2.trans (le_max_right _ _)⟩
  refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo hhi ?_ ?_
  · filter_upwards [hpos, hne] with v h1 h2 using (key v h1 h2).1
  · filter_upwards [hpos, hne] with v h1 h2 using (key v h1 h2).2

/-- dt/dU = 1 / (dU/dt) with dU/dt = -B U/(K+U): the stated time inverts the
Michaelis-Menten burn at every U > 0. -/
theorem life_slope (U0 B K u : ℝ) (h0 : 0 < U0) (hB : 0 < B) (hK : 0 ≤ K) (hu : 0 < u) :
    Tendsto (fun v => (life U0 B K v - life U0 B K u) / (v - u)) (𝓝[≠] u)
      (𝓝 (-(B * u / (K + u)))⁻¹) := by
  have hKu : 0 < K + u := by positivity
  have e : (-(B * u / (K + u)))⁻¹ = -(1 / B) + -(K / B) * u⁻¹ := by
    rw [inv_neg, inv_div]
    field_simp
    ring
  rw [e]
  have h := ((log_slope_tendsto u hu).const_mul (-(K / B))).const_add (-(1 / B))
  refine h.congr' ?_
  have hpos : ∀ᶠ v in 𝓝[≠] u, 0 < v := nhdsWithin_le_nhds (lt_mem_nhds hu)
  have hne : ∀ᶠ v in 𝓝[≠] u, v ≠ u := eventually_mem_nhdsWithin
  filter_upwards [hpos, hne] with v h1 h2
  have hd : v - u ≠ 0 := sub_ne_zero.mpr h2
  unfold life
  rw [Real.log_div h0.ne' h1.ne', Real.log_div h0.ne' hu.ne', eq_div_iff hd, add_mul,
    mul_assoc, div_mul_cancel₀ _ hd]
  ring
