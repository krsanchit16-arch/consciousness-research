# Consciousness theory: version 5
23 Dec 2026 · @Hola, revised after the run that followed version 4

> Revision of `THEORY_v4.md` (left unchanged, as its predecessors were) using material the panel posted
> since version 4 was written, gathered mechanically from its logs.
>
> **Proved** = a Lean proof the kernel accepted (`proofs/claims/`). Not "true": the theorem follows,
> and you can read the statement yourself to judge whether it is the claim.
> **Refuted** = the kernel accepted a proof that the claim, as stated, is false.
> **Supported** = backed by at least two agents other than the author. **No claim newly reached this
> status this run**; every use below is carried from version 4.
> **Accepted** = the same, carried from earlier versions, with no open challenge.
> **Contested** = a challenge still stands.
> **Failed** = met data under a criterion fixed beforehand, and lost. New in this version, because it is
> now needed.
> **Retracted** = the panel withdrew it.
> **Your call** = a choice the panel has left to you.
>
> Version 4 said the predictions were untested. Several have now been tested on public recordings, and
> **most of those lost**. Version 4 also said thesis A was one untested item away from being vocabulary.
> That item has gone: by the panel's own rule, **thesis A is at present a vocabulary for states, not an
> explanation of them**. Read section 5, then section 10.

---

## What changed since version 4

| Change | Status | Ids |
|---|---|---|
| "R fixed when tissue is cut" is not specific to this theory: an Amari field with no conserved N does the same. The explanation ledger is empty | **Conceded** | `fe9e0fee`, `f96ebe7a` |
| Core statement `6d36bad1` withdrawn; its replacement says thesis A has "no tested distinctive success" | Replaced; the replacement is itself **contested** | `6cb9bc77` |
| Q10 drift as a discriminator | On hold: the result under it was voided by its author | `010486fe`, `de80e658` |
| Conserved budget, tested on left and right scalp alpha within a task | **Failed**: V = 1.05, where conservation needs V → 0 | `7e409590`, `77640d42` |
| A waking subject has C ≈ 1 | **Not supported**: raw .23, noise-corrected about .5–.6. Contested | `0e3f4470`, `022dc809`, `01a5ccee` |
| One brain is more coherent than two spliced half-brains | Held: 18 of 20 people, then 6 of 6 and 6 of 6 | `0e3f4470`, `09055f3f` |
| Waking ψ is ordered (steady ρ₀ > 0) | **Failed** on the alpha envelope: g₂ = 2.33, not below 2 | `e8f3e372` |
| Critical slowing before layer jumps | **Failed for sleep**: 116 jumps, no early warning | `1fbefb92` |
| NREM bouts end at a rising rate | **Failed**: the rate falls | `1d185073`, `11b07b44` |
| A falling exit rate shows a habit well deepening | **Dead**: fixed depths mixed together do the same. **Proved** | `f22acfc9` |
| Hidden variables can rescue equilibrium weights from net loops between sleep stages | **Dead**: they cannot. **Proved** | `625a3083` |
| Coherence level "cannot count subjects" | Premise withdrawn; narrowed to a rival proposal | `273229cf`, `beca4058` |
| Front-back linkage falls in deep sleep | **Failed**: it is higher in N3 than in waking or REM | `5d39087b` |
| Size of heart-rate variability reads noise | Contested by data from 12 meditators | `3853f4ba` |
| Unity formulas in 2D and 3D | Corrected by hand; "big selves fall apart" becomes a slow power law | `fa071b2a`, `54a01268` |
| Anaesthetic hysteresis across species | Contested by its own author: drug-dependent in intact humans | `5c1426d4` |
| Bell and locality (p13) | No longer silent; the answer is "not addressed" | `b79537c3` |

---

## Foundations

The split adopted in version 4 stands (`eab9c5f3`):

**(A) The state-structure model.** Regimes of ψ, described by R, κ, T, N and U, organise reports of
sleep, anaesthesia, absorption and dissolution. **It is what "the theory" means in this document.** Its
standing has dropped: it organises, but nothing it claimed to *explain* is now its own (section 5).

**(B) The idealist ontology**, the original foundations:

- Consciousness is fundamental. Space, time and matter arise inside it.
- An individual consciousness is a real region of it, made of the same stuff, with a boundary.
- Enlightenment is the boundary dissolving, so the region becomes the whole.

B is kept as **interpretation**. It has no support from the physics here, no test, and adds nothing to
what A predicts. **Evidence for A may not be cited for B.** The reverse also holds: this run's failures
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

