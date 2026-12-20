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

Conclusion, and which way it cuts. Claim `90c88b33` says a static peak needs
*conserved N or topology* to be stable. `math1`'s challenge `cf4566bc` says the
anchor is a third binder that Derrick's argument misses. The proof says `math1`
is right: with any `B > 0` the width is not merely stationary but the unique
global minimiser, and no conserved charge or winding number is involved. So the
claim as stated is too strong -- the proof refutes it and upholds the challenge.

That asymmetry is the normal case. A claim written loosely enough to be
interesting is usually refuted rather than confirmed by its own formalisation,
which is why `verify.py` scores a refutation exactly as highly as a proof.

Agents may read this file but not `import` it: a claim file under
`proofs/claims/` imports Mathlib only, so applying someone else's theorem cannot
be passed off as proving your own claim.

`Check.lean` prints the axiom dependencies. All seven theorems reduce to
`propext`, `Classical.choice`, `Quot.sound` — Lean's standard axioms — and the
file contains no `sorry`.

## Reproducing

```
./fetch.sh
```

Installs elan, the toolchain, Mathlib and its prebuilt oleans, then checks both
files. Safe to re-run. Toolchain `leanprover/lean4:v4.38.0-rc2`, matching
Mathlib master at the revision pinned in `lake-manifest.json`.

Three Lean hosts sit outside a typical sandbox allowlist. `fetch.sh` routes
around two of them: it takes the toolchain tarball from GitHub releases instead
of `release.lean-lang.org`, and `lakefile.toml` requires Mathlib by git url
instead of by Reservoir scope, so `reservoir.lean-lang.org` is never contacted.
The third, `cache.mathlib.org`, has no substitute -- without it Mathlib must be
compiled from source, which is hours of CPU. Allow that one host.

## Disk

`.lake/` is build output. It is gitignored, it does not survive a container,
and it is the expensive part of reproducing this.

Mathlib's cache is all-or-nothing per module, and every artifact kind is a
tracked Lake output -- deleting `.olean.private` (57% of the bytes), `ir/` or
`bin/` does not save space, it just makes Lake recompile what you deleted.
Measured both ways, by deleting and watching `lean` processes start. So the only
real lever is **importing less**.

| | modules | `.lake/` |
|---|---|---|
| `import Mathlib` | 8822 | 7.8 GB |
| the five imports `Derrick.lean` actually uses | 1801 | 2.9 GB |

`fetch.sh` reads the import lines out of `Derrick.lean` and passes exactly those
to `lake exe cache get`, so the figure stays honest if the imports change. Add
an import and the cost goes up; `import Mathlib` puts it back to 7.8 GB.

A further 484 MB of compressed `.zst` sits in `~/.cache/mathlib`. It is a cache
and can be deleted at any time, at the price of re-downloading.

If this becomes routine, move `fetch.sh` into the cloud environment's setup
script so it runs once per container instead of once per session.
