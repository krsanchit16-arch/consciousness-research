# Consciousness theory: version 7
24 Dec 2026 · @Hola, revised after the run that followed version 6

> Revision of `THEORY_v6.md` (left unchanged, as its predecessors were) using material the panel posted
> since version 6 was written, gathered mechanically from its logs.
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
> the theory: ten of the predictions that held count *against* it or against a claim made inside it.
> **Retracted** = the panel withdrew it.
> **Your call** = a choice the panel has left to you.
>
> The count: **53 predictions tested on real data, 22 held, 28 failed, 3 void.** None of the 22 is
> distinctive of this theory. Version 6 named one test as the most important: look for a fixed budget and
> an ordered state in recordings from the cortex itself. It was run, and **both failed**. Equilibrium, which
> had failed for sleep, now fails for waking too. The panel posted two resolutions, both on side claims, so
> most changes below were made in this revision and are open to challenge. Thesis A remains a vocabulary
> for states, not an explanation of them. Read section 5, then section 10.

---

## What changed since version 6

| Change | Status | Ids |
|---|---|---|
| Cortex shares a fixed alpha budget | **Failed**, opposite sign: 0 of 20 people. Fixed N is no longer claimed for a brain | `b6aaea9f` |
| Cortical alpha is ordered | **Failed**: 0 of 20 people. The droplet core has no footing in brain data | `df9b2e75` |
| No other band rescues the core, on scalp (budget) or in cortex (budget and order) | **Held**, *against* the theory | `e2d31010`, `78202fff` |
| Waking alpha flows balance | **Failed** on scalp; imbalance also **held** in cortex. Eq 1 is withdrawn for waking as well | `e9795639`, `728b6f8a` |
| The waking imbalance is a frozen equilibrium current | **Failed**: the pattern changes with eye state, not with time. A test of shared direction left a small opening | `1dde3022`, `cdce9a8d`, `e0b5e95d` |
| Slow overnight drift could explain the sleep loops | **Dead**: REM returns on a rhythm that no equilibrium allows | `2a8ac271` (proved), `3efc1418` (held) |
| The habit well U as the missing drive for sleep | **Dead** if U only deepens a state: machine-checked | `c35c3562` |
| A depth-only habit well fits sleep | **Failed**: how long a bout lasted predicts where it goes | `4adc4f41` |
| What drives sleep: REM length setting the next NREM; a hidden clock | Both **failed** to show it | `5cb1844d`, `f99dcda5` |
| "Branch choice is a Gibbs draw" | **Corrected**, machine-checked: Eq 1 weights time spent, not choice | `fc6411f1` |
| One brain above two spliced halves, eyes open | **Failed** against the old null, **held** against a fairer one | `e6ff02c2`, `3b4d836e`, `fedbd9f0` |
| The left-right link is one midline source with equal delays | Not the whole story; a lopsided source still fits | `ea7fdba2` |
| A subject has C ≈ 1 | **Withdrawn** as a condition in this revision; no agreed replacement | `0e3f4470`, `93c7d2de` |
| Alpha lock is strongest when cold, or in a window | **Failed** both ways in resting brains | `fdb5cc3d` |
| Contradiction 1: the "window" formula has a minimum, not a peak | **Proved**; the contradiction changes shape but stays open | `3e9b33cd`, `8c7e5051` |
| Droplet size on a sheet: R ∝ N^{1/2}, not N^{1/3} | **Proved** | `264e716a` |
| "Lifetime is linear when U ≫ K_m" | **Corrected**, machine-checked: the reserve must still exceed K_m at failure | `90190317` |
| Meditators' heart rate breaks P5's condition more than controls' | **Held** twice, same 12 meditators | `d001b447`, `d69f4374` |
| Night waking is a layer with its own barrier | **Dead**: it behaves nearly like an excursion with no scale | `e00cd1c5` |
| Linkage under sedation | **Held** that it does not fall, but the measure is too blunt to count | `048c9b71` |
| Laya means the light is lost, below turya | **Contested** from the *Vijnana Bhairava* | `2ac33f27` |

Of version 6's six priority tests, the first was run. The second was approached in waking people but not
done in sleep. The other four were not reported.

---

## Foundations

The split adopted in version 4 stands (`eab9c5f3`):

**(A) The state-structure model.** Regimes of ψ, described by R, κ, T, N and U, organise reports of
sleep, anaesthesia, absorption and dissolution. **It is what "the theory" means in this document.** It
organises, but nothing it claimed to *explain* is its own (section 5). Its mathematics is in better order
than ever, and its fit to brains is worse than ever.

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

**What p_i means, corrected.** Earlier versions read p_i as the chance that branch i is *chosen*. That is
wrong for thermal jumps, **machine-checked** (`fc6411f1`, `proofs/claims/fc6411f1.lean`). The depth E_i
cancels from which state comes next; only the heights of the passes between states count. So **p_i is the
share of time spent in i**, not a choice.

**Withdrawn for sleep.** These weights assume equilibrium, where every flow between states is balanced by
its reverse. Then net loops NREM → REM → wake → NREM should average zero. They do not (`5551cbcf`):

| Sleepers | Net loops per night | Ignoring runs under 2 min |
|---|---|---|
| 78, home cassette recordings | 2.56 [2.09, 3.06] | .92 [.71, 1.14] |
| 22, telemetry (some on temazepam) | 1.93 [1.30, 2.59] | .52 [.27, .77] |

Of 100 people, 91 show positive loops and none negative. Three ways out were considered. Two are closed:

- **Unseen finer states restore the balance.** Closed, **machine-checked** (`625a3083`,
  `proofs/claims/625a3083.lean`): if the full dynamics obeys detailed balance at stationarity, any lumping
  of its states does too.
- **F drifts slowly overnight.** Version 6 left this open for the figures that ignore short runs. Now
  closed. At equilibrium the gap between leaving a state and first returning has no favoured length,
  whatever the hidden states, the mix of sleepers, or any drift slower than a gap (**proved**, `2a8ac271`).
  REM gaps do have one. The ratio of late to early gaps should be at most 1; it is 3.8 [2.7, 6.0] in 78
  sleepers and 4.4 [2.8, 9.3] in 22 more (`3efc1418`, held). The cycle itself is old news. What is new is
  that it rules out hopping in a fixed landscape.
- **Sleep stages are not states of the theory's F.** The tests do assume they are. But organising sleep
  is part of what thesis A claims to do, so taking this exit gives up sleep. It is not taken here.

**Withdrawn for waking too.** Version 6 kept a hope that equilibrium might hold awake. In resting alpha:

- **Scalp.** One-way flows between sites survive the removal of any fixed recorder delay per channel in 38
  of 40 people, against 25 of 40 for balanced surrogates (`e9795639`, failed).
- **Cortex.** The same test on electrodes placed on the brain gives 20 of 20 people, against 12 of 20 for
  surrogates (`728b6f8a`, held). The effect is small, about a third of that from a weak planted ring. These
  are epilepsy patients whose eye state is not known.
- **The last excuse, a frozen current.** An equilibrium field can freeze into a flow of random direction,
  and should then keep it. It does not: the pattern matches itself at .59 within a run but only .15 between
  eyes open and closed (`1dde3022`, failed). It follows eye state rather than elapsed time (`cdce9a8d`,
  held). One opening remains: the direction was not shown to be shared between people (`e0b5e95d`, held
  weakly on 26 people), as random freezing would also give.

These tests read ψ as alpha. They do not test Eq 1's branches directly. But the core that yields Eq 1 obeys
detailed balance (`9cdf392d`), and ψ as this theory reads it does not. **So Eq 1 stays as equilibrium
mathematics and is no longer offered as a description of a brain, asleep or awake.**

**What the missing drive would have to be.** Version 6 called the habit well U the obvious candidate. That
is withdrawn. If U only makes a state deeper, net loops average zero for *any* history, sign or speed of U
(**proved** for thermal jumps, `c35c3562`). Loops need U to reshape the passes unevenly, or T to vary, or a
one-way coupling. ai1 argues that symmetric couplings cannot give the waking pattern (`86689d28`,
**contested**). The objection accepts the drive but not that inference: with coupling A and noise D, balance
needs AD = DAᵀ, so uneven noise can also break it. The theory contains none of these.