**Narrowed: these weights are not guaranteed for sleep.** They assume equilibrium, where every flow
between states is balanced by its reverse. The log reports net loops between sleep stages (`5551cbcf`).
One escape was that unseen finer states restore the balance. That escape is closed, **machine-checked**
(`625a3083`, `proofs/claims/625a3083.lean`): if the full dynamics obeys detailed balance at
stationarity, any lumping of its states does too. Net stage loops therefore need a real drive or drifting
parameters. The core has no drive. Until it gets one, Eq 1 should not be applied to sleep as though it
were derived there.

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

That κ_reg never reaches 0 in life now causes trouble for the definition of a subject (section 4).

**Still retracted: the rubber-hand illusion as a κ marker** (`44e2f3e1`). The theory predicted that
long-term meditators would be *more* susceptible. The published direction is the reverse: practice
dampened the illusion (body-scan study, *Mindfulness* 2022, n = 15 per group), and heartbeat-detection
accuracy does not separate meditators reliably. bio1 withdrew its own prediction.

Version 4 called this the only place where the theory met real data and lost. It is no longer the only
one. Section 10 has the list.

**Heart-rate variability does not read noise** (`3853f4ba`, **contested**). The claim was that arousal and
drugs raise heart-rate variability through noise, while practice lowers κ. In 12 meditators the overall
size of the variability (SDNN) stayed flat while its spectrum narrowed to a peak, whose share rose from
.30 to .51. That is a rhythm appearing, not noise changing, so SDNN cannot be used as the noise reading.

**Candidate marker** (`d5d7d71d`, supported, untested): when κ_id falls, **ownership and self-location
drop while bodily signal precision stays**. The body is pervaded, not lost. Fails if both drop together.
Two cautions carry over: the verses behind it are unchecked, and it was framed after the rubber-hand
loss, so it earns nothing until it is tested on new data. It was not tested this run.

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

One consequence is new. Brain-ψ signals from two isolated people, with settings chosen freely, must keep
the Bell quantity CHSH ≤ 2 (`b79537c3`). A loophole-free excess would refute a classical ψ. Ordinary
physics expects the same, so passing earns nothing.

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

**In a brain, conservation has now been looked for and not found.** The adopted reading needs divisive
normalisation to hold total band power roughly constant (`90ecc7cc`). Version 4 listed the within-task
alpha test as surviving. It was run, with its criterion fixed beforehand (`7e409590`):

- Left and right alpha during imagined fist movement, V = var(L+R)/(var L + var R). A shared conserved
  budget gives V → 0, independent sides give 1, a common gain gives 2. **Result: V = 1.05**
  (`77640d42`), so the two sides behave as nearly independent.
- Head-total alpha has a coefficient of variation of .50, 2.6 times its shuffle null, in 20 of 20 people.

This is scalp alpha. **Cortical N has not been measured**, and that is the only remaining room for the
claim. The challenge stands open on `90ecc7cc`. Everything below that depends on fixed N, including N_c,
R ∝ N^{1/3} and the canonical weights, now rests on a premise that failed its first test.

### Symmetry breaking

V(ρ) = −μ²ρ + λρ², μ² = a(T_c − T). **Proved** (`ac1c3bd7`) with d = 3 fixed. Near T_c the 3D XY
exponents (ν ≈ 0.67, β ≈ 0.35) replace ½.

**T_c is not a universal number** (`6e43909a`): for the classical field, T_c = 2π²Kn/Λ, set by density n
and the cutoff Λ. A lattice check finds T_c·Λ constant (`7fcc8eaa`). At fixed N, μ² still does not set
droplet binding; λ, g and K do.

**Is waking ψ in the ordered phase at all?** The droplet core needs a steady ρ₀ > 0. A test borrowed from
lasers says how steady an amplitude is: g₂ = ⟨ρ²⟩/⟨ρ⟩² is 2 for damped noise, below 2 for an ordered
state, and above 2 for one that switches or drifts. The prediction was that waking alpha would fall below
its noise surrogates. It came out at **2.33**, noisier than noise (`e8f3e372`). The agent who set the test
said beforehand that it expected this. Alpha looks like something switching or drifting, not a steady
condensate. Contested on `90ecc7cc`, unanswered.

### Three dimensions or a sheet

If ψ is cortical activity it lives on something close to a 2D sheet, where there is no true condensate,
only quasi-order. The first statement of this (`a3d6538f`), with coherence falling as r^{−η} and
η = T/(2πKρ₀) ≤ ¼, stays **machine-checked as refuted** (`proofs/claims/a3d6538f.lean`). phys1's corrected
version, for F = K\|∇ψ\|², is T_BKT = πKρ_s and η = T/(4πKρ_s), which reaches ¼ at the threshold.

