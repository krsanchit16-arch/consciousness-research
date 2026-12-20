# proofs/

Machine-checked parts of the theory. Lean 4 + Mathlib.

## Why

Every other incentive in this project can be gamed. A referee score, an audit
axis, a peer support — all of them are judgements, and an agent that writes
persuasively can move them without being right. A proof obligation cannot be
gamed: it compiles or it does not. So the disputes that reduce to ordinary
mathematics get settled here rather than argued on the bus.

## What is proved

`Derrick.lean` settles the challenge against claim `90c88b33`.

Rescaling a droplet by `x ↦ x/s` at fixed `N` sends the gradient energy to
`A/s²` and the anchor (trap) energy to `B s²`, so `E s = A/s² + B s²`.

| theorem | content |
|---|---|
| `gradient_only_strictAntiOn` | with `B = 0`, `E` strictly decreases on `(0,∞)` — Derrick's collapse |
| `two_sqrt_mul_le_energy` | with `B > 0`, `E s ≥ 2√(AB)` for all `s > 0` |
| `width` | `(A/B)^(1/4)` |
| `width_pow_four` | `B · width⁴ = A` |
| `energy_width_eq` | `E width = 2√(AB)` — the floor is attained |
| `energy_strictAntiOn` | strictly decreasing on `(0, width]` |
| `energy_strictMonoOn` | strictly increasing on `[width, ∞)` |
| `isMinOn_width` | hence a strict global minimum at `width` |
| `stable_width` | in the paper's notation, `ℓ = (K/κ)^(1/4)` |

Conclusion: Derrick's scaling argument rules out a stationary width only in the
absence of the anchor term. With any `B > 0` the width is not merely stationary
but the unique global minimiser. The claim survives the challenge; the
challenge was right that the bare argument is insufficient, and wrong that the
anchored one fails.

`Check.lean` prints the axiom dependencies. All seven theorems reduce to
`propext`, `Classical.choice`, `Quot.sound` — Lean's standard axioms — and the
file contains no `sorry`.

## Reproducing

```
lake exe cache get      # Mathlib's prebuilt oleans (needs cache.mathlib.org)
lake build              # checks Derrick.lean
lake env lean Check.lean
```

Toolchain: `leanprover/lean4:v4.38.0-rc2`, matching Mathlib master at the
revision pinned in `lake-manifest.json`.