**Flat weights and "the same I everywhere"** stay narrowed (`34026f43`). The flat orbit is the global
U(1) phase only. All observables are relative phases and \|ψ\|, so every branch on the orbit gives the
same content. The claim is invariance under one symmetry, not a mixture of different contents.

**Agency.** The log's answers (`af1e187a`, `4b2c5d69`) call branch choice a Gibbs draw: habit at low T,
noise at high T, authorship at neither. The verdict stands, but the picture behind it needs the correction
above. phil1 now separates two forms of habit (`fc6411f1`): a **deeper rut**, where you stay longer, and a
**cut channel**, where you go that way. Only the second could be authorship. This corrects phil1's earlier
version (`4bc4dfac`), in which the anchor loop reshapes its own E_i. Whether sense of agency tracks loop
gain is untested.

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
accuracy does not separate meditators reliably. bio1 withdrew their own prediction.

**Heart rate gives no reading of κ or of noise.** Six results on the same 12 meditators now agree on this:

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
- **New:** the break is commoner in meditators than in 20 people not meditating, a median of .55 of
  windows against .19 (`d001b447`, held). Those controls were probably asleep.
- **New:** against 20 young adults at waking rest it is .57 against .04, where chance gives .05
  (`d69f4374`, held). So the readout is not valid across the very change it was meant to measure.

Breathing was not recorded or analysed in either comparison, so slow breathing remains a rival explanation.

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
predicted** (`4bf913f0`, `880f52bf`). Fails if fits to MEG need extra terms. The one-way flows of section 1
suggest they will: this form has no term that produces them.

### The budget

In the equation, unchanged (`14fa41cf`, `0d05d649`): the **number-conserving SPGPE** (energy damping only,
Rooney 2012) gives dN/dτ = 0 and P ∝ e^{−F/T} canonical at fixed N. Total N is fixed; per-droplet N_i is
exchanged with the sea. Sleep, anaesthesia and eyes open versus closed need explicit N-changing terms,
which the theory does not have.

**In a brain, conservation has now been looked for on the scalp and in the cortex, and not found.** The
adopted reading needs divisive normalisation to hold total band power roughly constant (`90ecc7cc`). The
measure is V, the variance of the summed power over the sum of the variances. A shared budget gives V < 1,
independent parts give 1, a common gain gives more than 1.

| Where | Band | V | Verdict |
|---|---|---|---|
| Scalp, left and right, imagined fist movement (`7e409590`) | alpha | 1.05 | **Failed** |
| Same trials (`e2d31010`) | theta, beta, low gamma, total | 1.02, 1.21, 1.13, 1.19 | No band qualifies |
| Cortex, about 75 electrodes each, 20 people (`b6aaea9f`) | 7–13 Hz | **11.5**, lowest person 4.7 | **Failed**, opposite sign |
| Cortex, the same recordings (`78202fff`) | theta, beta, low gamma | 12.2, 8.2, 6.2 | No band qualifies; 0 of 20 people below 1 |

A planted half-budget gave V = .26, so a real one would have shown. **Cortex rises and falls together: a
shared gain, not a shared budget.** Head-total scalp alpha says the same less directly, varying 2.6 times
more than its shuffle null in 20 of 20 people.

Version 6 said the only room left for the claim was that cortical N had not been measured. It has now been
measured over the grids. What remains is narrow: cortex off the grid could trade with cortex on it, the
patients have epilepsy and their arousal is unknown, the common reference inflates V in the band
comparison, and high gamma was not tested.

**So fixed N is no longer claimed for a brain.** It stays as a property of the equation. Everything below
that depends on it, including N_c, the size laws and the canonical weights, is a result about a model that
no brain has been shown to follow.

### Symmetry breaking

V(ρ) = −μ²ρ + λρ², μ² = a(T_c − T). **Proved** (`ac1c3bd7`) with d = 3 fixed. Near T_c the 3D XY
exponents (ν ≈ 0.67, β ≈ 0.35) replace ½.

**T_c is not a universal number** (`6e43909a`): for the classical field, T_c = 2π²Kn/Λ, set by density n
and the cutoff Λ. A lattice check finds T_c·Λ constant (`7fcc8eaa`). At fixed N, μ² still does not set
droplet binding; λ, g and K do.

**Is ψ in the ordered phase at all?** g₂ = ⟨ρ²⟩/⟨ρ⟩² is 2 for damped noise, below 2 for an ordered state,
and above 2 for one that switches or drifts. Four tests, and none finds order:

- **Scalp alpha.** g₂ = 2.33, against 1.98 in surrogates, and still above them inside 5-second windows
  (`e8f3e372`, failed).
- **Switching between two branches?** On 40 new people a two-branch law only ties with damped noise of
  varying gain (`73a18e00`, failed). Strong switching is excluded; weak or diluted switching is not.
- **Cortical alpha.** g₂ = 2.88 over 618 electrodes, .88 [.59, 1.21] above surrogates, and **0 of 20
  people** on the ordered side (`df9b2e75`, failed). A planted ordered rhythm gave −.91, and −.29 with equal
  noise on top, so steady order would have shown.
- **Other cortical bands.** Theta, beta and low gamma are all above surrogates too (`78202fff`).

The cortical recordings come from epilepsy patients, spikes push g₂ up, and the dataset does not say the
patients were awake. Even so, the scalp and cortical results agree. **Band power is adequately described as
damped noise whose gain varies, with no ordered state needed.**

Version 6 wrote that if order and budget failed in cortex too, "the droplet core loses its footing in the
brain". They did, and it has. The droplet core is kept below as **mathematics**, and as a vocabulary for
naming transitions. It is not claimed as a description of cortex. Whether to keep it at all is your call
(section 11).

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

These corrections were derived by hand by two agents. They are not machine-checked or simulated. Both say
coherence falls as T rises. In 106 resting people, alpha lock did not follow the T proxy at all (`fdb5cc3d`,
section 7). So the T-dependence is **unsupported over the range of ordinary rest**; larger changes of state
are untested.

**The size law on a sheet is now settled**, machine-checked (`264e716a`, `proofs/claims/264e716a.lean`). In
2D the thin-wall energy is E(R) = −bπR² + 2πσR, which reaches zero at **R_c = 2σ/b**, where 3D gives 3σ/b.
At fixed density per area, **R ∝ N^{1/2}, not N^{1/3}**. Any test of extent against N in cortex must use the
½. The closed form for N_c in item 2 below is still for d = 3 only.

### One branch, not two

Unchanged (`e0ff3db5`): one gapless Bogoliubov branch, ħω = √(ε_k(ε_k + 4λρ̄)) with ε_k = Kk²/2. The hat
curvature sets the healing length and is not a mode. No separate "brightness" mode exists.

### Why selves hold together

Items 1, 2 and 4 are results about the model. Read them with the budget result above in mind.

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

**3. Unity: the level is withdrawn, a link remains** (`01a5ccee`, **contested**; `d55c6e29`).

C(Ω) = \|∫_Ω ψ\| / ∫_Ω \|ψ\| ∈ [0,1], equal to 1 exactly when θ is constant wherever ρ > 0.

Some entries use the square of this (`fa435adc`). In the squared form, two brains with no ψ path average
½, and n brains average 1/n (`3a41e251`). Papers must say which form they use.

The definition on file is still:

> **A subject = a coherent region (C ≈ 1) with its own self-maintained anchor**, a closed κ-loop
> paying a metabolic cost.

**This revision withdraws the condition C ≈ 1.** No awake person has been seen to meet it. The fallback, a
cut above .5 (`f4fa78d0`), is also under open challenge. No replacement has been agreed, so for now the
theory has a contested half-definition: an anchor, plus some link between the parts.

*The level.* The measure is U, the share of alpha coherence carried by its strongest mode.

