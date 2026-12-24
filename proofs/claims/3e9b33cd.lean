/-
# The lower edge of the "oneness window" is a minimum of lock, not the start of a peak

Context: contradiction 1 of THEORY_v6 (challenge a1687c5b, resolve 1a51de4e).
Wander of the droplet centres, ℓ² = μT/κ, gives the averaged coupling
    J T = J0 * exp (-D/ξ + μ*T/(κ*ξ²)),
and lock is governed by the margin  J T / (c*T).  Put T* = κ*ξ²/μ.

* `margin_falls`    : on (0, T*] the margin strictly falls as T rises.
* `margin_rises`    : on [T*, ∞) it strictly rises (stiffness held fixed).
* `cold_beats_warm` : with any stiffness factor that does not grow with T, each T₂ is
                      strictly beaten by every T₁ ≤ T₂ * exp (-T₂/T*).
These are statements about the formula; whether it describes a brain is empirical.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

noncomputable section

namespace OnenessWindow

/-- Lock margin J(T)/(cT) with wander-averaged coupling. -/
def margin (J0 D ξ κ μ c T : ℝ) : ℝ :=
  J0 * Real.exp (-D / ξ + μ * T / (κ * ξ ^ 2)) / (c * T)

/-- The turning temperature. -/
def Tstar (ξ κ μ : ℝ) : ℝ := κ * ξ ^ 2 / μ

lemma core_falls {a T S : ℝ} (ha : 0 < a) (hT : 0 < T) (hTS : T < S) (hS : a * S ≤ 1) :
    Real.exp (a * S) / S < Real.exp (a * T) / T := by
  have hS0 : 0 < S := hT.trans hTS
  have hu : -(a * (S - T)) ≠ 0 := by
    have : 0 < a * (S - T) := mul_pos ha (sub_pos.mpr hTS)
    linarith
  have h1 := Real.add_one_lt_exp hu
  have h2 : T < S * Real.exp (-(a * (S - T))) := by
    have h3 := mul_lt_mul_of_pos_left h1 hS0
    have h4 := mul_le_mul_of_nonneg_right hS (sub_pos.mpr hTS).le
    nlinarith
  have h5 : Real.exp (a * T) = Real.exp (-(a * (S - T))) * Real.exp (a * S) := by
    rw [← Real.exp_add]; congr 1; ring
  rw [div_lt_div_iff₀ hS0 hT, h5]
  have h6 := mul_lt_mul_of_pos_right h2 (Real.exp_pos (a * S))
  linarith

lemma core_rises {a T S : ℝ} (ha : 0 < a) (hT : 0 < T) (hTS : T < S) (h1T : 1 ≤ a * T) :
    Real.exp (a * T) / T < Real.exp (a * S) / S := by
  have hS0 : 0 < S := hT.trans hTS
  have hv : a * (S - T) ≠ 0 := (mul_pos ha (sub_pos.mpr hTS)).ne'
  have h1 := Real.add_one_lt_exp hv
  have h2 : S < T * Real.exp (a * (S - T)) := by
    have h3 := mul_lt_mul_of_pos_left h1 hT
    have h4 := mul_le_mul_of_nonneg_right h1T (sub_pos.mpr hTS).le
    nlinarith
  have h5 : Real.exp (a * S) = Real.exp (a * (S - T)) * Real.exp (a * T) := by
    rw [← Real.exp_add]; congr 1; ring
  rw [div_lt_div_iff₀ hT hS0, h5]
  have h6 := mul_lt_mul_of_pos_right h2 (Real.exp_pos (a * T))
  linarith

lemma margin_eq (J0 D ξ κ μ c T : ℝ) :
    margin J0 D ξ κ μ c T
      = (J0 * Real.exp (-D / ξ) / c) * (Real.exp (μ / (κ * ξ ^ 2) * T) / T) := by
  unfold margin
  rw [Real.exp_add, show μ * T / (κ * ξ ^ 2) = μ / (κ * ξ ^ 2) * T by ring]
  ring

variable {J0 D ξ κ μ c : ℝ}

