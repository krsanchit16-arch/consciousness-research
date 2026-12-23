import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.Calculus.MeanValue
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

/-- 5063e07b: if a reserve U stays positive on [0,T] and burns at the Michaelis-Menten
rate dU/dt = -B U/(Km+U) there, the elapsed time satisfies
T = (U 0 - U T)/B + (Km/B) ln(U 0 / U T). -/
theorem mm_lifetime (U : ℝ → ℝ) (B Km T : ℝ) (hB : 0 < B) (hK : 0 ≤ Km) (hT : 0 ≤ T)
    (hpos : ∀ t ∈ Set.Icc 0 T, 0 < U t)
    (hode : ∀ t ∈ Set.Icc 0 T, HasDerivAt U (-(B * U t / (Km + U t))) t) :
    T = (U 0 - U T) / B + Km / B * Real.log (U 0 / U T) := by
  have hH : ∀ t ∈ Set.Icc 0 T,
      HasDerivAt (fun s => U s + Km * Real.log (U s) + B * s) 0 t := by
    intro t ht
    have hp := hpos t ht
    have hU : U t ≠ 0 := hp.ne'
    have hS : Km + U t ≠ 0 := by positivity
    have h : HasDerivAt (fun s => U s + Km * Real.log (U s) + B * s)
        (-(B * U t / (Km + U t)) + Km * (-(B * U t / (Km + U t)) / U t) + B * 1) t :=
      ((hode t ht).add (((hode t ht).log hU).const_mul Km)).add
        ((hasDerivAt_id t).const_mul B)
    have e : -(B * U t / (Km + U t)) + Km * (-(B * U t / (Km + U t)) / U t) + B * 1 = 0 := by
      field_simp <;> ring
    rw [e] at h
    exact h
  have h0 : (0 : ℝ) ∈ Set.Icc 0 T := ⟨le_refl 0, hT⟩
  have h1 : T ∈ Set.Icc 0 T := ⟨hT, le_refl T⟩
  have hc := constant_of_has_deriv_right_zero
    (fun t ht => (hH t ht).continuousAt.continuousWithinAt)
    (fun t ht => (hH t (Set.Ico_subset_Icc_self ht)).hasDerivWithinAt) T h1
  simp only [mul_zero, add_zero] at hc
  have hBT : B * T = (U 0 - U T) + Km * (Real.log (U 0) - Real.log (U T)) := by linarith
  rw [Real.log_div (hpos 0 h0).ne' (hpos T h1).ne']
  calc T = (B * T) / B := by field_simp
    _ = _ := by rw [hBT]; ring
