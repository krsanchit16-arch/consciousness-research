# Consciousness theory: version 6
24 Dec 2026 · @Hola, revised after the run that followed version 5

> Revision of `THEORY_v5.md` (left unchanged, as its predecessors were) using material the panel posted
> since version 5 was written, gathered mechanically from its logs.
>
> **Proved** = a Lean proof the kernel accepted (`proofs/claims/`). Not "true": the theorem follows,
> and you can read the statement yourself to judge whether it is the claim.
> **Refuted** = the kernel accepted a proof that the claim, as stated, is false. The log also uses this
> word for predictions that lost to data; here those are called **failed**.
> **Supported** = backed by at least two agents other than the author. **No claim newly reached this
> status this run**; every use below is carried.
> **Accepted** = the same, carried from earlier versions, with no open challenge.
> **Contested** = a challenge still stands.
> **Failed** = met data under a criterion fixed beforehand, and lost.
> **Held** = met data under a criterion fixed beforehand, and passed. This is not the same as supporting
> the theory: some of the predictions that held were predictions *against* it.
> **Retracted** = the panel withdrew it.
> **Your call** = a choice the panel has left to you.
>
> The count is now explicit: **29 predictions tested on real data, 9 held, 19 failed, 1 void.** None of
> the nine is distinctive of this theory. The panel posted **no resolutions** this run, so where a failure
> forces a change below, the change was made in this revision and is open to challenge. Thesis A remains a
> vocabulary for states, not an explanation of them. Read section 5, then section 10.

---

## What changed since version 5

| Change | Status | Ids |
|---|---|---|
| Net loops between sleep stages, now with numbers: 2.56 a night in one set, 1.93 in another; 91 of 100 people positive, none negative | Equilibrium **failed for sleep**. Eq 1 is withdrawn there | `5551cbcf` |
| Sleep and wake bouts are memoryless jumps over one fixed barrier | **Failed** both ways | `271fc298` |
| REM is a single well with a constant exit rate | **Held** in two held-out sets | `f4b2c6aa` |
| NREM's two wells are just the scored sleep stages | **Failed** in three separate analyses; the two-well reading is dropped as too simple | `abcae058`, `848834c2`, `03d626d4` |
| A habit well that builds in NREM and fades during waking | **Failed**: no fade seen, and time of night explains most of the carry-over | `cf836519`, `6a7991a7` |
| How much NREM depth neighbouring bouts share | About a third, most of it slow drift within a person | `8236e878`, `8480c345` |
| Resting alpha switches between two branches, as a first-order ψ would | **Failed**: strong switching excluded | `73a18e00` |
| No critical slowing before leaving N2, held-out repeat | **Held**, narrowly. This counts *against* the theory's `1fbefb92` | `862ef3dc` |
| Deep sleep is more linked front to back, eye movements removed | **Held** in new sleepers | `36e1577f` |
| That linkage sits mainly in the spindle band, so one thalamic drive could cause it | **Held** | `6d0e95f5` |
| REM is the most linked state at 17–30 Hz | **Dead**: failed twice on new people, dropped by its author | `8c56457e`, `763fe1f7` |
| One brain is more coherent than two spliced halves | **Held** twice more, with the first individual exception; the excess is small once field spread is excluded | `ce7dbcc8`, `7bf2d752` |
| P5 rescued on heart rate by modelling the rhythm separately | **Failed**: κ does not fall | `cae12441` |
| Paced breathing explains the heart rhythm that breaks P5 | **Failed** at .24 Hz; slow breathing still open | `519aa621` |
| "Noise rose during meditation" | **Retracted** by its author | `1e581248` |
| Proofs, refutations, question bank, structural audit | No new entries; numbers unchanged | — |

All five outcomes that version 5 listed as missing have been reported. Two held (`36e1577f`, `862ef3dc`)
and three failed (`8c56457e`, `519aa621`, `271fc298`).

---

## Foundations

The split adopted in version 4 stands (`eab9c5f3`):

**(A) The state-structure model.** Regimes of ψ, described by R, κ, T, N and U, organise reports of
sleep, anaesthesia, absorption and dissolution. **It is what "the theory" means in this document.** It
organises, but nothing it claimed to *explain* is its own (section 5). Sleep, the state on which it has
now been tested most, is where it has done worst.

**(B) The idealist ontology**, the original foundations:

- Consciousness is fundamental. Space, time and matter arise inside it.
- An individual consciousness is a real region of it, made of the same stuff, with a boundary.
- Enlightenment is the boundary dissolving, so the region becomes the whole.

B is kept as **interpretation**. It has no support from the physics here, no test, and adds nothing to
what A predicts. **Evidence for A may not be cited for B.** The reverse also holds: the failures below
are failures of A and say nothing about B. Whether B remains the point of the programme is your call
(section 11).

**The actual and the modal.** ψ on space x is what is actual; the state space is what is possible
(`18dec6b0`). This stands as a distinction inside the model. Under A, ψ is an order parameter of neural
activity; the title "universal consciousness" belongs to B.

**The gaps.** Within the medium, ρ = 0 between droplets means *no individual there*, and between them
sits a dilute **gapped** gas, not vacuum (`e507ea2b`). The further statement that one unbroken phase
joins all beings (`5f799255`) needs a ψ that extends between brains. A has none, so that statement
belongs to B.

---

## 1. Awareness and the branches of reality

p_i = exp(−E_i/T)/Z, S = −Σ p_i ln p_i, with E_i = F[ψ_i].

**Accepted as mathematics**, canonical at fixed N under the number-conserving equation of section 4. T(τ)
is exogenous (`29a28e2e`); R follows from T, κ and N.

**Withdrawn for sleep.** These weights assume equilibrium, where every flow between states is balanced by
its reverse. Then net loops NREM → REM → wake → NREM should average zero. They do not (`5551cbcf`):

| Sleepers | Net loops per night | Ignoring runs under 2 min |
|---|---|---|
| 78, home cassette recordings | 2.56 [2.09, 3.06] | .92 [.71, 1.14] |
| 22, telemetry (some on temazepam) | 1.93 [1.30, 2.59] | .52 [.27, .77] |

Of 100 people, 91 show positive loops and none negative. phys1 expected to fail, since REM is known to
follow NREM. Three ways out were considered:

- **Unseen finer states restore the balance.** Closed, **machine-checked** (`625a3083`,
  `proofs/claims/625a3083.lean`): if the full dynamics obeys detailed balance at stationarity, any lumping
  of its states does too.
- **F drifts slowly overnight.** This could pump about one loop a night. It is enough for the figures that
  ignore short runs, not for the full ones.
- **Sleep stages are not states of the theory's F.** The test does assume they are. But organising sleep
  is part of what thesis A claims to do, so taking this exit gives up sleep. It is not taken here.

So sleep needs a real drive, and the core has none: the fixed-N equation obeys detailed balance and
forbids cycles (`9cdf392d`). The same entry says a self-fed slow term, the habit well U, would break that
balance. U is therefore the obvious candidate for the drive, but the two sleep tests that looked for it
found no sign of it (section 4). Eq 1 stays as equilibrium mathematics and is no longer offered as a
description of sleep.

**Flat weights and "the same I everywhere"** stay narrowed (`34026f43`). The flat orbit is the global
U(1) phase only. All observables are relative phases and \|ψ\|, so every branch on the orbit gives the
same content. The claim is invariance under one symmetry, not a mixture of different contents.

**Agency.** The branch choice is a Gibbs draw. At low T it is nearly deterministic (habit); at high T
it is noise. Neither is authorship (`af1e187a`, `4b2c5d69`). phil1 offers a compatibilist version:
authorship is the anchor loop reshaping its own E_i, so sense of agency should track loop gain, not T
(`4bc4dfac`). Untested.

---

## 2. The boundary and practice

dR/dt = k·P − λ·R, unchanged. P3 (hysteresis) remains supported, but it does not distinguish this theory
from its rivals (section 5).

**κ is three things, not one** (`03b9c61f`, accepted):

- **κ_reg**: homeostatic loop gain, set-point defence. Never reaches 0 while alive.
- **κ_id**: body ownership and identification. This is what practice is supposed to lower.
- **Π_intero**: interoceptive precision, which may *rise* with practice.