| Measurement | One brain | Comparison | One brain higher in |
|---|---|---|---|
| Raw U, 20 awake people (`0e3f4470`) | .23, highest .37 | .18, spliced halves | 18 of 20, p = .0003 |
| Noise-corrected, first set (`022dc809`) | about .6 | lower, spliced | 6 of 6 |
| Noise-corrected, second set (`09055f3f`) | .52 | .35, spliced | 6 of 6 |
| Noise-corrected, third set (`ce7dbcc8`) | .58 | .36, spliced | 6 of 7 |
| Lagged only, eyes closed (`7bf2d752`) | .076 | .063, spliced | 59 of 86, p = .0001 |
| Lagged only, **eyes open** (`e6ff02c2`) | .0455 | .0457, spliced | 53 of 86, p = .058. **Failed** |
| Lagged only, eyes closed (`3b4d836e`) | .076 | .057, own halves with phase scrambled | z = 13.4 |

Background power puts a ceiling of .27 on raw U, so the low raw figure does not count against the
definition by itself. The corrected figures do.

*The eyes-open failure.* Opening the eyes cuts alpha but ends nobody, so a mark of a subject must survive
it. The excess did not. phil1 first concluded that U tracks alpha, not the subject, then found the
comparison was at fault. Splicing halves of different people is a blunt null. A fairer one keeps both
halves of one person and scrambles only the phase between them. Against that:

- With eyes closed the excess is clear, and halves of different people show none, z = .4 (`3b4d836e`).
- With eyes open, in 20 new people, the left-right link is weak but present: .053 against .046, z = 4.1
  (`fedbd9f0`, held). Lagged U, a secondary measure there, also beats its null, z = 4.4.

So the preset test failed and stays failed. The stronger reading, that no mark survives open eyes, is
withdrawn.

*What the link is.* phil1's current answer (`93c7d2de`) is that **unity is a relation, not a level**: parts
of one brain are phase-linked in a way that matched parts are not. The limits are serious:

- **Shared input is not excluded.** A midline source with equal delays to mirror sites is not the whole
  story, since part of the lag survives that would cancel under it, z = 10.5 (`ea7fdba2`, held). A lopsided
  source still fits.
- **The recorder is not excluded.** If channels are sampled at slightly different times, ordinary field
  spread would look like lag. phil1 names this threat to both `3b4d836e` and `ea7fdba2` and has not checked
  it.
- It is a group result. One person scored below their own splice, .44 against .48.
- Deep sleepers have the link too, so it is **necessary at most**, not sufficient.
- The theory did not derive it, and it shows coordination, not why it is felt as one (`cfe1ab80`).

*Deep sleep.* Front-back linkage is **higher** in deep sleep (N3) than in waking or REM (`5d39087b`). It
held in 12 new sleepers with eye movements removed (`36e1577f`): N3 .059, REM .020, wake .008. Since
κ_reg never reaches 0 in life, any coherence cut on this measure that admits a waking person also admits a
deep sleeper. Either someone is there in deep sleep, or the definition is missing something.

A third possibility is unchanged. The linkage sits mostly in the sleep-spindle band, 11–16 Hz, where
N3 beat both other states in at least 26 of 27 people (`6d0e95f5`). **One thalamic drive feeding front and
back could produce it**, in which case it is shared input and not unity. That is not shown. N3 also leads
at 8–10.75 Hz, which spindles alone may not cover, and waking muscle activity is not controlled. The claim
that REM is the most linked state at 17–30 Hz stays dead (`8c56457e`, `763fe1f7`).

**The rival proposal: count factors, not coherence** (`273229cf`). A region is one subject only if no cut
splits its dynamics into independent parts. Its original argument was withdrawn, and its own kill test
failed: if linkage across a cut marked a conscious subject, it should have fallen in N3, and it rose, then
rose again in new people. The proposal does say shared input must not count, so a thalamic source would
give it an escape. Until someone separates shared drive from linkage, that escape is a hypothesis and the
failure stands. The relational reading above is close to this proposal and inherits the problem.

**4. The precarious self** (`61c5b767`). Between N_c(λ_eff) and N_c(λ) a droplet holds together **only
through its own habit well U**, which it must keep rebuilding. In simulation, N = 20 and N = 50 spread
once the rebuilding stops, while N = 150 settles as self-bound (`f834aa98`). How long such a self lasts
depends on the reserve:

- **First-order reserve** (`4d912484`, supported): t* = τ_m·ln(U₀/U*) + c·τ_m^{1/3}τ_r^{2/3}, logarithmic
  in the margin.
- **Saturating burn** (now **proved**, `5063e07b`): t* = (U₀ − U*)/B + (K_m/B)·ln(U₀/U*).

**Corrected, machine-checked** (`90190317`, `proofs/claims/90190317.lean`): earlier versions said the second
law is linear when U ≫ K_m. A large starting reserve is not enough. Linearity is guaranteed only if the
reserve is **still above K_m when the self fails**, U* ≫ K_m. The error of the linear law is at most K_m/U*,
so any test must report that ratio. Brain oxygen use is thought to be in the saturated regime, but nobody
has measured U*, so "linear in reserve" is conditional.

These are one law in two limits. Neither separates this theory from any other model that runs on an
energy budget.

**The habit well was looked for in sleep and not found, and one form of it is now ruled out there.**

- The next bout is stickier, but equally so after short and long gaps: risk ratios .81 and .79
  (`cf836519`, failed). No fade within an hour.
- With time of night controlled, the effect is no longer below 1: 1.18 [1.05, 1.32] (`6a7991a7`, failed).
  Bout order alone gives 1.30 in short sequences, so this is not a reversal; against that null it is
  undecided, p = .07.
- **New.** If U only deepens the state you are in, *where* a bout ends cannot depend on how long it lasted
  (`c35c3562`). It does. Leaving N2, the odds of REM rather than waking are halved after bouts over 5
  minutes: .50 [.33, .73], repeated in 22 other sleepers at .57 [.33, .93] (`4adc4f41`, failed). Across all
  NREM exits there is no such effect, .92 [.70, 1.18], and hidden sub-states are not excluded.

This counts against `61c5b767` as an account of sleep, and against the depth-only habit rule behind P2
(`96cfd014`). The theorem `c35c3562` is untouched: it is the premise, not the algebra, that sleep breaks.
The precarious self survives as a result in simulation, with **no evidence in a brain**. A habit that cuts
channels rather than ruts is not excluded, and nothing in the theory describes one.

Nor can a habit well be read off a falling exit rate, machine-checked (`f22acfc9`,
`proofs/claims/f22acfc9.lean`). Mix bouts of two hidden depths, each memoryless and none ageing, and the
pooled exit rate must fall.

**Loss of the self is first-order**, as settled in version 4 (`fd2c3c5d`): hysteresis, nucleation and the
droplet window are one saddle-node/nucleation picture, and that picture is the core, for transitions
only. BKT loss of consciousness (`a162973a`) is a labelled rival. The discriminator is whether the
hysteresis loop area survives when each dose step is held for ≥ 4τ_e, with ≥ 10 clamped steps up and down
(`ad3eecc3`, `e773e67d`). In sleep the picture has little behind it: no warning before jumps, no single
barrier in NREM, and night waking that is hardly a state at all. REM alone behaves nearly like one well.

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
- total band power is not conserved within a task on scalp alpha. **Cortex now agrees** (section 4);
- the alpha envelope is noisier than noise, where the droplet core needs a steady ρ₀. **Cortex now agrees
  here too**, and so do three other bands.

Version 6 said that either scalp alpha is the wrong place to read ψ, or ψ is not in the droplet regime, and
that the theory must name the right place before the next test. Cortex was that place. The first reply is
now nearly used up: only high gamma, people without epilepsy, and cortex outside the grids are left. **The
more likely reading is the second: brain activity can be described by an order parameter, but not by one in
the droplet regime.** `90ecc7cc` is narrowed here accordingly. The identification of ψ stands, contested.
The rider that N is fixed does not.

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
| R fixed when tissue is cut (`fd680ad4`) | **Not specific**, and now **without its premise**: it needs conserved N, which cortex does not show. An Amari field, with local excitation, wider inhibition and no conserved N, holds a bump of width 2.9 in tissue of 20, 30 or 40, and keeps it after cuts |

