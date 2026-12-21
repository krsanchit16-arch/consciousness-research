import Mathlib.Analysis.SpecialFunctions.Pow.Real
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

/-! Thermal droplet in d = n+2 space dims: ΔF(r) = σ·S_d·r^(d-1) − ε·V_d·r^d, S_d = d·V_d, V_d = c.
Its derivative (power rule) is ΔF'(r) = σ d c (d−1) r^(d−2) − ε c d r^(d−1)
                                       = c d r^(d−2) ((d−1)σ − ε r),
so the barrier top (critical radius) is r_c = (d−1)σ/ε, and ΔF = 0 at r = dσ/ε.
For d = 3: thermal r_c = 2σ/ε; 3σ/ε is only the zero of ΔF (equal to Coleman's O(4) bounce radius). -/

/-- factorisation of ΔF'(r) -/
theorem dF_factor (n : ℕ) (σ ε c r : ℝ) :
    σ * (((n:ℝ) + 2) * c) * (((n:ℝ) + 1) * r ^ n) - ε * c * (((n:ℝ) + 2) * r ^ (n + 1))
      = c * ((n:ℝ) + 2) * r ^ n * (((n:ℝ) + 1) * σ - ε * r) := by
  rw [pow_succ]; ring

/-- ΔF' vanishes at r_c = (d−1)σ/ε -/
theorem crit_radius (n : ℕ) (σ ε c : ℝ) (hε : ε ≠ 0) :
    (((n:ℝ) + 1) * σ - ε * (((n:ℝ) + 1) * σ / ε)) = 0 := by
  field_simp; ring

/-- ΔF vanishes at r = dσ/ε -/
theorem zero_radius (n : ℕ) (σ ε c : ℝ) (hε : ε ≠ 0) :
    σ * (((n:ℝ) + 2) * c) * (((n:ℝ) + 2) * σ / ε) ^ (n + 1)
      - ε * c * (((n:ℝ) + 2) * σ / ε) ^ (n + 2) = 0 := by
  rw [pow_succ _ (n + 1)]
  field_simp
  ring