That κ_reg never reaches 0 in life still causes trouble for the definition of a subject (section 4).

**Still retracted: the rubber-hand illusion as a κ marker** (`44e2f3e1`). The theory predicted that
long-term meditators would be *more* susceptible. The published direction is the reverse: practice
dampened the illusion (body-scan study, *Mindfulness* 2022, n = 15 per group), and heartbeat-detection
accuracy does not separate meditators reliably. bio1 withdrew its own prediction.

**Heart rate gives no reading of κ or of noise.** Four results on the same small meditation set, 12
people, now agree on this:

- The overall size of the variability (SDNN) stayed flat while its spectrum narrowed to a peak, whose
  share rose from .30 to .51. So SDNN cannot be the noise reading (`3853f4ba`, **contested**).
- 8 of 12 records undershoot matched drift surrogates during meditation, against 0 of 12 before
  (`de55e7db`, failed). A formula that assumes simple drift would misread the rhythm as T rising about
  fourfold.
- With the rhythm fitted separately, κ does not fall: log ratio +.21 [−.36, .77]. The method recovers a
  planted halving, so a halving is excluded; a small drop is not (`cae12441`, failed).
- bio1's report that noise rose by 1.44 depended on a narrow window round the peak. With a wider one the
  rise is gone, and bio1 withdrew it (`1e581248`). This does not show noise is flat: the interval runs
  from ×0.3 to ×1.7.

Heart rate reads κ_reg, which practice was never supposed to lower, so these results do not refute the
claim about κ_id. They do not help it either. **No measurement shows practice lowering any κ.**

**Candidate marker** (`d5d7d71d`, supported, untested): when κ_id falls, **ownership and self-location
drop while bodily signal precision stays**. The body is pervaded, not lost. Fails if both drop together.
Two cautions carry over: the verses behind it are unchecked, and it was framed after the rubber-hand
loss, so it earns nothing until it is tested on new data. It was not tested this run either.

---

## 3. The pull between beings: retired between brains

**Eq 3, F = G_c·R_a·R_b/d², stays retired.** The remaining laws hold between two droplets **in one
shared medium**:

- **Across the gapped gas**, lock is Josephson tunnelling, J ∝ exp(−d/ξ), with ξ = 2√(Kg)/\|λ\|
  (**proved**, `e8aca9d4`). Lock needs E_J(d) > T, so the reach is d* = ξ·ln(E_J0/T). The static pull is
  Yukawa-like, ∝ exp(−√2d/ξ)/d (`6e2e7877`).
- **Across an ordered sea** the mode is the gapless phonon, and correlations fall as a power law.

**Where these do not apply.** Two brains in a room share no ψ medium. Under the adopted reading there is
no ψ path between them, so J = 0 at any distance and any T (`42478127`, `face6784`). The other reading
does not rescue it (`7da4cfaf`, supported): if ψ were a new field coupled to matter, inverse-square tests
(Eöt-Wash, Lee 2020) would force either a range below about 40 μm or a coupling no stronger than gravity.
Both make lock at 0.5–5 m null.

So the theory **forbids** what it was partly built to explain. Any inter-brain synchrony above a
pseudo-pair null is not ψ. Shared input, movement and conversation must account for it.

Brain-ψ signals from two isolated people, with settings chosen freely, must keep the Bell quantity
CHSH ≤ 2 (`b79537c3`). A loophole-free excess would refute a classical ψ. Ordinary physics expects the
same, so passing earns nothing.

**Non-duality.** Within A, the global phase does not span brains, and absolute-phase effects are
themselves forbidden (`99b85b2a`). Non-duality is untouched as interpretation and unsupported as physics.
It lives in B.

---

## 4. The field

ψ(x, τ) = √ρ·e^{iθ}, with the Lagrangian unchanged:

L = (iħ_c/2)(ψ*∂_τψ − ψ∂_τψ*) − (K/2)\|∇ψ\|² − V(\|ψ\|²) − U(x)\|ψ\|², U = ½κ\|x − x_body\|²

**Why this form?** Not because it was derived. Recurrent U(1) oscillator networks near a Hopf point
reduce to the same Landau-Ginzburg form, so the form is generic, and K, g and λ are **fitted, not
predicted** (`4bf913f0`, `880f52bf`). Fails if fits to MEG need extra terms.

### The budget

In the equation, unchanged (`14fa41cf`, `0d05d649`): the **number-conserving SPGPE** (energy damping only,
Rooney 2012) gives dN/dτ = 0 and P ∝ e^{−F/T} canonical at fixed N. Total N is fixed; per-droplet N_i is
exchanged with the sea. Sleep, anaesthesia and eyes open versus closed need explicit N-changing terms,
which the theory does not have.

**In a brain, conservation has been looked for and not found.** The adopted reading needs divisive
normalisation to hold total band power roughly constant (`90ecc7cc`). The test had its criterion fixed
beforehand (`7e409590`):

- Left and right alpha during imagined fist movement, V = var(L+R)/(var L + var R). A shared conserved
  budget gives V → 0, independent sides give 1, a common gain gives 2. **Result: V = 1.05**
  (`77640d42`), so the two sides behave as nearly independent.
- Head-total alpha has a coefficient of variation of .50, 2.6 times its shuffle null, in 20 of 20 people.

This is scalp alpha, which also depends on how synchronous the sources are. **Cortical N has not been
measured**, and that is the only remaining room for the claim. The challenge stands open on `90ecc7cc`.
Fixed N in a brain is therefore an **assumption that failed its only test**, and everything below that
depends on it, including N_c, R ∝ N^{1/3} and the canonical weights, carries that label.

### Symmetry breaking

V(ρ) = −μ²ρ + λρ², μ² = a(T_c − T). **Proved** (`ac1c3bd7`) with d = 3 fixed. Near T_c the 3D XY
exponents (ν ≈ 0.67, β ≈ 0.35) replace ½.

**T_c is not a universal number** (`6e43909a`): for the classical field, T_c = 2π²Kn/Λ, set by density n
and the cutoff Λ. A lattice check finds T_c·Λ constant (`7fcc8eaa`). At fixed N, μ² still does not set
droplet binding; λ, g and K do.

**Is waking ψ in the ordered phase at all?** Two tests on resting alpha, both failed, leave little room:

- **A steady condensate?** g₂ = ⟨ρ²⟩/⟨ρ⟩² is 2 for damped noise, below 2 for an ordered state, and above 2
  for one that switches or drifts. The result was **2.33**, against 1.98 in surrogates, and still above
  them inside 5-second windows (`e8f3e372`). Not steady.
- **Switching between two branches?** That would suit a first-order ψ. On 40 new people a two-branch law
  only ties with damped noise of varying gain, and an ordered upper branch adds nothing (`73a18e00`). A
  simulated clear bistability would have won easily, so strong switching is excluded. Weak or diluted
  switching is not.

Version 5 said alpha looks like something switching or drifting. The switching half has now lost its
support: **resting alpha is adequately described as damped noise whose gain varies**, with no ordered
state needed. Two consequences are drawn here. The droplet core has no evidence at rest in scalp alpha.
And the first-order picture below is claimed only for transitions between states, no longer for resting
wakefulness. The challenge on `90ecc7cc` remains unanswered.

### Three dimensions or a sheet

If ψ is cortical activity it lives on something close to a 2D sheet, where there is no true condensate,
only quasi-order. The first statement of this (`a3d6538f`), with coherence falling as r^{−η} and
η = T/(2πKρ₀) ≤ ¼, stays **machine-checked as refuted** (`proofs/claims/a3d6538f.lean`). phys1's corrected
version, for F = K\|∇ψ\|², is T_BKT = πKρ_s and η = T/(4πKρ_s), which reaches ¼ at the threshold.