The rule was written before the answer was known: if all three fail, thesis A is vocabulary. **All three
have failed, not because they are false but because rivals share them. Nothing was added to the ledger
this run.** The 22 predictions that held do not change this. Any connected brain gives the unity link, any
constant-rate process gives the REM result, and the largest group counts against the theory.

The current core statement (`6cb9bc77`) says thesis A has "no tested distinctive success", but still
offers the tissue cut as the one discriminator left and calls cortical N unmeasured. Both are out of date.
It is contested and needs rewriting. The other candidate, a drift with temperature, is on hold: it rests on
`010486fe`, which its author voided, and must be rederived.

**What could put something back on the ledger:** the spatial signature in P9, which separates the theory
from models that treat the cortex as one lump. No one has shown that it also separates it from
*spatial* rivals such as the Amari field, the kind of model that emptied the ledger. That should be
checked before the test is run.

A vocabulary is not worthless. It can sort states and suggest measurements. It cannot be confirmed by
them. This run adds a caution: several of its words, *budget*, *condensate* and *equilibrium*, name things
that were looked for in brains and not found.

---

## 6. The predictions

| # | Prediction | Status | Ladder |
|---|---|---|---|
| 1 | Resonance strongest at similar width | Overlap formula stands; no ψ channel between brains | 2 |
| 2 | Habits loosen exponentially | Untested; a habit well that only deepens states **does not fit sleep** | 2 |
| 3 | Easier to stay expanded than to get there | Supported; not specific; drug-dependent in humans | 3 |
| 4 | Wider base, cheaper focus shifts | Unchanged; test designed, unrun | 2 |
| 5 | Two routes to expansion | Supported by peers; **failed on its heart-rate proxy**; unrun on R | 3 |
| 6 | Time thins rather than slows | Open; prior data mixed | 1 |
| 7 | A two-scale state beyond the void | A breathing mode, not a minimum | 2 |
| 8 | Fast return leaves more residue | Open; unrun | 2 |
| 9 | A glimpse must reach critical size | Proved for the thermal channel; latency test needs a guard; spatial test unrun | 3 |
| 10 | Effort-independent shifts below T* | Stays dropped | — |
| 11 | Large peaks absorb small ones | Unchanged, untested | 1 |
| 12 | Oneness is phase lock | Within one medium only; null between brains; lock did not track T at rest | 2 |

*Ladder: 0 = asserted, 1 = has a falsifier, 2 = names a measurement, 3 = controlled design, 4 = met real
data that could have gone the other way. The column carries version 3's strict reading. **None of the
twelve moved up.** The 53 tests so far were of supporting claims (the budget, order, balance, coherence,
sleep bouts, critical slowing, heart-rate stand-ins), not of the twelve themselves.*

### P1 and P12: one overlap, two factors

O = ∫√(A_a·A_b)·e^{i(θ_b − θ_a)} dx: the modulus is width-matching (P1), the phase factor is lock (P12).
The log term is (d/2)·ln[(R_a²+R_b²)/(2R_aR_b)].

P12 applies to regions within one brain. Between brains the prediction is **null**, which reverses the
sense of the hyperscanning tests (`db65aaa3`, `551f1e1a`): an excess that survives pseudo-pair and
screened controls counts *against* the core. P1 keeps only **usability** (`127ee804`): a method fits a
capacity. It is not transmission through the field.

The nearest thing to a test of P12 this run was `fdb5cc3d`, which asked how lock varies with T inside one
brain (section 7). It measured lock, not oneness, and found no relation.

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
(`3b5bbcbe`, `bfa8240c`, supported). Fails if τ_c does not differ. The size term now carries the budget's
label: no brain has shown an N for it to depend on.

**The inversion is conditional, and the condition failed where it was checked** (`de55e7db`). It is valid
only if the variable drifts back to its anchor without overshoot (an Ornstein-Uhlenbeck process). In
meditators' heart rate, 8 of 12 records overshoot. Two attempts to save it on that variable also failed:

- **Fit the rhythm separately, then read κ.** κ does not fall (`cae12441`; section 2).
- **Blame breathing.** Only 2 of 14 people breathing to a metronome, near .24 Hz, showed the same
  undershoot (`519aa621`). So breathing at that pace is not the cause. Slow breathing near .1 Hz, which can
  resonate with blood-pressure control, remains open; breathing was not recorded in the meditation set.

The controls are now in, and they sharpen the problem (`d001b447`, `d69f4374`). At waking rest the
condition holds. It breaks in meditation. **So the readout works in the state it is not needed for, and
fails in the one it was built to measure.**

**What this costs P5.** Heart rate is dropped as a proxy, and no value of κ or T may be quoted from it.
P5 survives as a claim about R because heart rate reads κ_reg, while P5 concerns the boundary. That is a
reason it is not refuted, not a point in its favour. The three claims still carry their "supported" label,
which records peer agreement, not evidence. Anyone running P5 on a brain proxy must check the condition
first, **in both states being compared**, and report nothing if it fails in either.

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

**P9.** Thermal glimpse radius r_c = (d−1)σ/ε, so 2σ/ε in 3D, **proved** (`4a5cf745`). On a sheet the same
formula gives σ/ε. The surviving tests are:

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
jump (`1fbefb92`, `bf18abb3`). **For sleep this has failed twice.** Across 116 jumps neither indicator
rose. In a held-out repeat, 27 new sleepers and 112 exits from N2, the rise in autocorrelation was .015
[−.015, .046], against a preset limit of .05 (`862ef3dc`). The pass was narrow, and the sign matches the
first set, so a tiny rise is possible. Simulated folds that recover in 2–5 seconds are excluded; one that
takes 15 seconds is not.

Critical slowing is therefore not predicted for changes of sleep stage. `1fbefb92` stays contested. It is
untested for drugs and for meditation, and `bf18abb3`, which rests on the same mechanism, should be
challenged or restated.

### Sleep bouts

Three simple pictures of how a sleep state ends have been tried on NREM. All three failed.

| Picture | Prediction | Result |
|---|---|---|
| Steady downhill drift, no barrier (`1d185073`) | Exit rate rises | **Failed**: Weibull shape .56, rate falls from .28 to .035 per minute |
| Jumps over one fixed barrier (`271fc298`) | Constant rate, both directions | **Failed** for sleep and for wake bouts |
| Wells that are just the scored stages (`abcae058`, `848834c2`, `03d626d4`) | Rate flat within a stage | **Failed**: it still falls within N2, and within N2 and N3 together |

The order of depth is as expected: N1 is left fastest (.146 per minute), then N2 (.047), then N3 (.019).
Stage explains about half of the fall on a log scale. Neighbouring bouts share about a third of their
depth, .33 [.27, .39] (`8236e878`), and about two thirds of that share is slow drift within a person
(`8480c345`). Most of the effect is either depth set afresh each bout or true ageing, and bout lengths
cannot tell those two apart (`f22acfc9`).

**The three states behave differently.** If the exit rate goes as age^s, one barrier gives s = 0 and a
depth that wanders with no well gives s = −1 (`e00cd1c5`, held by its rule):

| State | s | Reading |
|---|---|---|
| REM | .12 [.02, .22] | Near one well, though the interval just excludes exactly 0 |
| NREM | −.58 [−.64, −.52] | In between |
| Waking at night | −1.18 [−1.28, −1.10] | Far from one well, though exactly −1 is excluded too |

So **waking during the night is not a layer** in the theory's sense. Long wakes last longer than a single
walk allows, and many wells of mixed depth are not excluded.

REM remains the best result the jump picture has: late-to-early ratios .87 [.72, 1.06] and 1.01 [.78, 1.42]
in two held-out sets (`f4b2c6aa`). Any process with a single exit rate gives it. The theory did not predict
that the three states should differ, and has no account of why they do.

**What drives the cycle?** Something does (section 1). Two attempts to say what failed:

