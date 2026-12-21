import Mathlib

/-- c711f719: with N_c(λ) = C/λ² and λ_eff = λ - s (s = βατ_m > 0, λ < 0),
the precarious window N_c(λ_eff) < N < N_c(λ) is non-empty: N_c(λ_eff) < N_c(λ). -/
theorem precarious_window_nonempty (C lam s : ℝ) (hC : 0 < C) (hl : lam < 0) (hs : 0 < s) :
    C / (lam - s) ^ 2 < C / lam ^ 2 := by
  have h1 : 0 < lam ^ 2 := by positivity
  have h2 : lam ^ 2 < (lam - s) ^ 2 := by nlinarith
  exact div_lt_div_of_pos_left hC h1 h2