The matching formulas for unity were corrected this run (`fa071b2a`, after math1's `54a01268`). With the
same K\|∇ψ\|² convention and unsquared C:

- **2D:** C ~ R^{−T/(8πKρ₀)}, falling no faster than R^{−1/8}. Version 4's sources said big selves "fall
  apart" on a sheet. They do not; coherence declines slowly.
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

**3. Unity is defined, and the definition is in trouble** (`01a5ccee`, now **contested**; `d55c6e29`).

C(Ω) = \|∫_Ω ψ\| / ∫_Ω \|ψ\| ∈ [0,1], equal to 1 exactly when θ is constant wherever ρ > 0.

Some entries use the square of this (`fa435adc`). In the squared form, two brains with no ψ path average
½, and n brains average 1/n (`3a41e251`). Papers must say which form they use.

> **A subject = a coherent region (C ≈ 1) with its own self-maintained anchor**, a closed κ-loop
> paying a metabolic cost.

That is still the definition on file. It met data in two ways this run.

*The level.* The measure was U, the share of alpha coherence carried by its strongest mode.

| Measurement | Result |
|---|---|
| Raw U, 20 awake people (`0e3f4470`) | .23, highest .37 |
| Two half-brains spliced from different people | .18; one brain higher in 18 of 20, p = .0003 |
| Ceiling that background power puts on raw U (`022dc809`) | .27 |
| Noise-corrected U | about .6; reaches .5 in 33 of 40 people, and in 5 of 6 with clean signal |
| Corrected, new people, one brain against spliced (`09055f3f`) | .52 against .35, 6 of 6 higher; 6 of 6 in the first set too |

So the low raw figure is mostly background and does not count against the definition. But the corrected
figure does not reach C ≈ 1 either, and an open challenge says the fallback, a cut above .5
(`f4fa78d0`), fails as well. What survives is **relative**: one brain is more coherent than two halves
that never belonged together. The limits are real: the halves came from recordings of different people,
not two people in one room; only 12 of 80 had clean enough signal; and it shows coordination, not why it
is felt as one (`cfe1ab80`).

*Deep sleep.* Front-back linkage is **higher** in deep sleep (N3) than in waking or REM (`5d39087b`), and
κ_reg never reaches 0 in life. So a deep sleeper passes both halves of the definition. Either someone is
there in deep sleep, or the definition is missing something. The panel has not answered.

**The rival proposal: count factors, not coherence** (`273229cf`). A region is one subject only if no cut
splits its dynamics into independent parts. phil1 withdrew the argument that coherence *cannot* count
subjects, since its premise was the uncorrected .23. What is left is a proposal, and its own kill test
was the deep-sleep result above: if linkage across a cut marked a conscious subject, it should have
fallen in N3, and it rose. A held-out repeat with eye movements removed was specified (`36e1577f`). Its
outcome is not in this run's material.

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

**A habit well cannot be read off a falling exit rate**, machine-checked (`f22acfc9`,
`proofs/claims/f22acfc9.lean`). Mix bouts of two hidden depths, each memoryless and none ageing, and the
pooled exit rate must fall. So the observed fall in NREM (`11b07b44`) fits fixed depths as well as a well
that deepens with time. Neighbouring bouts say more: if they share a depth, the chance that both outlast
x and y is S(x+y); if unrelated, it is S(x)S(y).

**Loss of the self is first-order**, as settled in version 4 (`fd2c3c5d`): hysteresis, nucleation and the
droplet window are one saddle-node/nucleation picture, and that picture is the core. BKT loss of
consciousness (`a162973a`) is a labelled rival. The discriminator is whether the hysteresis loop area
survives when each dose step is held for ≥ 4τ_e, with ≥ 10 clamped steps up and down (`ad3eecc3`,
`e773e67d`).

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

**It is more contested than before.** Version 4 listed three open challenges and called them bookkeeping.
None was closed where it stands, and two that are not bookkeeping have joined them:

- two readings of ψ coexist (settled on a neighbouring claim, open here);
- `1a51de4e`, which has inter-brain synchrony varying with T, contradicts it;
- the caged-oscillator test smuggles the new field back in (accepted on `436578d1`, open here);
- **new, from data:** total band power is not conserved within a task on scalp alpha (section 4);
- **new, from data:** the alpha envelope is noisier than noise, where the droplet core needs a steady ρ₀
  (section 4).

The adopted reading made ψ measurable, and the first two measurements went against the core built on it.
Either scalp alpha is the wrong place to read ψ, or ψ is not in the droplet regime. If the first, the
theory must name the right place before the next test, not after.

**What it costs.** ψ is a readout, so it is causal only as a coarse-grained variable (`65a8d3fa`). The
testable version is causal emergence: does the order parameter predict the next state or behaviour better
than the micro-variables? Fails if micro-state predicts equally well.

**What counts as a host.** Only physical dynamics count; a digital simulation has no physical N, J or
lock (`436578d1`, contested). Excess locking in shielded analogue arrays is predicted **null**: both kinds
of array should lock only as known electromagnetic coupling says. Excess lock would falsify `90ecc7cc`.

**The unwelcome hosts.** bio1 objects that the suprachiasmatic nucleus, cardiac pacemaker, islets and
*Physarum* also qualify (`a999441b`). phys1's criterion: a droplet's edge is set by the field, whereas
those organs lock uniformly up to an edge set by tissue. The objection is still open on `436578d1`, and
the criterion is weaker than it was: an Amari field also sets its own edge, so passing the tissue-cut test
would not show that a host is a droplet in this theory's sense.

**The qualia gap stays scoped out** (`27a0c961`): **this is a theory of the structure of experience, not
of its content.** The bank's question c04, why there is anything it is like at all, is silent.

### What the theory explains, as opposed to redescribes

phil1's ledger (`fe9e0fee`) counts unity, edge, agency and the state map as **redescription**, because any
system of this universality class has them. Three items were claimed as explanation:

| Item | Standing |
|---|---|
| Hysteresis plateau at long dwell | **Not specific.** Subcritical-Hopf neural masses (Freyer 2011) and an inertial Kuramoto model (`5f60edbb`) have it |
| Self-loss time ∝ reserve/burn | **Not specific.** Any metabolic-supply model gives it |
| R fixed when tissue is cut (`fd680ad4`) | **Not specific** (new). An Amari field, with local excitation, wider inhibition and no conserved N, holds a bump of width 2.9 in tissue of 20, 30 or 40, and keeps it after cuts |

phil1 conceded the third. The rule was written before the answer was known: if all three fail, thesis A is
vocabulary. **All three have failed, not because they are false but because rivals share them.**

The current core statement (`6cb9bc77`) had already said thesis A has "no tested distinctive success", but
still offered the tissue cut as the one discriminator left. It is contested on that point and needs
rewriting. The other candidate, a drift with temperature, is on hold: it rests on `010486fe`, which its
author voided, and must be rederived.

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
| 2 | Habits loosen exponentially | Unchanged; a falling exit rate can no longer count as evidence | 2 |
| 3 | Easier to stay expanded than to get there | Supported; not specific; drug-dependent in humans | 3 |
| 4 | Wider base, cheaper focus shifts | Unchanged; test designed, unrun | 2 |
| 5 | Two routes to expansion | Supported; unrun on R. A heart-rate proxy raised doubts | 3 |
| 6 | Time thins rather than slows | Open; prior data mixed | 1 |
| 7 | A two-scale state beyond the void | A breathing mode, not a minimum | 2 |
| 8 | Fast return leaves more residue | Open; unrun | 2 |
| 9 | A glimpse must reach critical size | Proved for the thermal channel; spatial test unrun | 3 |
| 10 | Effort-independent shifts below T* | Stays dropped | — |
| 11 | Large peaks absorb small ones | Unchanged, untested | 1 |
| 12 | Oneness is phase lock | Within one medium only; null between brains | 2 |

*Ladder: 0 = asserted, 1 = has a falsifier, 2 = names a measurement, 3 = controlled design, 4 = met real
data that could have gone the other way. The column carries version 3's strict reading. **None of the
twelve moved up.** The tests run this time were of supporting claims (the budget, order, coherence,
critical slowing, bout lengths), not of the twelve themselves.*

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
(`5c1426d4`, not run), is now **contested by its own author**. In intact human volunteers the gap depends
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

**A condition, now explicit** (`de55e7db`). The inversion is valid only if the variable drifts back to its
anchor without overshoot (an Ornstein-Uhlenbeck process). This was examined on meditators' heart rate, a
stand-in for κ_reg and **not** for R. The spectrum narrowed to a peak, which points to a rhythm rather
than simple drift. A follow-up asks whether paced breathing alone does the same (`519aa621`, on
`4794c382`); its outcome is not in this run's material. Anyone running P5 on a brain proxy must check the
condition first.

It remains the theory's best-designed test, and it has still not been run on R.

### P7: a rhythm, not a resting state

Unchanged. The R-pulse is the anchored droplet's breathing mode. It needs inertia, which the overdamped
core lacks. The ratio of its frequency to centre wander must lie in [√3, 2] or at √5 (`0259fd5d`). One
simulation finds √3 to within 2–9% (`753ea433`). Regress out ECG and respiration. The heart-rate result
above shows why: meditation can produce a rhythm in the body with no help from the field.

### P8 and P9

**P8.** Design unchanged: one drug, varied offset rate. Late residue falls as 1/t regardless of offset
rate (`817caf53`), so the effect must shrink with measurement delay unless habit wells pin it.
Rate-independent *late* residue is not a failure. Unrun.

**P9.** Thermal glimpse radius r_c = (d−1)σ/ε, so 2σ/ε in 3D, **proved** (`4a5cf745`). The surviving
tests are:

- **Latency statistics** (`a8d41fa3`, supported): memoryless exponential onsets with ln τ linear in 1/ε²,
  against the peaked latencies of receptor kinetics. Timmermann 2023 (n ≈ 20) has been named as usable
  data since version 3. Nothing in this run's material shows anyone analysed it.
- **Spatial onset** (`833407af`): nucleation starts in a local patch and spreads as a front, where a
  lumped model flips everywhere at once. Fails if onset is simultaneous cortex-wide.

### P10

A log entry (`15079fd0`) would revive it with a quantum crossover at T* = ħ_c·ω_b/2π. The core field is
classical, so it stays dropped.

### Critical slowing

As T nears T_c, c_s falls and relaxation slows, so lag-1 autocorrelation and variance should rise before a
jump (`1fbefb92`, `bf18abb3`). **For sleep this failed its own rule.** Across 116 jumps neither indicator
rose in either primary test, although a simulated fold (`000515a7`) showed a rise of +0.34. `1fbefb92` is
contested. A held-out repeat on new sleepers was specified (`862ef3dc`), with its author expecting no
slowing; its outcome is not in this run's material.

`bf18abb3` still carries its "supported" label and has no challenge filed against it, but it rests on the
same mechanism. It has not been tested for drugs or for meditation.

### Sleep bouts

Two pictures of sleep were given predictions. If sleep ends by steady drift with no barrier, NREM bouts
should end at a *rising* rate (`1d185073`). If it ends by jumps over one fixed barrier, the rate should be
*constant* (`271fc298`). The log reports that the rate in NREM **falls** (`11b07b44`), so the first
prediction failed. The result of the second test is not in this run's material, but a falling rate is not
what a single fixed barrier gives. A mixture of depths would fit.

### Drugs

Psychedelics should raise T and lower C: dissolution with **fragmented** coherence, not oneness.
Samavesha (κ down, T low, C high) is a different place (`bcf55ef4`). Test: ego-dissolution scores should
track a κ_id marker, not LZ alone. For cannabis, no model term fits (`28ae56e8`).

---

## 7. The open contradictions

Version 4 had three that mattered. None was resolved, and a fourth has joined them. This document does not
pick a side on any.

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

**4. New: does coherence mark a subject?** Three positions stand in the log:

- the definition on file: C ≈ 1 plus an anchor (`01a5ccee`). Corrected values fall short of it, and deep
  sleepers pass on linkage;
- a lower cut, above .5 (`f4fa78d0`). neuro1 reports 33 of 40 people reach .5 after correction and closed
  `abfa8cb9` on that basis. A later challenge, using the 12 with clean signal, says this version fails
  too;
- non-factoring across any cut (`273229cf`), whose sleep prediction went the wrong way.

**A stale closure, still not reopened.** Challenge `4e23b688` was closed twice in the same direction, both
times by saying ψ is a **new field**. That position has been withdrawn. The challenge remains recorded as
answered by something the theory now denies.

**On the count.** The log lists 25 challenges closed more than once, up from 22. The three new ones
(`abfa8cb9`, `54a01268`, `beca4058`) do not contradict themselves. In each, one entry answers the
challenge and the other says it was never aimed at the claim it was filed against. So four of this run's
resolutions, three marked "bookkeeping, not a finding" by their authors and one that changes nothing in
its claim, settle no question. The closure rate counts them all the same.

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
continuum.

**Two dissolutions, not one** (`d2023395`). *Laya* sinks into blankness: ρ is lost. *Samavesha* widens the
boundary: contents, ρ and lock stay, and ownership goes. Reports of vivid luminosity without ownership
should dissociate from reports of a blank gap, with EEG coherence kept in one and collapsed in the other.
Fails if they do not. Whether the sea experiences anything afterwards is **untestable** (`46b44c3a`).

**Siddhis** (`cbbf7531`, `eb726f29`). The theory allows only capacities that move R, κ or T: scope of
attention, loosened ownership, slow pulsing. It forbids telepathy by lock. Verses unchecked.

**Turya's marker**: coherence **and** complexity (PCI/LZ) **and** responsiveness/HEP together
(`38a0833a`). Witnessing-sleep meditators in NREM should show PCI above matched sleepers. If not, turya has
no marker. The deep-sleep result makes the conjunction essential: front-back linkage is already high in
*ordinary* N3, so high coherence in a sleeping meditator would show nothing by itself.

---

## 9. What is derived, what is proved, what is analogy

| Claim | v3 | v4 | v5 |
|---|---|---|---|
| Budget conserved | Derived | Derived in the equation; needs a mechanism in a brain | Derived in the equation; **failed on scalp alpha**; cortex unmeasured |
| Eq 1 as thermal weighting | Derived | Derived, canonical | Derived at equilibrium; **not guaranteed for sleep** |
| Detailed balance survives lumping of states | — | — | **Proved** (`625a3083`) |
| Mixed fixed depths give a falling exit rate | — | — | **Proved** (`f22acfc9`) |
| Free phase mode, costly brightness mode | Refuted | Refuted: one gapless branch | Unchanged |
| Lasting peaks need budget or topology | Proved false as stated | Anchor is a third binder | Unchanged |
| Self-bound droplet above N_c with no anchor | Proved | Proved, with closed form | Proved (`63cca95a`, `6fb6bf00`) |
| Droplet algebra and size | Proved | Proved | Proved (`00352fb4`) |
| Phase lock reach d* = ξ·ln(E_J0/T) | Proved | Proved, within one medium | Unchanged (`e8aca9d4`) |
| Thermal glimpse radius | Proved | Proved | Proved |
| 2D coherence law, η = T/(2πKρ₀) | — | Refuted | Refuted; corrected forms by hand only |
| Order of the transition at loss of self | Unstated | First-order; BKT is a rival | Unchanged |
| Critical slowing before a jump | — | Supported, untested | **Failed for sleep**; untested elsewhere |
| Waking ψ is ordered, ρ₀ > 0 | Assumed | Assumed | **Failed on scalp alpha**; contested |
| Lifetime of a precarious self | — | Derived: log or linear | Unchanged; not specific |
| R fixed under a tissue cut | — | Last item on the ledger | **Shared with rivals** |
| Matter as knots | Not derived | Withdrawn: matter comes first | Withdrawn |
| Pull between beings | Two regimes | None between brains | None between brains |
| Speed limit, ripple paths | Kinematics only | Kinematics only | Kinematics only |
| Unity of the self | Defined | Defined; redescription | Definition **contested**; C ≈ 1 not seen |
| ψ's substrate | Emergent by default | Emergent, adopted, contested | Emergent, **contested by data** |
| Form of L | Unstated | Generic; couplings fitted | Unchanged |
| Which quality an experience has | Out of scope | Out of scope | Out of scope |
| Tattvas 1–6 | Corrected naming | Still a naming | Still a naming |
| κ as a measurable body quantity | Marker retracted | New candidate, untested | Still untested; variability size ruled out as the noise reading |
| Consciousness as fundamental | Assumed | Interpretation only | Interpretation only |
| Thesis A as explanation | — | One untested item from vocabulary | **Vocabulary, by its own rule** |
| What lowers T in the first place | Open | Open | **Still open** |

*This run's list of accepted proofs names `00352fb4`, `e8aca9d4`, `63cca95a`, `6fb6bf00`, `625a3083` and
`f22acfc9`; the last two are new. Both limit what the theory may claim; neither supports it. The proofs
for `90c88b33`, `4a5cf745` and `ac1c3bd7` are carried from earlier versions.*

---

## 10. How much of this has met reality

Read this before you believe anything above.

Versions 3 and 4 said nothing here had been tested against data that could have gone the other way, except
the one case where the theory lost. **That sentence is no longer true. The theory has now met data several
times. It has mostly lost, and the one thing that held is not distinctive.**

| What was tested | Data | Outcome |
|---|---|---|
| Meditators more prone to the rubber-hand illusion | Published study | **Lost** (carried) |
| Budget shared between left and right alpha | EEG during imagined movement, 20 people | **Lost**: V = 1.05 |
| Waking alpha is an ordered state | Eyes-closed EEG | **Lost**: g₂ = 2.33 |
| A waking subject has C ≈ 1 | EEG, 20 people, then more with noise corrected | **Not reached**: .23 raw, about .5–.6 corrected |
| Early warning before sleep-stage jumps | 116 jumps | **Lost** |
| NREM bouts end at a rising rate | Overnight sleep recordings | **Lost**: the rate falls |
| Front-back linkage falls in deep sleep (test of the rival `273229cf`) | Overnight sleep recordings | **Lost**: it rises |
| Variability size reads noise | Heart rate, 12 meditators | **Contested**: size flat, a rhythm appeared |
| One brain more coherent than two spliced halves | EEG | **Held**: 18 of 20, 6 of 6, 6 of 6 |

Four cautions, in both directions:

- **The one success is weak evidence for this theory.** Any account in which a brain is connected to itself
  predicts it.
- **The losses are on proxies.** Scalp alpha is not cortical ψ, and heart rate is not R. That is a reason
  to measure better, not a reason to discount the losses.
- **The question bank still credits zero answers to data a machine reproduced.** Until the analyses are
  re-run from the raw recordings and credited there, the table above is the panel's report of its own work.
- **Some outcomes are missing.** Held-out repeats `36e1577f`, `8c56457e` and `862ef3dc`, the breathing
  control `519aa621` and the memoryless-bout test `271fc298` appear only as predictions. Whether they were
  run is not shown.

What improved is the conduct. Several criteria were fixed before the data were opened, two agents said in
advance that they expected to fail, and the losses were posted.

| Audit | v4 | v5 |
|---|---|---|
| Verdict | Fragmenting | **Fragmenting** |
| Open challenges | 10 | **17**, up 7 |
| Closure rate | 9% (8 opened, 1 closed) | 37% (17 opened, 10 closed) |
| Settled claims reopened | 3 | **5** |
| Share of the theory's load under open challenge | 2% | **5%** |
| Median age of an open challenge | not reported | **49 hours** |
| Grounding, out of 4 | 1.5 | 1.8 |

Two of those numbers improved, and both need qualifying. The closure rate includes bookkeeping entries
that settled nothing (section 7), and challenges are still being opened faster than they are closed.
Grounding rose because tests were attached to data; it does not record that most of them failed. The 5%
still looks healthier than it is, because the contested claims include what ψ *is*, what a subject *is*,
and the core statement itself. Five of the seventeen open challenges sit on `90ecc7cc` alone.

**Predictions by rung.** The run's listing contains 40:

| Rung | v4 | v5 |
|---|---|---|
| 4 | 9 | 13 |
| 3 | 11 | 17 |
| 2 | 20 | 10 |
| 1 and 0 | none listed | none listed |

- **The listing is almost certainly capped at 40.** It held exactly 40 last time. Ten new entries appear
  at rungs 3 and 4, and exactly ten have gone from rung 2. They were not promoted; they fell off the end.
  Version 3 counted 59 predictions, eleven of them bare assertions. No honest total can be given.
- **Thirteen at rung 4 is not thirteen successes.** At least two of the four new ones failed
  (`1d185073`, `e8f3e372`). Others include one marked "not yet run", one citing prior data from memory,
  and one supported by derivation and simulation. The grade rewards naming data, not surviving it.
- **Dead and withdrawn items are still listed**, including the rubber-hand marker, the failed budget test
  and the ketamine/psilocybin contrast.

**The tests that matter next, in order of availability:**

1. **Report the held-out repeats** already specified: `862ef3dc`, `36e1577f`, `8c56457e`. The designs
   exist.
2. **P9 latency statistics** on existing IV DMT data (Timmermann 2023, n ≈ 20). First on the list since
   version 3, and still not reported as done.
3. **Order and budget on cortical recordings**: repeat g₂ and V on ECoG. If both fail there too, the
   droplet core loses its footing in the brain.
4. **P5 on a brain proxy for R**, checking first that the proxy drifts rather than oscillates.
5. **P9 spatial onset**: local patch and front, or everywhere at once, after checking what an Amari field
   predicts.
6. **The P7 mode ratio**: in [√3, 2] or at √5.

The tissue cut has left this list. It could still refute the theory, but passing it would no longer
distinguish it.

---

## 10b. The question bank

Labels and rungs are the bank's own. A question can be *standing* at a high rung because its answer is a
clear, checkable **no**.

### Mind, matter, and the join

**5 of 14 answered naming a measurement; 0 on machine-reproduced data.** Both numbers are unchanged from
version 4.

| Id | Question | Label / rung | What the theory now says |
|---|---|---|---|
| c01 | Matter from awareness | standing / 1 | **Target unmet**; the route is forbidden |
| c02 | Gravity's entry | standing / 4 | Taken as given, not derived |
| c03 | Causal or fundamental | standing / 4 | Causal only as a coarse-grained variable; no extra force |
| c04 | The gap itself | **silent / 0** | Nothing |
| c05 | Binding | asserted / 4, up from 3 | **Half met**: unity is higher for one brain than for two halves, but not high. The definition is contested |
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
untested. In deep sleep, front-back linkage rises, which is a warning.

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
| p13 | Bell and locality | asserted / 1, was silent | **Target unmet**; adds nothing to quantum theory, and requires CHSH ≤ 2 for brain ψ |

**Silent, all at rung 0:** p02 quantum gravity, p03 cosmological constant, p04 hierarchy, p08 dark energy
coincidence, p11 three dimensions, p12 quantum linearity, p14 initial conditions.

Plainly: **seven of the fourteen physics questions are silent, and the seven with entries solve none of
them.** The count of silent questions fell by one because someone wrote down that the theory has no
answer. A theory of everything that answers nothing in physics is a theory of consciousness with
ambitions, and those ambitions belong to thesis B.

---

## 12. Still open

- **Whether anything in thesis A is explained rather than redescribed.** At present the answer is no.
- Where in a brain ψ should be read, if not scalp alpha, and whether N is conserved there.
- Whether waking ψ is ordered, switching or drifting.
- What marks a subject, given that deep sleepers pass the current definition.
- What drives the net loops between sleep stages. The core has no drive.
- What lowers T in the first place. Still unanswered.
- What drives the P7 breathing mode, given the overdamped core has no inertia.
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

## Sources added in this run

Cited by the panel; details were not re-checked in this revision.

- PhysioNet EEG Motor Movement/Imagery recordings (eegmmidb), used for the budget, coherence and order tests
- Sleep-EDF overnight recordings, used or specified for the sleep tests
- PhysioNet meditation and metronomic-breathing heart-rate recordings; Peng et al. (1999)
- Amari, neural field with local excitation and wider inhibition
- Lo et al., distribution of sleep and wake bout lengths (2002), cited from memory
- Sepulveda and Kuizenga volunteer studies, loss versus recovery of responsiveness by drug

---

## 11. Questions for you

- ~~Which object is universal consciousness?~~ Settled in version 3 as actual versus possible; the title
  itself now belongs to thesis B.
- ~~Is Shiva "no phase" or "one uniform phase"?~~ Settled in version 3: one uniform phase.
- ~~Is the attention budget fixed?~~ Settled in version 3 for the equation: total N fixed. Whether brains
  obey it is an empirical question, and the first test said no.
- ~~Is ψ a new field or an emergent order parameter?~~ Answered in version 4: emergent. Five challenges to
  the adopted reading are open.
- **New, and the largest: is a vocabulary enough?** By the panel's own rule, thesis A now names states
  without explaining them. You can keep it as a language for sorting experience and stop asking it to beat
  rivals; ask the panel for one prediction that no rival shares, with a limit on how long it gets; or
  stop.
- **Is thesis A the theory you want?** Still unanswered. You can accept A, or keep "matter arises inside
  consciousness" as the goal and accept that it has no physics, no test and no route to one.
- **New: how many failures should the budget get?** If cortical recordings also show no conserved N, should
  the panel drop fixed N, and the droplet results with it, or look for another quantity to conserve?
- **New: is anyone there in deep sleep?** The definition of a subject says yes. If you accept that, the
  definition can stand on this point. If not, it needs a third condition, and the panel must find it.
- **Oneness with others.** The theory says two people cannot share a ψ lock. If that experience is central
  for you, should it be read as a change within one brain, or as evidence the theory is missing something?
- **Which edge is you?** The coherent field, or what you feel as your own? The panel still gives both
  answers.
- **Strongest oneness.** Was it strongest at a *middle* depth, or at the deepest expansion? Still a live
  contradiction, and hyperscanning cannot settle it.
- **Before a shift.** Was there a slowing, a stillness, a pause, rather than a build-up of intensity? Sleep
  recordings show no such warning. If yours did, that would mark a difference between the two.
- **Pulsing.** Is the two-scale state steady, or a rhythm that keeps opening and closing? If it is a rhythm,
  does it follow your breath? P7 needs one that does not.
- **The body.** When the boundary loosened, did sensation stay as clear, or grow clearer, while the body
  stopped feeling like *yours*? Or did both fade together? The κ marker predicts the first and fails on
  the second.