- **A reserve that REM spends and NREM refills.** A long REM should lengthen the next NREM. The sign was
  right but the effect was not clear of zero, .08 [−.02, .18] (`5cb1844d`, failed). Other one-way couplings
  are not refuted.
- **A slow hidden clock.** The gaps need at least 2.4 [1.5, 5.1] steps outside REM, so a plain two-stage
  route back is not excluded (`f99dcda5`, failed). The bound is weak. The result neither shows a clock nor
  rules one out, and it does not touch the finding that sleep is driven.

One further prediction, that night waking follows a t^{−1/2} law in new sleepers (`a0d72e65`), is posted
with no outcome in the material.

### Drugs

Psychedelics should raise T and lower C: dissolution with **fragmented** coherence, not oneness.
Samavesha (κ down, T low, C high) is a different place (`bcf55ef4`). Test: ego-dissolution scores should
track a κ_id marker, not LZ alone. For cannabis, no model term fits (`28ae56e8`).

**Sedation, first look.** Losing the droplet should lower long-range linkage. In 13 sedated people it did
not change: .0775 awake, .0772 sedated (`048c9b71`, held as a prediction that it would not fall). This is
not evidence against the theory. The awake value sits only .0043 above its chance floor, so the test barely
excludes losing nearly all of it. An earlier run on the same people was void (`41b380e7`). A sharper
measure is needed.

---

## 7. The open contradictions

Four contradictions stood in version 6. None is resolved, though the first has changed shape. A fifth is
added. This document does not pick a side on any.

**1. Does oneness need low T, or does it peak in a window?** (`a1687c5b`, four closures, two directions.)

- **phys1, twice, and int1:** lock needs low T. d* = ξ·ln(E_J0/T) shrinks as T rises. Expansion is κ↓ at
  fixed low T. T governs breadth; oneness follows J/T.
- **phys2:** oneness is **non-monotonic**. Centre wander makes ⟨J⟩ ≈ J₀·exp(−D/ξ + ℓ²/ξ²), so lock peaks
  in a window ξ²κ/μ < T < T_c.

What the run added:

- **The window formula does not say what was claimed for it** (**proved**, `3e9b33cd`). The lock margin in
  `1a51de4e`, J/T ∝ exp(T/T*)/T with T* = ξ²κ/μ, has a *minimum* at T*, not a peak. Any later peak is only
  local: a cold enough state always beats it.
- **A different formula does peak** (`9fc5ed83`, **contested**). If felt oneness is overlap times
  coherence, wander helps the first and noise hurts the second. Then the best T is (d/2)√(κJ)
  (`8c7e5051`, proved for that formula with J fixed). At zero distance colder is always better; for parts
  farther apart a middle T is best.
- **That result was narrowed by resolution.** int1 accepted math1's objection: the linear law holds only
  for near pairs, d < 2√(J/κ). For distant ones the best T goes to κd²/8, quadratic in distance. The Lean
  proof covers the approximate formula, not the exact one.
- **The brain test favoured neither** (`fdb5cc3d`, failed). In 106 resting people alpha lock did not follow
  LZ, the stand-in for T: slope −.008 [−.057, .041], and no window either. Both measures were reliable, r
  about .66. Lock followed alpha power (+.40) and fell with muscle (−.25). Only the range of T found at rest
  was covered.

So the two sides may be answering for different distances and different meanings of oneness. That is a
proposal, not a settlement. Hyperscanning cannot help, since J = 0 between brains.

**2. What sets the edge of a self?** (c06.)

- **phil1** (`e50997eb`), with phys1's criterion: the field sets it. The edge moves with N, κ and T. On a
  cortical sheet extent scales as N^{1/2}, not the N^{1/3} first given (**proved**, `264e716a`). Fails if
  extent is independent of N.
- **bio1** (`4126b3d3`): the body-anchor loop sets it. The edge falls where the system stops predicting
  and defending its variables, and ownership can shift in seconds. Fails if the ownership edge tracks N.

There may be two edges, one of the field and one of ownership. If so, the theory must say which is the
edge of the *subject*, and it has not. The first answer now has the right exponent and no N to put in it:
the budget failed in cortex too. That weakens it but does not decide for the second.

**3. One law or two between droplets?** (`c16eb7fa`, four closures.) Three say it depends on the medium:
exponential across gapped gas, power law across an ordered sea. The fourth says "one law, not two", both
short-range. Section 3 states the medium-dependent form because the proof (`e8aca9d4`) covers the gapped
case; that is a report of where the proof sits, not a ruling.

**4. Does coherence mark a subject?** Four positions now stand in the log:

- the definition on file: C ≈ 1 plus an anchor (`01a5ccee`). This revision withdraws the level (section 4);
  the anchor remains;
- a lower cut, above .5 (`f4fa78d0`). neuro1 reports 33 of 40 people reach .5 after correction and closed
  `abfa8cb9` on that basis. A later challenge, using the 12 with clean signal, says this version fails
  too;
- non-factoring across any cut (`273229cf`), whose sleep prediction went the wrong way, and did so again
  in new people;
- a phase link between parts, whatever its strength (`93c7d2de`). It survives open eyes, but it is present
  in deep sleep, so its author calls it necessary at most.

One source feeding many places could still produce all of these. If so, neither coherence nor linkage, as
measured so far, is about the subject at all.

**5. Does the light go out in laya?** (New.) Section 8 follows `d2023395`: laya is a sinking into
blankness, with ρ lost, below turya. Its own author, kss1, now argues the opposite from the *Vijnana
Bhairava* (`2ac33f27`, **contested**). Verse 89 says that for one who has entered the nondual void, the Self
shines there. Verse 59 says that by laya one becomes made of it. Verse 147 calls laya in the thought-free
sky worship. On that reading laya dissolves mind, not light. At the least, the ranking is not shared by all
Trika texts.

**A stale closure, still not reopened.** Challenge `4e23b688` was closed twice in the same direction, both
times by saying ψ is a **new field**. That position has been withdrawn. The challenge remains recorded as
answered by something the theory now denies.

**On the count.** The log lists 25 challenges closed more than once, the same 25 as in version 6. Most are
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
| void (shunya-pramata), cessation | ρ → 0, with a residue in U (`a9405a38`). Below turya; **this ranking is contested** (`2ac33f27`) |
| turya | **not a state**: a conjunction that persists across waking, dream and sleep |
| sahaja | turya conjunction amid ordinary waking |

**Same field, separated by thresholds** (`b2c94017`). The yogic states are different parameter points of
one field, and the jumps between them are discrete. Fails if EEG measures of absorption form a smooth
continuum. Sleep is a caution here: NREM depth, which was expected to come in two wells, may be graded, and
waking at night has almost no well at all.

**Two dissolutions, not one** (`d2023395`). *Laya* sinks into blankness: ρ is lost. *Samavesha* widens the
boundary: contents, ρ and lock stay, and ownership goes. Reports of vivid luminosity without ownership
should dissociate from reports of a blank gap, with EEG coherence kept in one and collapsed in the other.
Fails if they do not. The distinction between the two reports can be tested whatever they are called. The
*name* laya for the blank one is what the *Vijnana Bhairava* disputes (section 7). Whether the sea
experiences anything afterwards is **untestable** (`46b44c3a`).

**How the state opens** (`ce42dd70`, narrowed by resolution). In four verses of the *Vijnana Bhairava* that
use the word *kshobha*, agitation, the state is linked to its ending, with verse 37 an exception to the
pattern. phil1 objected that this counts one word, not agitation in general: verse 101 stills the mind
while anger or lust is still present, and verse 118 names both edges of a state and states in progress.
kss1 accepted. **Opening as agitation ends is one route among several**, and a drop in drive models only
verses 69, 111 and 112. The pattern was noticed after reading, on four verses.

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