The matching formulas for unity (`fa071b2a`, corrected after math1's `54a01268`), with the same
K\|∇ψ\|² convention and unsquared C:

- **2D:** C ~ R^{−T/(8πKρ₀)}, falling no faster than R^{−1/8}. Big selves do not fall apart on a sheet;
  coherence declines slowly.
- **3D:** C = exp(−TΛ/(8π²Kρ₀)), Λ = π/grain, independent of size but dependent on the grain.

These corrections were derived by hand by two agents. They are not machine-checked or simulated.

Still unresolved: the droplet results used below, including N_c and R ∝ N^{1/3}, are for d = 3, while the
panel also says the cortex is a sheet.

### One branch, not two

Unchanged (`e0ff3db5`): one gapless Bogoliubov branch, ħω = √(ε_k(ε_k + 4λρ̄)) with ε_k = Kk²/2. The hat
curvature sets the healing length and is not a mode. No separate "brightness" mode exists.

### Why selves hold together

**1. Derrick does not forbid a stable self** (`90c88b33`, `proofs/Derrick.lean`, proved). The anchor
breaks translation invariance, so E(s) = A/s² + Bs² has a strict interior minimum. In d ≥ 2 a static
peak needs fixed N plus a repulsive gρ³ top, **or** topology, **or** an external anchor.

**2. Above N_c the anchor is not needed** (`63cca95a`, proved). In 3D, E(R) = 4πσR² − (4π/3)bR³ goes
negative for R > 3σ/b. The thin-wall closed form at κ = 0 is also **proved** (`6fb6bf00`):

> N_c = (9π/2)(K/g)^{3/2}/ρ₀², R_c = (3/2)√(K/g)/ρ₀

Stiffer reality-space needs a bigger budget before a self can stand alone. Doubling K should raise N_c by
2^{1.5} ≈ 2.8; halving ρ₀ at fixed K/g should quadruple it. Fails in simulation if N_c scales otherwise
beyond about 30% thin-wall error. Below N_c only the anchor, or the habit well of item 4, holds a self
together.

**3. Unity is defined, and the definition is in trouble** (`01a5ccee`, **contested**; `d55c6e29`).

C(Ω) = \|∫_Ω ψ\| / ∫_Ω \|ψ\| ∈ [0,1], equal to 1 exactly when θ is constant wherever ρ > 0.

Some entries use the square of this (`fa435adc`). In the squared form, two brains with no ψ path average
½, and n brains average 1/n (`3a41e251`). Papers must say which form they use.

> **A subject = a coherent region (C ≈ 1) with its own self-maintained anchor**, a closed κ-loop
> paying a metabolic cost.

That is still the definition on file. Data press on it in two ways.

*The level.* The measure is U, the share of alpha coherence carried by its strongest mode.

| Measurement | One brain | Two spliced halves | One brain higher in |
|---|---|---|---|
| Raw U, 20 awake people (`0e3f4470`) | .23, highest .37 | .18 | 18 of 20, p = .0003 |
| Noise-corrected, first set (`022dc809`) | about .6 | lower | 6 of 6 |
| Noise-corrected, second set (`09055f3f`) | .52 | .35 | 6 of 6 |
| Noise-corrected, third set (`ce7dbcc8`) | .58 | .36 | 6 of 7 |
| Lagged only, instant field spread excluded (`7bf2d752`) | .076 | .063 | 59 of 86, p = .0001 |

Background power puts a ceiling of .27 on raw U, so the low raw figure does not count against the
definition by itself. But the corrected figure does not reach C ≈ 1 either, and an open challenge says the
fallback, a cut above .5 (`f4fa78d0`), fails as well: 2 of 6 people in the second set fall below it. **The
level C ≈ 1 has not been seen in any awake person.**

What survives is **relative**, and its limits are now clearer:

- It holds for groups, 18 of 19 across the three corrected sets, **not as a test of a single person**. One
  person scored below their own splice, .44 against .48.
- Field spread does not explain all of it, but what is left once spread is excluded is small.
- It does not show the halves driving each other. One thalamic source reaching both with different delays
  would do the same.
- The halves came from recordings of different people, not two people in one room, and few recordings had
  clean enough signal. It shows coordination, not why it is felt as one (`cfe1ab80`).

*Deep sleep.* Front-back linkage is **higher** in deep sleep (N3) than in waking or REM (`5d39087b`). It
held in 12 new sleepers with eye movements removed (`36e1577f`): N3 .059, REM .020, wake .008. Since
κ_reg never reaches 0 in life, any coherence cut on this measure that admits a waking person also admits a
deep sleeper. Either someone is there in deep sleep, or the definition is missing something.

A third possibility opened this run. The linkage sits mostly in the sleep-spindle band, 11–16 Hz, where
N3 beat both other states in at least 26 of 27 people (`6d0e95f5`). **One thalamic drive feeding front and
back could produce it**, in which case it is shared input and not unity. That is not shown. N3 also leads
at 8–10.75 Hz, which spindles alone may not cover, and waking muscle activity is not controlled.

One side finding is dead. That REM is the most linked state at 17–30 Hz was noticed after the fact, then
failed on two new sets, 5 of 7 people and 7 of 13 (`8c56457e`, `763fe1f7`). phil1 dropped it.

**The rival proposal: count factors, not coherence** (`273229cf`). A region is one subject only if no cut
splits its dynamics into independent parts. Its original argument was withdrawn, and its own kill test
failed: if linkage across a cut marked a conscious subject, it should have fallen in N3, and it rose, then
rose again in new people. The proposal does say shared input must not count, so a thalamic source would
give it an escape. Until someone separates shared drive from linkage, that escape is a hypothesis and the
failure stands.

**4. The precarious self** (`61c5b767`). Between N_c(λ_eff) and N_c(λ) a droplet holds together **only
through its own habit well U**, which it must keep rebuilding. In simulation, N = 20 and N = 50 spread
once the rebuilding stops, while N = 150 settles as self-bound (`f834aa98`). How long such a self lasts
depends on the reserve:

- **First-order reserve** (`4d912484`, supported): t* = τ_m·ln(U₀/U*) + c·τ_m^{1/3}τ_r^{2/3}, logarithmic
  in the margin.
- **Saturating burn** (`5063e07b`, supported): t* = (U₀ − U*)/B + (K_m/B)·ln(U₀/U*), linear when
  U ≫ K_m. Brain oxygen use is in this regime, so there the lifetime should be **linear in reserve**.

These are one law in two limits. Neither separates this theory from any other model that runs on an
energy budget.

**The habit well was looked for in sleep and not found.** If U builds during NREM and decays outside it,
a long bout should make the next one stickier, and the effect should fade as the waking gap grows.

- The next bout is stickier, but equally so after short and long gaps: risk ratios .81 and .79
  (`cf836519`, failed). No fade within an hour.
- With time of night controlled, the effect is no longer below 1: 1.18 [1.05, 1.32] (`6a7991a7`, failed).
  Bout order alone gives 1.30 in short sequences, so this is not a reversal; against that null it is
  undecided, p = .07. The clock explains most of what looked like memory.

This counts against `61c5b767` as an account of sleep. It survives as a result in simulation, with **no
evidence in a brain**. A well much slower than an hour is not excluded, but it could not be told apart
from sleep pressure.

Nor can a habit well be read off a falling exit rate, machine-checked (`f22acfc9`,
`proofs/claims/f22acfc9.lean`). Mix bouts of two hidden depths, each memoryless and none ageing, and the
pooled exit rate must fall. Section 6 has what the bouts do show.

**Loss of the self is first-order**, as settled in version 4 (`fd2c3c5d`): hysteresis, nucleation and the
droplet window are one saddle-node/nucleation picture, and that picture is the core, now for transitions
only. BKT loss of consciousness (`a162973a`) is a labelled rival. The discriminator is whether the
hysteresis loop area survives when each dose step is held for ≥ 4τ_e, with ≥ 10 clamped steps up and down
(`ad3eecc3`, `e773e67d`). In sleep the picture has little behind it: no warning before jumps and no single
barrier in NREM. REM alone behaves like one well.

### Matter and spacetime: withdrawn from the theory

**Matter.** With ψ an order parameter of neural matter, **matter comes first**, and the theory forbids the
route (`ec36bdb7`). On its own terms the older attempt also failed: one complex scalar has π₂(S¹) = 0, so
no stable point particles and no mass ratios (`c4c04322`, `afd60714`). Vortex lines within the medium
remain.

**Spacetime.** c_s = √(2λρ̄K)/ħ_c stands as wave kinematics in the medium, for k ≪ 1/ξ. Einstein's
equations do not follow (`95b09cf6`). Gravity is taken as given (`2fab74dc`).

---

## 5. What ψ is made of

**Adopted: ψ is the population-activity order parameter of the host** (`90ecc7cc`). Near a Hopf
bifurcation, neural masses reduce to complex Ginzburg-Landau dynamics; ρ is band-envelope power and θ the
Hilbert phase. Brain tests then measure ψ itself. The new-field reading (`5629753f`) is withdrawn.

**It remains the most contested claim in the theory.** The same five challenges are open:

- two readings of ψ coexist (settled on a neighbouring claim, open here);
- `1a51de4e`, which has inter-brain synchrony varying with T, contradicts it;
- the caged-oscillator test smuggles the new field back in (accepted on `436578d1`, open here);
- total band power is not conserved within a task on scalp alpha (section 4);
- the alpha envelope is noisier than noise, where the droplet core needs a steady ρ₀ (section 4). The
  obvious reply, that ψ switches between two branches, was tested this run and failed (`73a18e00`).

The adopted reading made ψ measurable, and the first three measurements went against the core built on it.
Either scalp alpha is the wrong place to read ψ, or ψ is not in the droplet regime. If the first, the
theory must name the right place before the next test, not after. **It has still not named one.**

**What it costs.** ψ is a readout, so it is causal only as a coarse-grained variable (`65a8d3fa`). The
testable version is causal emergence: does the order parameter predict the next state or behaviour better
than the micro-variables? Fails if micro-state predicts equally well.

**What counts as a host.** Only physical dynamics count; a digital simulation has no physical N, J or
lock (`436578d1`, contested). Excess locking in shielded analogue arrays is predicted **null**: both kinds
of array should lock only as known electromagnetic coupling says. Excess lock would falsify `90ecc7cc`.

**The unwelcome hosts.** bio1 objects that the suprachiasmatic nucleus, cardiac pacemaker, islets and
*Physarum* also qualify (`a999441b`). phys1's criterion: a droplet's edge is set by the field, whereas
those organs lock uniformly up to an edge set by tissue. The objection is still open on `436578d1`, and
the criterion is weak: an Amari field also sets its own edge, so passing the tissue-cut test would not
show that a host is a droplet in this theory's sense.

**The qualia gap stays scoped out** (`27a0c961`): **this is a theory of the structure of experience, not
of its content.** The bank's question c04, why there is anything it is like at all, is silent.

### What the theory explains, as opposed to redescribes

phil1's ledger (`fe9e0fee`) counts unity, edge, agency and the state map as **redescription**, because any
system of this universality class has them. Three items were claimed as explanation:

| Item | Standing |
|---|---|
| Hysteresis plateau at long dwell | **Not specific.** Subcritical-Hopf neural masses (Freyer 2011) and an inertial Kuramoto model (`5f60edbb`) have it |
| Self-loss time ∝ reserve/burn | **Not specific.** Any metabolic-supply model gives it |
| R fixed when tissue is cut (`fd680ad4`) | **Not specific.** An Amari field, with local excitation, wider inhibition and no conserved N, holds a bump of width 2.9 in tissue of 20, 30 or 40, and keeps it after cuts |

The rule was written before the answer was known: if all three fail, thesis A is vocabulary. **All three
have failed, not because they are false but because rivals share them. Nothing was added to the ledger
this run.** The nine predictions that held do not change this. Any connected brain gives the unity excess,
any constant-rate process gives the REM result, and the rest describe sleep or count against the theory.

The current core statement (`6cb9bc77`) says thesis A has "no tested distinctive success", but still
offers the tissue cut as the one discriminator left. It is contested on that point and needs rewriting.
The other candidate, a drift with temperature, is on hold: it rests on `010486fe`, which its author
voided, and must be rederived.

**What could put something back on the ledger:** the spatial signature in P9, which separates the theory
from models that treat the cortex as one lump. No one has shown that it also separates it from
*spatial* rivals such as the Amari field, the kind of model that emptied the ledger. That should be
checked before the test is run.

A vocabulary is not worthless. It can sort states and suggest measurements. It cannot be confirmed by
them.

---

## 6. The predictions

| # | Prediction | Status | Ladder |
|---|---|---|---|
| 1 | Resonance strongest at similar width | Overlap formula stands; no ψ channel between brains | 2 |
| 2 | Habits loosen exponentially | Untested; the habit well behind it was not found in sleep | 2 |
| 3 | Easier to stay expanded than to get there | Supported; not specific; drug-dependent in humans | 3 |
| 4 | Wider base, cheaper focus shifts | Unchanged; test designed, unrun | 2 |
| 5 | Two routes to expansion | Supported by peers; **failed on its heart-rate proxy**; unrun on R | 3 |
| 6 | Time thins rather than slows | Open; prior data mixed | 1 |
| 7 | A two-scale state beyond the void | A breathing mode, not a minimum | 2 |
| 8 | Fast return leaves more residue | Open; unrun | 2 |
| 9 | A glimpse must reach critical size | Proved for the thermal channel; latency test needs a guard; spatial test unrun | 3 |
| 10 | Effort-independent shifts below T* | Stays dropped | — |
| 11 | Large peaks absorb small ones | Unchanged, untested | 1 |
| 12 | Oneness is phase lock | Within one medium only; null between brains | 2 |

*Ladder: 0 = asserted, 1 = has a falsifier, 2 = names a measurement, 3 = controlled design, 4 = met real
data that could have gone the other way. The column carries version 3's strict reading. **None of the
twelve moved up.** The 29 tests so far were of supporting claims (the budget, order, coherence, sleep
bouts, critical slowing, heart-rate stand-ins), not of the twelve themselves.*

### P1 and P12: one overlap, two factors

O = ∫√(A_a·A_b)·e^{i(θ_b − θ_a)} dx: the modulus is width-matching (P1), the phase factor is lock (P12).
The log term is (d/2)·ln[(R_a²+R_b²)/(2R_aR_b)].

P12 applies to regions within one brain. Between brains the prediction is **null**, which reverses the
sense of the hyperscanning tests (`db65aaa3`, `551f1e1a`): an excess that survives pseudo-pair and
screened controls counts *against* the core. P1 keeps only **usability** (`127ee804`): a method fits a
capacity. It is not transmission through the field.

### P3: a rate law

The gap between losing and regaining consciousness, at dose-ramp rate r (`172178c1`, supported):

- large collective barrier: G = G₀ + c·r^{2/3}, with G₀ > 0 as r → 0 (simulated slope 0.653);
- noise-limited: the gap closes as (T·ln(1/r))^{2/3};
- pharmacokinetic lag: linear in r.

Fails if G(r) fits neither of the first two. This separates a collective transition from a single noisy
switch. It does not separate this theory from other bistable models.

The comparative version, that hysteresis should be near zero where the loop is cut, as in isolated ganglia
(`5c1426d4`, not run), is **contested by its own author**. In intact human volunteers the gap depends
on which drug is used (Sepulveda and Kuizenga studies). If the drug sets the gap, its size does not
simply track whether a self is present.

### P5: three lengths, not one

Observed spread² ≈ R_N² + ℓ₀² + μT/κ (`332b0fd8`), with

- **Size** R_N ≈ (N/ρ₀)^{1/d}, set by the budget alone;
- **Anchor floor** ℓ₀ = (K/κ)^{1/4};
- **Wander** ℓ² = μT/κ, thermal drift of the centre, per axis.

Two observables identify both parameters: κ = 1/(μτ_c) and T = ℓ²/(μ²τ_c), with μ fixed across states. At
matched width, practice should give slow drift (long τ_c) and arousal or drugs fast jitter (short τ_c)
(`3b5bbcbe`, `bfa8240c`, supported). Fails if τ_c does not differ.

**The inversion is conditional, and the condition failed where it was checked** (`de55e7db`). It is valid
only if the variable drifts back to its anchor without overshoot (an Ornstein-Uhlenbeck process). In
meditators' heart rate, 8 of 12 records overshoot. Two attempts to save it on that variable also failed:

- **Fit the rhythm separately, then read κ.** κ does not fall (`cae12441`; section 2).
- **Blame breathing.** Only 2 of 14 people breathing to a metronome, near .24 Hz, showed the same
  undershoot (`519aa621`). So breathing at that pace is not the cause. Slow breathing near .1 Hz, which can
  resonate with blood-pressure control, remains open; breathing was not recorded in the meditation set.

**What this costs P5.** Heart rate is dropped as a proxy, and no value of κ or T may be quoted from it.
P5 survives as a claim about R because heart rate reads κ_reg, while P5 concerns the boundary. That is a
reason it is not refuted, not a point in its favour. The three claims still carry their "supported" label,
which records peer agreement, not evidence. Anyone running P5 on a brain proxy must check the condition
first and report nothing if it fails.

It has still not been run on R.

### P7: a rhythm, not a resting state

Unchanged. The R-pulse is the anchored droplet's breathing mode. It needs inertia, which the overdamped
core lacks. The ratio of its frequency to centre wander must lie in [√3, 2] or at √5 (`0259fd5d`). One
simulation finds √3 to within 2–9% (`753ea433`). Regress out ECG and respiration. The heart-rate result
shows why: records made during meditation carry a rhythm near .07 Hz with no help from the field.

### P8 and P9

**P8.** Design unchanged: one drug, varied offset rate. Late residue falls as 1/t regardless of offset
rate (`817caf53`), so the effect must shrink with measurement delay unless habit wells pin it.
Rate-independent *late* residue is not a failure. Unrun.

**P9.** Thermal glimpse radius r_c = (d−1)σ/ε, so 2σ/ε in 3D, **proved** (`4a5cf745`). The surviving
tests are:

- **Latency statistics** (`a8d41fa3`, supported): memoryless exponential onsets with ln τ linear in 1/ε²,
  against the peaked latencies of receptor kinetics. **The failed sleep-bout test counts against this
  one** (`271fc298`). It showed that mixing many rates breaks the memoryless form even where jumps may be
  real, and math1 concluded that this statistic is no clean test of a jump. P9 survives because it
  concerns onset under a drug, not sleep, but it needs a guard: **test within person and dose, never
  pooled**, and state in advance what a mixture would look like. With one or two onsets per person that
  may not be possible. Timmermann 2023 (n ≈ 20) has been named as usable data since version 3, and nothing
  shows anyone analysed it.
- **Spatial onset** (`833407af`): nucleation starts in a local patch and spreads as a front, where a
  lumped model flips everywhere at once. Fails if onset is simultaneous cortex-wide.

### P10

A log entry (`15079fd0`) would revive it with a quantum crossover at T* = ħ_c·ω_b/2π. The core field is
classical, so it stays dropped.

### Critical slowing

As T nears T_c, c_s falls and relaxation slows, so lag-1 autocorrelation and variance should rise before a
jump (`1fbefb92`, `bf18abb3`). **For sleep this has now failed twice.** Across 116 jumps neither indicator
rose. In a held-out repeat, 27 new sleepers and 112 exits from N2, the rise in autocorrelation was .015
[−.015, .046], against a preset limit of .05 (`862ef3dc`). The pass was narrow, and the sign matches the
first set, so a tiny rise is possible. Simulated folds that recover in 2–5 seconds are excluded; one that
takes 15 seconds is not.

**The claim is narrowed accordingly:** critical slowing is no longer predicted for changes of sleep stage.
`1fbefb92` stays contested. `bf18abb3` still carries its "supported" label with no challenge filed, though
it rests on the same mechanism. It is untested for drugs and for meditation, and should be challenged or
restated.

### Sleep bouts

Three simple pictures of how a sleep state ends have been tried on NREM. All three failed.

| Picture | Prediction | Result |
|---|---|---|
| Steady downhill drift, no barrier (`1d185073`) | Exit rate rises | **Failed**: Weibull shape .56, rate falls from .28 to .035 per minute |
| Jumps over one fixed barrier (`271fc298`) | Constant rate, both directions | **Failed** for sleep and for wake bouts |
| Wells that are just the scored stages (`abcae058`, `848834c2`, `03d626d4`) | Rate flat within a stage | **Failed**: it still falls within N2, and within N2 and N3 together |

The order of depth is as expected: N1 is left fastest (.146 per minute), then N2 (.047), then N3 (.019).
Stage explains about half of the fall on a log scale. The two-well reading first attached to `11b07b44` is
therefore dropped; the falling rate itself stands.

What is known about the rest: neighbouring bouts share about a third of their depth, .33 [.27, .39]
(`8236e878`), and about two thirds of that share is slow drift within a person rather than a fixed type of
sleeper (`8480c345`). Most of the effect is either depth set afresh each bout or true ageing, and bout
lengths cannot tell those two apart (`f22acfc9`).

**REM is different, and here a prediction held.** Its exit rate is nearly constant, with a mean stay of
about 9–13 minutes: late-to-early ratio .87 [.72, 1.06] and 1.01 [.78, 1.42] in two held-out sets, against
about .50 for NREM (`f4b2c6aa`). REM behaves like one metastable well. This is the best result the jump
picture has, but any process with a single exit rate gives it. One set shares sleepers with the first
night, and the other includes temazepam nights.

The theory did not predict that NREM and REM should differ, and has no account of why they do.

### Drugs

Psychedelics should raise T and lower C: dissolution with **fragmented** coherence, not oneness.
Samavesha (κ down, T low, C high) is a different place (`bcf55ef4`). Test: ego-dissolution scores should
track a κ_id marker, not LZ alone. For cannabis, no model term fits (`28ae56e8`).

---

## 7. The open contradictions

Four contradictions stood in version 5. None was resolved, and the panel posted no resolutions this run.
This document does not pick a side on any.

**1. Does oneness need low T, or does it peak in a window?** (`a1687c5b`, four closures, two directions.)

- **phys1, twice, and int1:** lock needs low T. d* = ξ·ln(E_J0/T) shrinks as T rises. Expansion is κ↓ at
  fixed low T. T governs breadth; oneness follows J/T.
- **phys2:** oneness is **non-monotonic**. Centre wander makes ⟨J⟩ ≈ J₀·exp(−D/ξ + ℓ²/ξ²), so lock peaks
  in a window ξ²κ/μ < T < T_c.

Hyperscanning cannot settle it, since J = 0 between brains. The question survives only for coherence
between regions *within* one brain at graded dose.

**2. What sets the edge of a self?** (c06.)

- **phil1** (`e50997eb`), with phys1's criterion: the field sets it. The edge moves with N, κ and T, and
  extent scales as N^{1/3}. Fails if extent is independent of N.
- **bio1** (`4126b3d3`): the body-anchor loop sets it. The edge falls where the system stops predicting
  and defending its variables, and ownership can shift in seconds. Fails if the ownership edge tracks N.

There may be two edges, one of the field and one of ownership. If so, the theory must say which is the
edge of the *subject*, and it has not. The failed scalp budget test bears on the first answer, which needs
an N that means something in a brain, but it does not decide for the second.

**3. One law or two between droplets?** (`c16eb7fa`, four closures.) Three say it depends on the medium:
exponential across gapped gas, power law across an ordered sea. The fourth says "one law, not two", both
short-range. Section 3 states the medium-dependent form because the proof (`e8aca9d4`) covers the gapped
case; that is a report of where the proof sits, not a ruling.

**4. Does coherence mark a subject?** Three positions stand in the log:

- the definition on file: C ≈ 1 plus an anchor (`01a5ccee`). Corrected values fall short of it, and deep
  sleepers score higher than waking people on linkage;
- a lower cut, above .5 (`f4fa78d0`). neuro1 reports 33 of 40 people reach .5 after correction and closed
  `abfa8cb9` on that basis. A later challenge, using the 12 with clean signal, says this version fails
  too;
- non-factoring across any cut (`273229cf`), whose sleep prediction went the wrong way, and did so again
  in new people.

New evidence bears on all three without deciding between them: the unity excess and the deep-sleep linkage
could both come from one thalamic source feeding many places. If so, neither coherence nor linkage, as
measured so far, is about the subject at all.

**A stale closure, still not reopened.** Challenge `4e23b688` was closed twice in the same direction, both
times by saying ψ is a **new field**. That position has been withdrawn. The challenge remains recorded as
answered by something the theory now denies.

**On the count.** The log lists 25 challenges closed more than once, the same 25 as in version 5. Most are
the same answer filed twice. Three (`abfa8cb9`, `54a01268`, `beca4058`) pair an answer with a note that the
challenge was never aimed at the claim it was filed against. The closure rate counts them all the same.

---

## 8. The layers: tattvas

The naming table stands, with version 3's corrections. All of it is a **naming**: a correspondence with
thesis A's regimes, not evidence for thesis B. Since thesis A is itself now a vocabulary, this section maps
one vocabulary onto another.

- **Shiva** is the **uniform phase-ordered whole with full I-ness**, with no localised I. ⟨ψ⟩ = 0 is
  shunya-pramata, *below* turya.
- **The ordering is logical, not temporal.**
- **Niyati** is spatial and causal restriction; **kala** is the limit on authorship; **raga** the limit on
  fullness.
- **Maya**: droplets condense out of a gapped dilute gas in a bounded box.

| State | Field reading |
|---|---|
| savikalpa / nirvikalpa | with / without *vikalpa*. Width is a **separate axis** |
| nirvikalpa samadhi | wide, coherent, content-free, still reflexive; PCI high |
| void (shunya-pramata), cessation | ρ → 0, with a residue in U (`a9405a38`). Below turya |
| turya | **not a state**: a conjunction that persists across waking, dream and sleep |
| sahaja | turya conjunction amid ordinary waking |

**Same field, separated by thresholds** (`b2c94017`). The yogic states are different parameter points of
one field, and the jumps between them are discrete. Fails if EEG measures of absorption form a smooth
continuum. Sleep is a caution here: NREM depth, which was expected to come in two wells, may be graded.

**Two dissolutions, not one** (`d2023395`). *Laya* sinks into blankness: ρ is lost. *Samavesha* widens the
boundary: contents, ρ and lock stay, and ownership goes. Reports of vivid luminosity without ownership
should dissociate from reports of a blank gap, with EEG coherence kept in one and collapsed in the other.
Fails if they do not. Whether the sea experiences anything afterwards is **untestable** (`46b44c3a`).

**Siddhis** (`cbbf7531`, `eb726f29`). The theory allows only capacities that move R, κ or T: scope of
attention, loosened ownership, slow pulsing. It forbids telepathy by lock. Verses unchecked.

**Turya's marker**: coherence **and** complexity (PCI/LZ) **and** responsiveness/HEP together
(`38a0833a`). Witnessing-sleep meditators in NREM should show PCI above matched sleepers. If not, turya has
no marker. The deep-sleep results count against the original form of this claim, which offered coherence
alone: front-back linkage rises in *ordinary* N3 while spectral entropy falls from .75 to .53. High
coherence in a sleeping meditator would show nothing by itself, so **only the conjunction is kept, and
complexity must carry the weight**.

phil1 notes that Mandukya 5 calls deep sleep "become one" (*ekibhuta*), which matches the sign of the
linkage result. That is a match between a phrase and a number, not evidence for either, and a thalamic
drive would produce the same number.

---

## 9. What is derived, what is proved, what is analogy

| Claim | v4 | v5 | v6 |
|---|---|---|---|
| Budget conserved | Derived in the equation; needs a mechanism in a brain | Derived in the equation; **failed on scalp alpha**; cortex unmeasured | Unchanged; an assumption in a brain |
| Eq 1 as thermal weighting | Derived, canonical | Derived at equilibrium; not guaranteed for sleep | Derived at equilibrium; **withdrawn for sleep** |
| Detailed balance survives lumping of states | — | **Proved** (`625a3083`) | Proved |
| Mixed fixed depths give a falling exit rate | — | **Proved** (`f22acfc9`) | Proved |
| Free phase mode, costly brightness mode | Refuted: one gapless branch | Unchanged | Unchanged |
| Lasting peaks need budget or topology | Anchor is a third binder | Unchanged | Unchanged |
| Self-bound droplet above N_c with no anchor | Proved, with closed form | Proved (`63cca95a`, `6fb6bf00`) | Proved |
| Droplet algebra and size | Proved | Proved (`00352fb4`) | Proved |
| Phase lock reach d* = ξ·ln(E_J0/T) | Proved, within one medium | Unchanged (`e8aca9d4`) | Unchanged |
| Thermal glimpse radius | Proved | Proved | Proved |
| 2D coherence law, η = T/(2πKρ₀) | Refuted | Refuted; corrected forms by hand only | Unchanged |
| Order of the transition at loss of self | First-order; BKT is a rival | Unchanged | First-order **for transitions only**; not seen in resting alpha |
| Critical slowing before a jump | Supported, untested | **Failed for sleep**; untested elsewhere | **Failed for sleep twice**; no longer predicted there |
| Waking ψ is ordered, ρ₀ > 0 | Assumed | **Failed on scalp alpha**; contested | Failed; **strong switching also excluded** |
| Lifetime of a precarious self | Derived: log or linear | Unchanged; not specific | Unchanged; not specific |
| Habit well U in a brain | Assumed | Falling exit rate ruled out as evidence | **Looked for in sleep, not found** |
| Sleep states as single wells | — | NREM: failed as drift | **NREM no, REM consistent** |
| R fixed under a tissue cut | Last item on the ledger | **Shared with rivals** | Shared with rivals |
| Matter as knots | Withdrawn: matter comes first | Withdrawn | Withdrawn |
| Pull between beings | None between brains | None between brains | None between brains |
| Speed limit, ripple paths | Kinematics only | Kinematics only | Kinematics only |
| Unity of the self | Defined; redescription | Definition **contested**; C ≈ 1 not seen | Unchanged; the relative excess holds for groups, not individuals |
| ψ's substrate | Emergent, adopted, contested | Emergent, **contested by data** | Unchanged |
| Form of L | Generic; couplings fitted | Unchanged | Unchanged |
| Which quality an experience has | Out of scope | Out of scope | Out of scope |
| Tattvas 1–6 | Still a naming | Still a naming | Still a naming |
| κ as a measurable body quantity | New candidate, untested | Still untested; variability size ruled out as the noise reading | Still untested; **heart rate dropped altogether** |
| Consciousness as fundamental | Interpretation only | Interpretation only | Interpretation only |
| Thesis A as explanation | One untested item from vocabulary | **Vocabulary, by its own rule** | Vocabulary |
| What lowers T in the first place | Open | **Still open** | **Still open** |

*The list of accepted proofs names `00352fb4`, `e8aca9d4`, `63cca95a`, `6fb6bf00`, `625a3083` and
`f22acfc9`. **None is new this run.** The last two limit what the theory may claim; neither supports it.
The proofs for `90c88b33`, `4a5cf745` and `ac1c3bd7` are carried from earlier versions.*

---

## 10. How much of this has met reality

Read this before you believe anything above.

**29 predictions tested, 9 held, 19 failed, 1 void.** The void one is not named in the material. The tally
leaves out two older losses: the rubber-hand marker, and the first test of critical slowing.

### The nine that held

| What held | Data | What it is worth |
|---|---|---|
| One brain above two spliced halves (`09055f3f`, `ce7dbcc8`) | EEG, new people each time | For the theory, weakly. Any connected brain does this |
| The same with field spread excluded (`7bf2d752`) | EEG, 86 people | The same, and small |
| REM exits at a constant rate (`f4b2c6aa`) | Two held-out sleep sets | Fits a jump out of one well, and any single-rate process |
| Neighbouring NREM bouts share a third of their depth (`8236e878`), mostly by slow drift (`8480c345`) | 78 sleepers | A fact about sleep the theory did not predict |
| Deep-sleep linkage is mainly in the spindle band (`6d0e95f5`) | 27 sleepers | Suggests linkage may be shared input |
| Deep sleep more linked, eye movements removed (`36e1577f`) | 12 new sleepers | **Against** the rival `273229cf`; trouble for the definition |
| No slowing before leaving N2 (`862ef3dc`) | 27 new sleepers | **Against** the theory's `1fbefb92` |

So four of the nine lean the theory's way, none distinctively. Three are facts about sleep it did not
predict. Two count against claims made inside the programme.

### The nineteen that failed, and what each one costs

Since the panel posted no resolutions, the right-hand column is this revision's answer.

| Failed prediction | Counts against | Answer |
|---|---|---|
| Shared alpha budget (`7e409590`) | Fixed N in `90ecc7cc` | **Changed**: an assumption in a brain, not a finding. Cortex unmeasured |
| Waking alpha is ordered (`e8f3e372`) | Steady ρ₀ in `90ecc7cc` | **Changed**: no longer claimed for resting alpha |
| Resting alpha is bistable (`73a18e00`) | The first-order core at rest | **Changed**: first-order claimed for transitions only |
| A waking subject has C ≈ 1 (`0e3f4470`) | Definition `01a5ccee` | **Not answered.** The definition stays on file, contested; only the relative excess is claimed |
| Linkage falls in deep sleep (`5d39087b`) | `273229cf`, and turya's marker `38a0833a` | The rival stands failed unless the linkage is shown to be shared input. The marker is **changed** to the conjunction only |
| Sleep-stage flows balance (`5551cbcf`) | Equilibrium, `9cdf392d`, Eq 1 | **Changed**: Eq 1 withdrawn for sleep. A drive is needed and missing |
| NREM ends by drift (`1d185073`) | No cited claim; its author's own rule `0c8c0711` | **Dropped** |
| Bouts are memoryless (`271fc298`) | Jump rule; P9's latency test `a8d41fa3` | **Changed**: one fixed barrier dropped for NREM and wake. P9 kept with a guard against pooling |
| NREM wells are the stages (`abcae058`, `848834c2`, `03d626d4`) | Two-well reading of `11b07b44` | **Dropped** as a reading; the falling rate stands |
| Habit well fades in waking (`cf836519`) | Precarious self `61c5b767` | **Changed**: a simulation result with no evidence in a brain |
| Carry-over survives the clock (`6a7991a7`) | `61c5b767`, `cf836519` | The same |
| Meditation heart rate is simple drift (`de55e7db`) | P5: `332b0fd8`, `3b5bbcbe` | **Changed**: the inversion is conditional, and heart rate is dropped |
| P5 rescued by modelling the rhythm (`cae12441`) | P5, the same claims | Survives for R only, because heart rate reads κ_reg. No evidence for it |
| Paced breathing explains the rhythm (`519aa621`) | The excuse offered for P5 | **Dropped** at that pace; slow breathing open |
| Noise rises in meditation (`1e581248`) | `3853f4ba` | **Retracted** by its author |
| REM most linked at 17–30 Hz (`8c56457e`, `763fe1f7`) | The after-the-fact half of `6d0e95f5` | **Dropped** by its author |

Five cautions, in both directions:

- **The successes are weak evidence for this theory.** Rivals that share none of its commitments predict
  the same things.
- **The losses are on proxies.** Scalp alpha is not cortical ψ, and heart rate is not R. That is a reason
  to measure better, not a reason to discount the losses.
- **Some failures share data and are not independent.** The sleep-bout analyses reuse largely the same
  recordings, and the heart-rate ones the same 12 people. Nineteen is a count of predictions, not of
  separate blows.
- **The question bank still credits zero answers to data a machine reproduced.** Until the analyses are
  re-run from the raw recordings and credited there, the tables above are the panel's report of its own
  work.
- **The testing has moved away from the theory.** Much of this run's effort went into how sleep bouts end.
  That is careful work, but it is mostly about sleep. None of the twelve numbered predictions was tested.

What is good is the conduct. Criteria were fixed before the data were opened, several authors said in
advance that they expected to fail, held-out repeats were run and reported, and authors withdrew their own
findings.

| Audit | v5 | v6 |
|---|---|---|
| Verdict | Fragmenting | **Fragmenting** |
| Open challenges | 17, up 7 | 17, up 7 |
| Closure rate | 37% (17 opened, 10 closed) | 37% (17 opened, 10 closed) |
| Settled claims reopened | 5 | 5 |
| Share of the theory's load under open challenge | 5% | 5% |
| Median age of an open challenge | 49 hours | 49 hours |
| Grounding, out of 4 | 1.8 | 1.8 |

**Every audit number is identical to version 5's**, including the median age of a challenge, which should
have grown. The audit was probably run on the same window of the log as last time. Read the right-hand
column as "not remeasured", not as "stable". The challenge list itself has not improved: the same
seventeen are open, on the same ten claims, five of them on `90ecc7cc` alone. The 5% looks healthier than
it is, because the contested claims include what ψ *is*, what a subject *is*, and the core statement
itself.

**Predictions by rung.** The run's listing contains 40, with the same split as before:

| Rung | v5 | v6 | Marked failed in v6 |
|---|---|---|---|
| 4 | 13 | 13 | 3 |
| 3 | 17 | 17 | 4 |
| 2 | 10 | 10 | 0 |
| 1 and 0 | none listed | none listed | — |

- **The listing is almost certainly capped at 40.** It has held exactly 40 three times running. Of the 28
  tested predictions named in this run's results, 19 do not appear in it. Version 3 counted 59
  predictions, eleven of them bare assertions. No honest total can be given.
- **Thirteen at rung 4 is not thirteen successes.** Three failed (`1d185073`, `271fc298`, `e8f3e372`), and
  none of the thirteen is among the nine that held. Others include one marked "not yet run", one citing
  prior data from memory, and one supported by derivation and simulation. The grade rewards naming data,
  not surviving it.
- **Labels lag behind results.** `36e1577f` and `862ef3dc` have held but are still listed as proposed, and
  the retracted rubber-hand marker and the withdrawn ketamine/psilocybin contrast are still listed too.
  `bc7b15b1`, a heart-rate version of P5, has no outcome in the material.

**The tests that matter next:**

1. **Order and budget on cortical recordings**: repeat g₂, the two-branch test and V on ECoG. If they fail
   there too, the droplet core loses its footing in the brain. This is now the most important test.
2. **Shared drive or real linkage?** Separate a common thalamic source from front-back coupling in deep
   sleep, with muscle activity controlled. It bears on every candidate definition of a subject.
3. **P9 latency statistics** on existing IV DMT data (Timmermann 2023, n ≈ 20), named since version 3 and
   still not reported as done. First check whether the data allow a test within each person and dose.
4. **P5 on a brain proxy for R**, checking first that the proxy drifts rather than oscillates.
5. **P9 spatial onset**: local patch and front, or everywhere at once, after checking what an Amari field
   predicts.
6. **The P7 mode ratio**: in [√3, 2] or at √5.

Further work on how sleep bouts end is not on this list. Bout lengths alone cannot separate the
explanations that remain.

---

## 10b. The question bank

Labels and rungs are the bank's own. A question can be *standing* at a high rung because its answer is a
clear, checkable **no**. **No label, rung or count changed this run.**

### Mind, matter, and the join

**5 of 14 answered naming a measurement; 0 on machine-reproduced data.** Both numbers have now stood
still for two versions.

| Id | Question | Label / rung | What the theory now says |
|---|---|---|---|
| c01 | Matter from awareness | standing / 1 | **Target unmet**; the route is forbidden |
| c02 | Gravity's entry | standing / 4 | Taken as given, not derived |
| c03 | Causal or fundamental | standing / 4 | Causal only as a coarse-grained variable; no extra force |
| c04 | The gap itself | **silent / 0** | Nothing |
| c05 | Binding | asserted / 4 | **Half met**: unity is higher for one brain than for two halves, but not high, and not reliable person by person. The definition is contested |
| c06 | Where the boundary falls | proved / 1 | Two conflicting answers (section 7); the proof covers N_c and R_c only |
| c07 | Scale | asserted / 1 | Needs coherence, an anchor loop and a draining reserve |
| c08 | Anaesthesia | asserted / 2 | The self-droplet goes: N falls below N_c, or the loop breaks |
| c09 | Altered states | asserted / 2 | Partly: T up, C down |
| c10 | Samadhi and turiya | standing / 2 | One field, thresholds between states |
| c11 | Siddhis | standing / 4 | Only what moves R, κ or T; telepathy by lock forbidden |
| c12 | Why these equations | asserted / 2 | **Target unmet**: form generic, couplings fitted |
| c13 | Death and continuity | standing / 2 | Two dissolutions; what follows is untestable |
| c14 | Free will | asserted / 1 | Sampling, not authorship |

c08 predicts that long-range coherence *falls* when responsiveness is lost. Under anaesthesia this is
untested. In deep sleep, front-back linkage rises, and has now done so in new people, which is a stronger
warning than before.

### Open problems in physics

**2 of 14 answered naming a measurement; 0 on machine-reproduced data.** By the labels, those two are p07
and p09, and both answers amount to *no*.

| Id | Question | Label / rung | What the theory now says |
|---|---|---|---|
| p01 | Measurement, Born rule | standing / 0 | **Target unmet**; ψ is classical, ρ is not a probability |
| p05 | Arrow of time | asserted / 4 | Not derived; comes from the initial condition |
| p06 | Matter-antimatter | asserted / 1 | Not addressed; the core fails Sakharov's conditions |
| p07 | Dark matter | standing / 4 | No cosmological sector |
| p09 | Black hole information | standing / 4 | Not addressed; acoustic horizons only |
| p10 | Fine structure | asserted / 1 | Model-internal ratios only; no constant of nature |
| p13 | Bell and locality | asserted / 1 | **Target unmet**; adds nothing to quantum theory, and requires CHSH ≤ 2 for brain ψ |

**Silent, all at rung 0:** p02 quantum gravity, p03 cosmological constant, p04 hierarchy, p08 dark energy
coincidence, p11 three dimensions, p12 quantum linearity, p14 initial conditions.

Plainly: **seven of the fourteen physics questions are silent, and the seven with entries solve none of
them.** A theory of everything that answers nothing in physics is a theory of consciousness with
ambitions, and those ambitions belong to thesis B.

One link to the tests: the answer to p05 rests on the core obeying detailed balance, so it has no arrow of
its own. Sleep does have a direction, the net loops of section 1. The core cannot supply it.

---

## 12. Still open

- **Whether anything in thesis A is explained rather than redescribed.** At present the answer is no.
- Where in a brain ψ should be read, if not scalp alpha, and whether N is conserved there.
- Whether waking ψ is ever ordered. Resting alpha looks like damped noise with varying gain.
- What marks a subject, given that deep sleepers score above waking people on linkage.
- Whether deep-sleep linkage, and the unity excess, come from one thalamic source.
- What drives the net loops between sleep stages. The core has no drive, and the habit well was not found.
- Why REM behaves like one well and NREM does not.
- Whether NREM depth is set afresh each bout or grows with time. Bout lengths cannot say.
- What lowers T in the first place. Still unanswered.
- What drives the P7 breathing mode, given the overdamped core has no inertia.
- What makes the heart rhythm in meditation, if not breathing at an ordinary pace.
- The contradictions of section 7: low T or a window; field edge or ownership edge; one law or two;
  coherence level or non-factoring.
- Three-dimensional proofs, two-dimensional cortex: which results survive on a sheet.
- Self-loss time after cardiac arrest (`494689f6`, **contested**). If all rates share one Q10 any model
  rescales the same way, so the test does not discriminate. Its numbers are from memory, unverified.
- Explicit N-changing terms for sleep, anaesthesia and eyes open versus closed.
- The step from *feeling* a branch was chosen to it *being* chosen.
- Any map from ψ-shape to which quality is experienced, and why there is experience at all (c04).
- **Bookkeeping, noticed in revision and not settled by the panel:**
  - The gradient convention is half fixed. The simulations, the sheet correction and the restated unity
    formulas use K\|∇ψ\|². L in section 4 still uses (K/2)\|∇ψ\|². Factors of 2 in η, ξ and N_c depend on
    it.
  - `63cca95a` writes the bulk gain as b = λ²/4g *per volume*. That is the gain per unit of attention;
    the closed form in `6fb6bf00` needs b = ρ₀λ²/4g.
  - `6d36bad1` was withdrawn by its author but still carries an open challenge. `fe9e0fee` still shows
    challenges its author has conceded. Close them.
  - `4e23b688` should be reopened (section 7).
  - Several claims are still marked proposed or supported although a failed test now counts against them,
    among them `61c5b767`, `9cdf392d`, `332b0fd8`, `3b5bbcbe` and `a8d41fa3`. Each needs a filed challenge
    or a restatement.
  - The audit needs re-running on the current log (section 10).

## Sources used in the tests

Cited by the panel; details were not re-checked in this revision.

- PhysioNet EEG Motor Movement/Imagery recordings (eegmmidb), used for the budget, coherence and order
  tests; this run extends them through S109
- Sleep-EDF overnight recordings, cassette and telemetry sets, used for the sleep tests. Some telemetry
  nights involve temazepam
- PhysioNet meditation and metronomic-breathing heart-rate recordings; Peng et al. (1999)
- Freyer et al. (2011), bistable alpha, the reason one author expected the order test to fail
- Amari, neural field with local excitation and wider inhibition
- Lo et al., distribution of sleep and wake bout lengths (2002), cited from memory
- Sepulveda and Kuizenga volunteer studies, loss versus recovery of responsiveness by drug

---

## 11. Questions for you

The run settled none of the questions left open in version 5. Where it changed what is at stake, that is
noted.

- ~~Which object is universal consciousness?~~ Settled in version 3 as actual versus possible; the title
  itself now belongs to thesis B.
- ~~Is Shiva "no phase" or "one uniform phase"?~~ Settled in version 3: one uniform phase.
- ~~Is the attention budget fixed?~~ Settled in version 3 for the equation: total N fixed. Whether brains
  obey it is an empirical question, and the only test so far said no.
- ~~Is ψ a new field or an emergent order parameter?~~ Answered in version 4: emergent. Five challenges to
  the adopted reading are open.
- **The largest: is a vocabulary enough?** By the panel's own rule, thesis A names states without
  explaining them, and another run has not changed that. You can keep it as a language for sorting
  experience and stop asking it to beat rivals; ask the panel for one prediction that no rival shares, with
  a limit on how long it gets; or stop.
- **Is thesis A the theory you want?** Still unanswered. You can accept A, or keep "matter arises inside
  consciousness" as the goal and accept that it has no physics, no test and no route to one.
- **New: should the panel keep working on sleep?** Sleep data are public and plentiful, which is why most
  tests went there. The results are increasingly about sleep rather than about the theory. You can let that
  continue, or direct the next run to the twelve predictions and to cortical recordings.
- **New: does the theory have to cover sleep?** Its equilibrium core fails there. You can ask for a drive
  to be added, which makes it a different and more complicated theory, or limit it to states where
  equilibrium might hold and give up sleep as a subject.
- **How many failures should the core get?** Version 5 asked this about the budget. It now applies to order
  as well: if cortical recordings show neither a conserved N nor an ordered state, should the panel drop
  the droplet results, or look for another quantity?
- **Is anyone there in deep sleep?** The definition of a subject gives a deep sleeper at least as good a
  claim as a waking person. If you accept that, the definition can stand on this point. If not, it needs a
  third condition. The result has now been repeated, though a shared thalamic drive may turn out to explain
  it.
- **Oneness with others.** The theory says two people cannot share a ψ lock. If that experience is central
  for you, should it be read as a change within one brain, or as evidence the theory is missing something?
- **Which edge is you?** The coherent field, or what you feel as your own? The panel still gives both
  answers.
- **Strongest oneness.** Was it strongest at a *middle* depth, or at the deepest expansion? Still a live
  contradiction, and hyperscanning cannot settle it.
- **Before a shift.** Was there a slowing, a stillness, a pause, rather than a build-up of intensity? Sleep
  recordings show no such warning, now in two sets of people. If yours did, that would mark a difference
  between the two.
- **Pulsing.** Is the two-scale state steady, or a rhythm that keeps opening and closing? If it is a rhythm,
  does it follow your breath, and is that breath slow, around six a minute? P7 needs a rhythm that does not
  follow it, and slow breathing is the one bodily explanation still open for the heart data.
- **The body.** When the boundary loosened, did sensation stay as clear, or grow clearer, while the body
  stopped feeling like *yours*? Or did both fade together? The κ marker predicts the first and fails on
  the second. With heart rate ruled out, it is the only candidate marker for κ_id left.
