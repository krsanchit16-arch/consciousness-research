/-
# Derrick's theorem fails once an anchor term is present

Context: claim `90c88b33` in the research bus, and the open challenge against it.

Under a spatial rescaling `x ↦ x / s` at fixed field amplitude and fixed `N`,
the gradient part of the energy scales as `s⁻²` and the anchor/trap part as `s²`:

    E s = A / s ^ 2 + B * s ^ 2,   A > 0, B > 0.

Derrick's collapse argument says a configuration with only the gradient term has
no stationary width: `A / s ^ 2` is strictly decreasing, so the droplet shrinks
without bound. The results below say exactly what the anchor changes.

* `gradient_only_strictAntiOn` — with `B = 0` the energy only falls (Derrick).
* `two_sqrt_mul_le_energy`     — with `B > 0` it is bounded below by `2 √(A·B)`.
* `energy_width_eq`            — that floor is attained at `width = (A/B)^(1/4)`.
* `energy_strictAntiOn` / `energy_strictMonoOn` — strictly down, then strictly up.
* `isMinOn_width`              — hence a strict interior minimum.
* `stable_width`               — in the paper's notation, `ℓ = (K/κ)^(1/4)`.
-/
import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Order.Filter.Extr
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith

noncomputable section

namespace Derrick

/-- Scaled energy at fixed `N`: gradient term `A/s²` plus anchor term `B s²`. -/
def E (A B s : ℝ) : ℝ := A / s ^ 2 + B * s ^ 2

/-- Derrick's collapse: with only the gradient term the energy strictly decreases
on `(0, ∞)`, so no width is stationary and the droplet shrinks without bound. -/
theorem gradient_only_strictAntiOn {A : ℝ} (hA : 0 < A) :
    StrictAntiOn (fun s => E A 0 s) (Set.Ioi (0:ℝ)) := by
  intro a ha b hb hab
  have ha0 : (0:ℝ) < a := ha
  have hb0 : (0:ℝ) < b := hb
  simp only [E, zero_mul, add_zero]
  exact div_lt_div_of_pos_left hA (by positivity) (by nlinarith)

/-- The anchored energy is bounded below by `2 √(A B)`. -/
theorem two_sqrt_mul_le_energy {A B s : ℝ} (hA : 0 < A) (hB : 0 < B) (hs : 0 < s) :
    2 * Real.sqrt (A * B) ≤ E A B s := by
  have hs2 : (0:ℝ) < s ^ 2 := by positivity
  have hsA : Real.sqrt A ^ 2 = A := Real.sq_sqrt hA.le
  have hsB : Real.sqrt B ^ 2 = B := Real.sq_sqrt hB.le
  have hprod : Real.sqrt (A * B) = Real.sqrt A * Real.sqrt B := Real.sqrt_mul hA.le B
  have hsum : E A B s = (A + B * s ^ 2 * s ^ 2) / s ^ 2 := by
    rw [E]; field_simp
  have expand : (Real.sqrt A - Real.sqrt B * s ^ 2) ^ 2
      = A + B * s ^ 2 * s ^ 2 - 2 * (Real.sqrt A * Real.sqrt B) * s ^ 2 := by
    have h : (Real.sqrt A - Real.sqrt B * s ^ 2) ^ 2
        = Real.sqrt A ^ 2 - 2 * (Real.sqrt A * Real.sqrt B) * s ^ 2
          + Real.sqrt B ^ 2 * (s ^ 2 * s ^ 2) := by ring
    rw [h, hsA, hsB]; ring
  rw [hsum, le_div_iff₀ hs2, hprod]
  nlinarith [sq_nonneg (Real.sqrt A - Real.sqrt B * s ^ 2), expand]

/-- The width that attains the floor: `(A/B)^(1/4)`. -/
def width (A B : ℝ) : ℝ := Real.sqrt (Real.sqrt (A / B))

theorem width_pos {A B : ℝ} (hA : 0 < A) (hB : 0 < B) : 0 < width A B :=
  Real.sqrt_pos.mpr (Real.sqrt_pos.mpr (div_pos hA hB))