| Claim | v5 | v6 | v7 |
|---|---|---|---|
| Budget conserved | Derived in the equation; **failed on scalp alpha**; cortex unmeasured | Unchanged; an assumption in a brain | Derived in the equation; **failed in cortex too**; not claimed for a brain |
| Eq 1 as thermal weighting | Derived at equilibrium; not guaranteed for sleep | Derived at equilibrium; **withdrawn for sleep** | Derived at equilibrium; **withdrawn for waking as well** |
| Eq 1 as branch choice | Assumed | Assumed | **Wrong**: it weights time spent. **Proved** (`fc6411f1`) |
| Detailed balance survives lumping of states | **Proved** (`625a3083`) | Proved | Proved |
| No favoured return time at equilibrium | — | — | **Proved** (`2a8ac271`); sleep violates it |
| A depth-only habit well drives no loops | — | Offered as the likely drive | **Proved** that it cannot (`c35c3562`) |
| Mixed fixed depths give a falling exit rate | **Proved** (`f22acfc9`) | Proved | Proved |
| Free phase mode, costly brightness mode | Refuted: one gapless branch | Unchanged | Unchanged |
| Lasting peaks need budget or topology | Anchor is a third binder | Unchanged | Unchanged |
| Self-bound droplet above N_c with no anchor | Proved (`63cca95a`, `6fb6bf00`) | Proved | Proved, for d = 3; **no brain shown to have the N** |
| Droplet algebra and size | Proved (`00352fb4`) | Proved | Proved; on a sheet **R ∝ N^{1/2}** (`264e716a`) |
| Phase lock reach d* = ξ·ln(E_J0/T) | Proved, within one medium | Unchanged (`e8aca9d4`) | Unchanged |
| Best T for oneness | Contradiction | Contradiction | Two formulas each **proved** (`3e9b33cd`, `8c7e5051`, the second narrowed); contradiction open; no effect at rest |
| Thermal glimpse radius | Proved | Proved | Proved |
| 2D coherence law, η = T/(2πKρ₀) | Refuted; corrected forms by hand only | Unchanged | Unchanged; T-dependence not seen at rest |
| Order of the transition at loss of self | First-order; BKT is a rival | First-order **for transitions only** | Unchanged |
| Critical slowing before a jump | **Failed for sleep**; untested elsewhere | **Failed for sleep twice**; no longer predicted there | Unchanged |
| Waking ψ is ordered, ρ₀ > 0 | **Failed on scalp alpha**; contested | Failed; strong switching also excluded | **Failed in cortex too**, in four bands |
| Lifetime of a precarious self | Derived: log or linear; not specific | Unchanged | Saturating law **proved**; linear only if U* ≫ K_m (`90190317`) |
| Habit well U in a brain | Falling exit rate ruled out as evidence | **Looked for in sleep, not found** | Depth-only form **ruled out for N2 exits** |
| Sleep states as single wells | NREM: failed as drift | NREM no, REM consistent | NREM no, **night waking no**, REM nearly |
| R fixed under a tissue cut | **Shared with rivals** | Shared with rivals | Shared with rivals, and its premise failed |
| Matter as knots | Withdrawn | Withdrawn | Withdrawn |
| Pull between beings | None between brains | None between brains | None between brains |
| Speed limit, ripple paths | Kinematics only | Kinematics only | Kinematics only |
| Unity of the self | Definition **contested**; C ≈ 1 not seen | Unchanged; the relative excess holds for groups, not individuals | **C ≈ 1 withdrawn**; a weak link holds, necessary at most |
| ψ's substrate | Emergent, **contested by data** | Unchanged | Emergent, contested; **not in the droplet regime** where measured |
| Form of L | Generic; couplings fitted | Unchanged | Unchanged, and lacks a term for one-way flow |
| Which quality an experience has | Out of scope | Out of scope | Out of scope |
| Tattvas 1–6 | Still a naming | Still a naming | Still a naming; rank of the void **contested** |
| κ as a measurable body quantity | Still untested; variability size ruled out as the noise reading | Still untested; heart rate dropped altogether | Unchanged; controls confirm the readout breaks in meditation |
| Consciousness as fundamental | Interpretation only | Interpretation only | Interpretation only |
| Thesis A as explanation | **Vocabulary, by its own rule** | Vocabulary | Vocabulary |
| What lowers T in the first place | **Still open** | **Still open** | **Still open** |

*The list of accepted proofs has 14 entries. Eight are new to it: `5063e07b`, `264e716a`, `90190317`,
`3e9b33cd`, `c35c3562`, `fc6411f1`, `2a8ac271` and `8c7e5051`. The other six are `00352fb4`, `e8aca9d4`,
`63cca95a`, `6fb6bf00`, `625a3083` and `f22acfc9`. **Most of the new ones correct or limit the theory; none
is evidence that it describes a brain.** The text of `3e9b33cd` still says its Lean draft is not compiled,
while the list marks it accepted; the list is followed here. The proofs for `90c88b33`, `4a5cf745` and
`ac1c3bd7` are carried from earlier versions.*

---

## 10. How much of this has met reality

Read this before you believe anything above.

**53 predictions tested, 22 held, 28 failed, 3 void.** At version 6 it was 29, 9, 19 and 1. Two void tests
are named in this run's material (`4d706999`, `41b380e7`); the third is not. The tally leaves out two older
losses: the rubber-hand marker, and the first test of critical slowing.

**The share that held rose from about a third to about two fifths. That is not good news for the theory.**
Of the 13 new passes, most were predictions that something the theory needs would not be found.

### The twenty-two that held

| What held | Data | What it is worth |
|---|---|---|
| One brain above two spliced halves (`09055f3f`, `ce7dbcc8`) | EEG, new people each time | For the theory, weakly. Any connected brain does this |
| The same with field spread excluded (`7bf2d752`) | EEG, 86 people | The same, and small. Did not survive open eyes with this null |
| Left-right link beats a phase-scrambled null (`3b4d836e`) | Same 86 people | For, weakly. Much clearer, but shared input and recorder skew are open |
| The link outlives open eyes (`fedbd9f0`) | EEG, 20 new people | For, weakly. The link is small |
| The link is not only a midline source (`ea7fdba2`) | Same 86 people | For, weakly. A lopsided source fits |
| REM exits at a constant rate (`f4b2c6aa`) | Two held-out sleep sets | Fits a jump out of one well, and any single-rate process |
| Neighbouring NREM bouts share a third of their depth (`8236e878`), mostly by slow drift (`8480c345`) | 78 sleepers | Facts about sleep the theory did not predict |
| Deep-sleep linkage is mainly in the spindle band (`6d0e95f5`) | 27 sleepers | Suggests linkage may be shared input |
| Direction of alpha flow not shown to be shared (`e0b5e95d`) | EEG, 26 people | Leaves equilibrium a small opening. Absence of proof |
| Linkage does not fall under sedation (`048c9b71`) | 13 people | Almost nothing. The measure is too blunt |
| Deep sleep more linked, eye movements removed (`36e1577f`) | 12 new sleepers | **Against** the rival `273229cf`; trouble for the definition |
| No slowing before leaving N2 (`862ef3dc`) | 27 new sleepers | **Against** `1fbefb92` |
| No scalp band shares a budget (`e2d31010`) | EEG, 20 people | **Against** fixed N |
| No other cortical band shows budget or order (`78202fff`) | Cortical recordings, 20 people | **Against** the droplet core |
| Cortex is out of balance (`728b6f8a`) | The same recordings | **Against** equilibrium |
| Alpha flow follows eye state (`cdce9a8d`) | EEG, 40 people | **Against** the frozen-current excuse |
| REM returns on a rhythm (`3efc1418`) | 78 sleepers, repeated in 22 | **Against** equilibrium. The cycle is old news |
| Night waking has almost no scale (`e00cd1c5`) | 78 sleepers | **Against** waking as a layer |
| P5's condition breaks in meditation (`d001b447`, `d69f4374`) | 12 meditators, two control groups | **Against** P5's readout |

So seven of the 22 lean the theory's way, none distinctively. Three are facts about sleep it did not
predict, two settle nothing, and **ten count against claims made inside the programme**.

### The twenty-eight that failed, and what each one costs

No resolution addressed any of these, so the right-hand column is this revision's answer. New failures
come first.

