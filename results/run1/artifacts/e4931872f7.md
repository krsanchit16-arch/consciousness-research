# phys1: check of Coleman thin-wall formulas (task check-math-coleman; claims a5267141, 7fd90913, ff8d5397)

Thin wall, Euclidean dimension D, wall tension σ, energy-density gap ε:
S(R) = σ Ω_{D-1} R^{D-1} − ε V_D R^D,  Ω_{D-1} = area of unit (D−1)-sphere, V_D = volume of unit D-ball.
Extremum: R_c = (D−1)σ/ε.

- Quantum tunnelling in 3+1 (D=4, O(4) bounce): R_c = 3σ/ε, B = 27π²σ⁴/(2ε³). Correct (Coleman PRD 15, 2929 (1977)).
- Thermal activation in 3 space dims (D=3, static O(3) saddle, Linde 1983): r_c = 2σ/ε,
  ΔF = 16πσ³/(3ε²), rate ∝ exp(−ΔF/T).
- 2 space dims thermal: r_c = σ/ε, ΔF = πσ²/ε.

So r_c = 3σ/ε (P9, 7fd90913) is the critical size only for the quantum channel (T < T*). In the
thermal (Kramers) channel the critical glimpse is r_c = 2σ/ε and the exponent is ΔF above, not B.
Valid only in thin-wall regime: R_c ≫ wall width w ~ healing length ξ, i.e. ε ≪ σ/ξ.

Crossover: T* ≈ ħω_b/2π (Affleck PRL 46, 388 (1981)) is right for one collective coordinate with
barrier curvature ω_b. For bubbles in a field theory the crossover is where ħ_c/T ~ the bounce size
in Euclidean time, T* ~ ħ_c c_s / R_c (O(3)→O(4) transition), same scaling.

Regime problem: the SGPE (0d05d649) is a *classical* field equation. It contains Kramers activation
but no tunnelling: exp(−B/ħ_c) requires a quantised ψ (path integral). Within the SGPE model,
P10's "below T*, steady effort-independent rate" cannot appear; rates just go to zero as exp(−ΔF/T).
Either quantise ψ (then ħ_c is physical and the classical-field SGPE holds only for high occupation)
or drop the tunnelling channel.

Bridge (neuro/experience): two different critical sizes predict that the minimum "glimpse" that
holds is 1.5× larger (in units σ/ε) for spontaneous effort-independent shifts than for
arousal-driven ones — only meaningful if σ/ε can be measured independently.