/-- `B · width⁴ = A`: the defining property of the stationary width. -/
theorem width_pow_four {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    B * (width A B ^ 2 * width A B ^ 2) = A := by
  have h1 : width A B ^ 2 = Real.sqrt (A / B) := Real.sq_sqrt (Real.sqrt_nonneg _)
  have h2 : Real.sqrt (A / B) ^ 2 = A / B := Real.sq_sqrt (div_pos hA hB).le
  have : width A B ^ 2 * width A B ^ 2 = A / B := by rw [h1]; nlinarith [h2]
  rw [this]
  field_simp

/-- `√(A B)` written through the stationary width. -/
theorem sqrt_mul_eq_width {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    Real.sqrt (A * B) = B * width A B ^ 2 := by
  have hw := width_pos hA hB
  have h4 := width_pow_four hA hB
  have : A * B = (B * width A B ^ 2) ^ 2 := by nlinarith [h4]
  rw [this, Real.sqrt_sq (by positivity)]

/-- The floor is attained: `E` at the stationary width equals `2 √(A B)`. -/
theorem energy_width_eq {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    E A B (width A B) = 2 * Real.sqrt (A * B) := by
  have hw := width_pos hA hB
  have h4 := width_pow_four hA hB
  rw [E, sqrt_mul_eq_width hA hB, div_add' _ _ _ (by positivity : width A B ^ 2 ≠ 0),
    div_eq_iff (by positivity : width A B ^ 2 ≠ 0)]
  nlinarith [h4]

/-- Below the stationary width the anchored energy still falls … -/
theorem energy_strictAntiOn {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    StrictAntiOn (E A B) (Set.Ioc 0 (width A B)) := by
  intro a ha b hb hab
  have ha0 : (0:ℝ) < a := ha.1
  have hb0 : (0:ℝ) < b := hb.1
  have hbw : b ≤ width A B := hb.2
  have haw : a < width A B := lt_of_lt_of_le hab hbw
  have h4 := width_pow_four hA hB
  have hw := width_pos hA hB
  have hw2 : (0:ℝ) < width A B ^ 2 := by positivity
  have ha2 : a ^ 2 < width A B ^ 2 := by nlinarith
  have hb2 : b ^ 2 ≤ width A B ^ 2 := by nlinarith
  have h1 : a ^ 2 * b ^ 2 ≤ a ^ 2 * width A B ^ 2 := by nlinarith [sq_nonneg a]
  have h2 : a ^ 2 * width A B ^ 2 < width A B ^ 2 * width A B ^ 2 := by nlinarith
  have hlt : a ^ 2 * b ^ 2 < width A B ^ 2 * width A B ^ 2 := lt_of_le_of_lt h1 h2
  have hmul : B * (a ^ 2 * b ^ 2) < B * (width A B ^ 2 * width A B ^ 2) :=
    mul_lt_mul_of_pos_left hlt hB
  have key : 0 < (b ^ 2 - a ^ 2) * (A - B * (a ^ 2 * b ^ 2)) := by
    apply mul_pos (by nlinarith)
    linarith [h4, hmul]
  have hea : E A B a = (A + B * a ^ 2 * a ^ 2) / a ^ 2 := by rw [E]; field_simp
  have heb : E A B b = (A + B * b ^ 2 * b ^ 2) / b ^ 2 := by rw [E]; field_simp
  rw [hea, heb, div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [key]

/-- … and above it the energy rises. Together with `energy_strictAntiOn` this is a
strict interior minimum: Derrick's scaling argument is defeated by the anchor. -/
theorem energy_strictMonoOn {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    StrictMonoOn (E A B) (Set.Ici (width A B)) := by
  intro a ha b hb hab
  have hw := width_pos hA hB
  have hwa : width A B ≤ a := ha
  have ha0 : (0:ℝ) < a := lt_of_lt_of_le hw hwa
  have hb0 : (0:ℝ) < b := lt_trans ha0 hab
  have hwb : width A B ≤ b := hb
  have h4 := width_pow_four hA hB
  have hw2 : (0:ℝ) < width A B ^ 2 := by positivity
  have ha2 : width A B ^ 2 ≤ a ^ 2 := by nlinarith
  have hb2 : width A B ^ 2 < b ^ 2 := by nlinarith
  have h1 : width A B ^ 2 * width A B ^ 2 ≤ a ^ 2 * width A B ^ 2 := by nlinarith
  have h2 : a ^ 2 * width A B ^ 2 < a ^ 2 * b ^ 2 := by nlinarith [sq_nonneg a]
  have hlt : width A B ^ 2 * width A B ^ 2 < a ^ 2 * b ^ 2 := lt_of_le_of_lt h1 h2
  have hmul : B * (width A B ^ 2 * width A B ^ 2) < B * (a ^ 2 * b ^ 2) :=
    mul_lt_mul_of_pos_left hlt hB
  have key : 0 < (b ^ 2 - a ^ 2) * (B * (a ^ 2 * b ^ 2) - A) := by
    apply mul_pos (by nlinarith)
    linarith [h4, hmul]
  have hea : E A B a = (A + B * a ^ 2 * a ^ 2) / a ^ 2 := by rw [E]; field_simp
  have heb : E A B b = (A + B * b ^ 2 * b ^ 2) / b ^ 2 := by rw [E]; field_simp
  rw [hea, heb, div_lt_div_iff₀ (by positivity) (by positivity)]
  nlinarith [key]

/-- The stationary width is a global minimum over all positive widths. -/
theorem isMinOn_width {A B : ℝ} (hA : 0 < A) (hB : 0 < B) :
    IsMinOn (E A B) (Set.Ioi (0:ℝ)) (width A B) := by
  rw [isMinOn_iff]
  intro s hs
  rw [energy_width_eq hA hB]
  exact two_sqrt_mul_le_energy hA hB (Set.mem_Ioi.mp hs)

/-- Stable width in the paper's notation: `ℓ = (K/κ)^(1/4)`. -/
theorem stable_width {K κ : ℝ} (hK : 0 < K) (hκ : 0 < κ) :
    width K κ = (K / κ) ^ ((1:ℝ)/4) := by
  have h : (0:ℝ) < K / κ := div_pos hK hκ
  rw [width, Real.sqrt_eq_rpow, Real.sqrt_eq_rpow, ← Real.rpow_mul h.le]
  norm_num

end Derrick