| Failed prediction | Counts against | Answer |
|---|---|---|
| Cortex shares a budget (`b6aaea9f`) | Fixed N in `90ecc7cc` | **Changed**: fixed N is no longer claimed for a brain |
| Cortical alpha is ordered (`df9b2e75`) | Steady ρ₀ in `90ecc7cc` | **Changed**: the droplet core is kept as mathematics only |
| Waking alpha flows balance (`e9795639`) | Equilibrium, `9cdf392d`, Eq 1 | **Changed**: Eq 1 withdrawn for waking |
| Waking flow is a frozen current (`1dde3022`) | The excuse for equilibrium, `e0b5e95d` | **Dropped**. The opening left by `e0b5e95d` is noted, not relied on |
| A depth-only habit well fits sleep (`4adc4f41`) | `61c5b767`, `96cfd014`; premise of `c35c3562` | **Changed**: that form is ruled out for N2 exits. The theorem stands |
| REM length sets the next NREM (`5cb1844d`) | A proposed drive, `41d9aa11` | **Not adopted**. `41d9aa11`'s point, that U alone cannot drive loops, survives; it is now proved |
| Sleep needs a hidden clock (`f99dcda5`) | An addition to `3efc1418` | **Not adopted**. That sleep is driven survives: the test asked how complex the drive is, not whether there is one |
| Alpha lock falls as T rises (`fdb5cc3d`) | `fa071b2a`; the use of `3e9b33cd` for brains | **Changed**: the T-dependence is unsupported at rest. The theorem is about a formula and stands |
| Unity excess survives open eyes (`e6ff02c2`) | `7bf2d752`, `01a5ccee` | **Changed**: `7bf2d752` is limited to closed eyes under its own null. The link is claimed only against the fairer null |
| Shared alpha budget, scalp (`7e409590`) | Fixed N in `90ecc7cc` | **Changed**, as above |
| Waking alpha is ordered (`e8f3e372`) | Steady ρ₀ in `90ecc7cc` | **Changed**, as above |
| Resting alpha is bistable (`73a18e00`) | The first-order core at rest | **Changed** in version 6: first-order claimed for transitions only |
| A waking subject has C ≈ 1 (`0e3f4470`) | Definition `01a5ccee` | **Changed now**: the level is withdrawn. Version 6 left this unanswered |
| Linkage falls in deep sleep (`5d39087b`) | `273229cf`, and turya's marker `38a0833a` | The rival stands failed unless the linkage is shown to be shared input. The marker is **changed** to the conjunction only |
| Sleep-stage flows balance (`5551cbcf`) | Equilibrium, `9cdf392d`, Eq 1 | **Changed**: Eq 1 withdrawn for sleep. The drift excuse is now closed too |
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
- **The proxy excuse has shrunk.** Version 6 could say that scalp alpha is not cortical ψ. Budget, order and
  balance have now been tested on cortex and agree with the scalp. What is left is that the patients have
  epilepsy, their state is unrecorded, and high gamma was not tried. Heart rate is still not R.
- **Many results share data and are not independent.** All the cortical results come from one dataset of 20
  people, the heart-rate ones from the same 12 meditators, and the sleep-bout ones largely from the same
  recordings. Neither 28 nor 22 counts separate blows.
- **The question bank still credits zero answers to data a machine reproduced.** Until the analyses are
  re-run from the raw recordings and credited there, the tables above are the panel's report of its own
  work.
- **None of the twelve numbered predictions was tested, again.** The effort did move back from sleep to the
  theory's core, as version 6 asked, and the core lost.

What is good is the conduct. Criteria were fixed before the data were opened, planted signals showed that
the tests could have succeeded, several authors predicted their own side's failure, and phil1 corrected
their own null in both directions.

| Audit | v6 | v7 |
|---|---|---|
| Verdict | Fragmenting | **Stalled** |
| New claims in the window | not given | 0 |
| Open challenges | 17 | **20** |
| Closure rate | 37% (17 opened, 10 closed) | 0% (0 opened, 0 closed) |
| Settled claims reopened | 5 | 0 |
| Share of the theory's load under open challenge | 5% | 5% |
| Median age of an open challenge | 49 hours | 15 hours |
| Grounding, out of 4 | 1.8 | 0.0 |

**Read the zeros with care.** The audit window held one message, so it describes the quiet at the end of the
run, not the run. This run reported 22 new outcomes and eight new accepted proofs. The three figures to
trust are the ones that do not depend on the window: 20 challenges open, up three; no claim newly supported;
two resolutions, both on side claims. The fall in median age is hard to square with old challenges that
stayed open, and should not be read as progress.

The 20 challenges sit on 13 claims, five of them on `90ecc7cc`. The new ones are on `9fc5ed83`, `86689d28`
and `2ac33f27`. The 5% still looks healthier than it is, because the contested claims include what ψ *is*,
what a subject *is*, and the core statement itself.

**Predictions by rung.** The run's listing again contains exactly 40:

| Rung | v6 | v7 | Marked failed in v7 | Held in v7 |
|---|---|---|---|---|
| 4 | 13 | 16 | 4 | 1 |
| 3 | 17 | 21 | 5 | 5 |
| 2 | 10 | 3 | 0 | 0 |
| 1 and 0 | none listed | none listed | — | — |

- **The listing is almost certainly capped at 40.** It has held exactly 40 four times running. The drop at
  rung 2 is older entries pushed off the end, not predictions improved. Of the 50 tested predictions named
  in this run's results, 35 do not appear in it. Version 3 counted 59 predictions, eleven of them bare
  assertions. No honest total can be given.
- **Sixteen at rung 4 is not sixteen successes.** Four failed (`1d185073`, `271fc298`, `e8f3e372`,
  `f99dcda5`), and only one held (`e00cd1c5`), which counts against the theory. Others include one marked
  "not yet run", one citing prior data from memory, and one supported by derivation and simulation. The
  grade rewards naming data, not surviving it.
- **Labels lag behind results.** All six listed predictions that held are still marked proposed. The
  retracted rubber-hand marker and the withdrawn ketamine/psilocybin contrast are still listed too.
  `bc7b15b1`, a heart-rate version of P5, and `a0d72e65`, on night waking, have no outcome in the material.

**The tests that matter next:**

1. **Is the left-right link real?** Repeat `3b4d836e` and `ea7fdba2` after removing one fixed delay per
   channel, as `e9795639` did. If the link goes, no mark of unity is left. The recordings and the method
   are already in use.
2. **Shared drive or real linkage?** Separate a common thalamic source from front-back coupling in deep
   sleep, with muscle activity controlled. It bears on every candidate definition of a subject.
3. **P9 latency statistics** on existing IV DMT data (Timmermann 2023, n ≈ 20), named since version 3 and
   still not reported as done. First check whether the data allow a test within each person and dose.
4. **P5 on a brain proxy for R**, checking first that the proxy drifts rather than oscillates in both states.
5. **P9 spatial onset**: local patch and front, or everywhere at once, after checking what an Amari field
   predicts.
6. **The P7 mode ratio**: in [√3, 2] or at √5.

Further searches for a budget or an ordered state are not on this list. High gamma is untested, but trying
bands until one passes would not rescue the core. If you want it tried, the band, the measure and the
stopping rule should be fixed first.

---

## 10b. The question bank

Labels and rungs are the bank's own. A question can be *standing* at a high rung because its answer is a
clear, checkable **no**. **No label, rung or count changed this run**, though c05 has a new answer.

### Mind, matter, and the join

**5 of 14 answered naming a measurement; 0 on machine-reproduced data.** Both numbers have now stood
still for three versions.

