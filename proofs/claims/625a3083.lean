import Mathlib.Analysis.SpecialFunctions.Pow.Real

/-! Claim 625a3083: detailed balance survives lumping hidden states into groups.
`w i` is the stationary weight, `P i j` the one-step transition probability. -/

/-- Net current between two groups of hidden states vanishes. -/
theorem lumped_flow_symmetric {ι : Type*} (w : ι → ℝ) (P : ι → ι → ℝ)
    (db : ∀ i j, w i * P i j = w j * P j i) (A B : Finset ι) :
    ∑ i ∈ A, ∑ j ∈ B, w i * P i j = ∑ j ∈ B, ∑ i ∈ A, w j * P j i := by
  rw [Finset.sum_comm]
  exact Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun i _ => db i j

/-- A visit A → B → C is exactly as likely as C → B → A. -/
theorem lumped_path_symmetric {ι : Type*} (w : ι → ℝ) (P : ι → ι → ℝ)
    (db : ∀ i j, w i * P i j = w j * P j i) (A B C : Finset ι) :
    ∑ a ∈ A, ∑ b ∈ B, ∑ c ∈ C, w a * P a b * P b c
      = ∑ c ∈ C, ∑ b ∈ B, ∑ a ∈ A, w c * P c b * P b a := by
  have key : ∀ a b c, w a * P a b * P b c = w c * P c b * P b a := by
    intro a b c
    calc w a * P a b * P b c = (w b * P b c) * P b a := by rw [db a b]; ring
      _ = w c * P c b * P b a := by rw [db b c]
  calc ∑ a ∈ A, ∑ b ∈ B, ∑ c ∈ C, w a * P a b * P b c
      = ∑ b ∈ B, ∑ a ∈ A, ∑ c ∈ C, w a * P a b * P b c := Finset.sum_comm
    _ = ∑ b ∈ B, ∑ c ∈ C, ∑ a ∈ A, w a * P a b * P b c :=
        Finset.sum_congr rfl fun b _ => Finset.sum_comm
    _ = ∑ c ∈ C, ∑ b ∈ B, ∑ a ∈ A, w a * P a b * P b c := Finset.sum_comm
    _ = ∑ c ∈ C, ∑ b ∈ B, ∑ a ∈ A, w c * P c b * P b a :=
        Finset.sum_congr rfl fun c _ => Finset.sum_congr rfl fun b _ =>
          Finset.sum_congr rfl fun a _ => key a b c