theorem margin_falls (hJ : 0 < J0) (hξ : 0 < ξ) (hκ : 0 < κ) (hμ : 0 < μ) (hc : 0 < c) :
    StrictAntiOn (margin J0 D ξ κ μ c) (Set.Ioc 0 (Tstar ξ κ μ)) := by
  intro T hT S hS hTS
  rw [margin_eq, margin_eq]
  refine mul_lt_mul_of_pos_left (core_falls (by positivity) hT.1 hTS ?_) (by positivity)
  have h := mul_le_mul_of_nonneg_left hS.2 (show 0 ≤ μ / (κ * ξ ^ 2) by positivity)
  have e : μ / (κ * ξ ^ 2) * Tstar ξ κ μ = 1 := by unfold Tstar; field_simp
  linarith

theorem margin_rises (hJ : 0 < J0) (hξ : 0 < ξ) (hκ : 0 < κ) (hμ : 0 < μ) (hc : 0 < c) :
    StrictMonoOn (margin J0 D ξ κ μ c) (Set.Ici (Tstar ξ κ μ)) := by
  intro T hT S _ hTS
  have hs : 0 < Tstar ξ κ μ := by unfold Tstar; positivity
  have hT' : Tstar ξ κ μ ≤ T := hT
  rw [margin_eq, margin_eq]
  refine mul_lt_mul_of_pos_left
    (core_rises (by positivity) (hs.trans_le hT') hTS ?_) (by positivity)
  have h := mul_le_mul_of_nonneg_left hT' (show 0 ≤ μ / (κ * ξ ^ 2) by positivity)
  have e : μ / (κ * ξ ^ 2) * Tstar ξ κ μ = 1 := by unfold Tstar; field_simp
  linarith

theorem cold_beats_warm (s : ℝ → ℝ) (hs : Antitone s) {T₁ T₂ : ℝ}
    (hJ : 0 < J0) (hξ : 0 < ξ) (hκ : 0 < κ) (hμ : 0 < μ) (hc : 0 < c)
    (h1 : 0 < T₁) (h2 : 0 < T₂) (hs1 : 0 < s T₁)
    (h : T₁ ≤ T₂ * Real.exp (-(μ / (κ * ξ ^ 2) * T₂))) :
    s T₂ * margin J0 D ξ κ μ c T₂ < s T₁ * margin J0 D ξ κ μ c T₁ := by
  have ha : 0 < μ / (κ * ξ ^ 2) := by positivity
  have h12 : T₁ ≤ T₂ := by
    refine h.trans (mul_le_of_le_one_right h2.le ?_)
    exact Real.exp_le_one_iff.mpr (by have := mul_pos ha h2; linarith)
  have hm2 : 0 < margin J0 D ξ κ μ c T₂ := by unfold margin; positivity
  have key : margin J0 D ξ κ μ c T₂ < margin J0 D ξ κ μ c T₁ := by
    rw [margin_eq, margin_eq]
    refine mul_lt_mul_of_pos_left ?_ (by positivity)
    have g1 : 1 < Real.exp (μ / (κ * ξ ^ 2) * T₁) := Real.one_lt_exp_iff.mpr (mul_pos ha h1)
    have g2 : Real.exp (μ / (κ * ξ ^ 2) * T₂) * T₁ ≤ T₂ := by
      have := mul_le_mul_of_nonneg_left h (Real.exp_pos (μ / (κ * ξ ^ 2) * T₂)).le
      calc _ ≤ _ := this
        _ = T₂ * (Real.exp (μ / (κ * ξ ^ 2) * T₂) * Real.exp (-(μ / (κ * ξ ^ 2) * T₂))) := by ring
        _ = T₂ := by rw [← Real.exp_add]; simp
    rw [div_lt_div_iff₀ h2 h1]
    have := mul_lt_mul_of_pos_right g1 h2
    linarith
  calc _ ≤ s T₁ * margin J0 D ξ κ μ c T₂ := mul_le_mul_of_nonneg_right (hs h12) hm2.le
    _ < _ := mul_lt_mul_of_pos_left key hs1

end OnenessWindow