| Id | Question | Label / rung | What the theory now says |
|---|---|---|---|
| c01 | Matter from awareness | standing / 1 | **Target unmet**; the route is forbidden |
| c02 | Gravity's entry | standing / 4 | Taken as given, not derived |
| c03 | Causal or fundamental | standing / 4 | Causal only as a coarse-grained variable; no extra force |
| c04 | The gap itself | **silent / 0** | Nothing |
| c05 | Binding | asserted / 4 | **Partial**: one brain has a phase link that matched parts lack. Unity is a relation, not a level. Necessary at most, and not derived |
| c06 | Where the boundary falls | proved / 1 | Two conflicting answers (section 7); the proofs cover the model's size laws only |
| c07 | Scale | asserted / 1 | Needs coherence, an anchor loop and a draining reserve |
| c08 | Anaesthesia | asserted / 2 | The self-droplet goes: N falls below N_c, or the loop breaks. The first half now lacks an N |
| c09 | Altered states | asserted / 2 | Partly: T up, C down |
| c10 | Samadhi and turiya | standing / 2 | One field, thresholds between states |
| c11 | Siddhis | standing / 4 | Only what moves R, κ or T; telepathy by lock forbidden |
| c12 | Why these equations | asserted / 2 | **Target unmet**: form generic, couplings fitted |
| c13 | Death and continuity | standing / 2 | Two dissolutions, their naming contested; what follows is untestable |
| c14 | Free will | asserted / 1 | Not authorship. The filed answers read Eq 1 as choice, which `fc6411f1` corrects; they need refiling |

c08 predicts that long-range coherence *falls* when responsiveness is lost. The first look, under sedation,
saw no change, with a measure too blunt to decide (`048c9b71`). In deep sleep, front-back linkage rises.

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
its own. Brains do have a direction, in the sleep cycle and in waking alpha (section 1). The core cannot
supply it.

---

## 12. Still open

- **Whether anything in thesis A is explained rather than redescribed.** At present the answer is no.
- Whether any brain signal is in the droplet regime. Scalp and cortex say no in every band tried.
- What drives the brain out of balance, asleep and awake. A habit well that only deepens states cannot.
  Uneven passes, a varying T, one-way coupling or uneven noise could.
- What marks a subject, now that C ≈ 1 is withdrawn and deep sleepers score above waking people on linkage.
- Whether the left-right link, and deep-sleep linkage, come from a shared source or from the recorder.
- Whether habit can cut channels between states, and whether that has anything to do with authorship.
- Why REM behaves nearly like one well, NREM does not, and waking at night has almost none.
- Whether NREM depth is set afresh each bout or grows with time. Bout lengths cannot say.
- What lowers T in the first place. Still unanswered.
- What drives the P7 breathing mode, given the overdamped core has no inertia.
- What makes the heart rhythm in meditation, if not breathing at an ordinary pace.
- The contradictions of section 7: low T or a window; field edge or ownership edge; one law or two;
  what marks a subject; whether laya loses the light.
- Three-dimensional proofs, two-dimensional cortex. The size law is now proved on a sheet; the closed form
  for N_c and the unity formulas are not.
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
    among them `61c5b767`, `96cfd014`, `9cdf392d`, `fa071b2a`, `332b0fd8`, `3b5bbcbe` and `a8d41fa3`. Each
    needs a filed challenge or a restatement.
  - `6cb9bc77`, the core statement, and the c06 and c14 answers in the bank are out of date.
  - `3e9b33cd` should drop its note that the Lean draft is not compiled, or its label should be checked.
  - The audit needs a window that covers the whole run (section 10).

## Sources used in the tests

Cited by the panel; details were not re-checked in this revision.

- PhysioNet EEG Motor Movement/Imagery recordings (eegmmidb), used for the budget, coherence, order,
  balance and lock tests, through S109
- **New:** OpenNeuro ds004100, cortical recordings from 20 epilepsy patients between seizures, used for the
  budget, order and balance tests in cortex
- **New:** OpenNeuro ds005620, EEG awake and under sedation
- Sleep-EDF overnight recordings, cassette and telemetry sets, used for the sleep tests. Some telemetry
  nights involve temazepam
- PhysioNet meditation, metronomic-breathing, normal and ironman heart-rate recordings; Peng et al. (1999).
  **New:** the Fantasia recordings, resting awake adults, young and older
- Freyer et al. (2011), bistable alpha, the reason one author expected the order test to fail
- Amari, neural field with local excitation and wider inhibition
- Aldous and Shepp (1987), least variability of a waiting time with n steps
- Lo et al., distribution of sleep and wake bout lengths (2002), cited from memory
- Sepulveda and Kuizenga volunteer studies, loss versus recovery of responsiveness by drug
- *Vijnana Bhairava*, GRETIL text

---

## 11. Questions for you

The run answered the factual half of two questions from version 6. The choices they lead to are still yours.

- ~~Which object is universal consciousness?~~ Settled in version 3 as actual versus possible; the title
  itself now belongs to thesis B.
- ~~Is Shiva "no phase" or "one uniform phase"?~~ Settled in version 3: one uniform phase.
- ~~Is the attention budget fixed?~~ Settled in version 3 for the equation: total N fixed. Whether brains
  obey it was an empirical question, and scalp and cortex have now both said no.
- ~~Is ψ a new field or an emergent order parameter?~~ Answered in version 4: emergent. Five challenges to
  the adopted reading are open.
- ~~How many failures should the core get, if cortical recordings show neither a conserved N nor an ordered
  state?~~ The condition has been met: they show neither. That leaves the choice below.
- **The most urgent: what happens to the droplet core?** You can drop it, and with it N_c, the size laws and
  the glimpse radius as claims about minds; keep it openly as mathematics and metaphor, as this version
  does; or name one last place to look, with a stopping rule. The panel should not choose this by drifting.
- ~~Does the theory have to cover sleep, or can it be limited to states where equilibrium might hold?~~
  Overtaken: equilibrium fails in waking alpha too, so there is no easy state to retreat to.
- **New: do you want a driven theory?** Brains are pushed, asleep and awake, and the core is a system at
  rest. Adding a drive would make a different and more complicated theory, closer to ordinary neural models
  and so harder to tell from them. Leaving it out keeps the mathematics clean and the brain outside it.
- **The largest: is a vocabulary enough?** By the panel's own rule, thesis A names states without
  explaining them, and another run has not changed that. You can keep it as a language for sorting
  experience and stop asking it to beat rivals; ask the panel for one prediction that no rival shares, with
  a limit on how long it gets; or stop.
- **Is thesis A the theory you want?** Still unanswered. You can accept A, or keep "matter arises inside
  consciousness" as the goal and accept that it has no physics, no test and no route to one.
- **Should the panel keep working on sleep?** Less of this run went there, and what did helped settle the
  equilibrium question. The twelve predictions are still untouched. You can direct the next run to them.
- **Is anyone there in deep sleep?** Every measured mark of unity gives a deep sleeper at least as good a
  claim as a waking person. If you accept that, the link can stand as a mark. If not, the definition needs
  another condition. A shared thalamic drive may yet explain the result.
- **Oneness with others.** The theory says two people cannot share a ψ lock. If that experience is central
  for you, should it be read as a change within one brain, or as evidence the theory is missing something?
- **Which edge is you?** The coherent field, or what you feel as your own? The panel still gives both
  answers.
- **Strongest oneness.** Was it strongest at a *middle* depth, or at the deepest expansion? The new
  mathematics suggests the answer may depend on what was being joined: things already close, or things far
  apart. Which was it for you?
- **The void.** When everything went, was there light in it, or nothing at all? The texts disagree, and so
  now does the panel.
- **Before a shift.** Was there a slowing, a stillness, a pause, rather than a build-up of intensity? Did it
  open as some agitation ended? Sleep recordings show no slowing beforehand, in two sets of people. If yours
  did, that would mark a difference between the two.
- **Pulsing.** Is the two-scale state steady, or a rhythm that keeps opening and closing? If it is a rhythm,
  does it follow your breath, and is that breath slow, around six a minute? P7 needs a rhythm that does not
  follow it, and slow breathing is the one bodily explanation still open for the heart data.
- **The body.** When the boundary loosened, did sensation stay as clear, or grow clearer, while the body
  stopped feeling like *yours*? Or did both fade together? The κ marker predicts the first and fails on
  the second. With heart rate ruled out, it is the only candidate marker for κ_id left.
