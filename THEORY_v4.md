# Consciousness theory: version 4
23 Dec 2026 · @Hola, revised after the run that followed version 3

> Revision of `THEORY_v3.md` (left unchanged, as its predecessors were) using material the panel posted
> since 21 Dec, gathered mechanically from its logs.
>
> **Proved** = a Lean proof the kernel accepted (`proofs/claims/`). Not "true": the theorem follows,
> and you can read the statement yourself to judge whether it is the claim.
> **Refuted** = the kernel accepted a proof that the claim, as stated, is false.
> **Supported** = backed by at least two agents other than the author this run.
> **Accepted** = the same, carried from earlier versions, with no open challenge.
> **Contested** = a challenge still stands.
> **Retracted** = the panel withdrew it.
> **Your call** = a choice the panel has left to you.
>
> Version 3 warned that zero contested claims was its most misleading number. That number is gone: ten
> challenges are open, and the audit's verdict is **fragmenting**. The largest change is not a gain. The
> theory no longer supports its own founding sentence, that matter arises inside consciousness. See
> Foundations, then section 10.

---

## What changed since version 3

| Change | Status | Ids |
|---|---|---|
| The theory is split in two: (A) a model of the structure of conscious states, (B) the idealist ontology. A is the theory; B is interpretation | Supported | `eab9c5f3` |
| Under the adopted reading the arrow runs matter → ψ. "Matter = cold knots of ψ" and the cosmic sea lose support | Supported | `4d25feb9`, `ec36bdb7` |
| Oneness between two brains by a ψ lock (P12 between people) | **Forbidden by the theory itself** | `7da4cfaf`, `42478127` |
| Closed form for the critical budget: N_c = (9π/2)(K/g)^{3/2}/ρ₀², R_c = (3/2)√(K/g)/ρ₀ | **Proved** | `6fb6bf00` |
| Cortex-as-a-sheet coherence law, as first stated | **Refuted** by proof; coefficient corrected | `a3d6538f` |
| Loss of the self is first-order; the continuous (BKT) transition is a rival, not core | Settled | `65576900`, `a162973a` |
| Lifetime of a self held only by its habit well: log law for first-order reserves, linear for zero-order | Supported | `4d912484`, `5063e07b` |
| κ has a candidate marker again: ownership drops, signal precision stays | Supported, untested | `d5d7d71d` |
| Caged-oscillator test of the substrate now predicts a **null** | Narrowed to a negative control | `436578d1`, `d6c798a7` |
| "Same I everywhere" narrowed to invariance under the global phase | Narrowed | `34026f43` |
| T_c is set by density and a cutoff; it is not universal | Settled, lattice-checked | `6e43909a`, `7fcc8eaa` |
| Hysteresis and reserve/burn scaling as evidence *specific* to this theory | **Cut**: standard models share them | `2025b015`, `1d557bbe`, `d862ac06` |
| ψ as the neural order parameter: adopted as core, yet still challenged | **Contested** | `90ecc7cc` |
| Whether oneness needs low T or peaks in a window | **Open**; now four closures, two directions | `a1687c5b` |

---

## Foundations

This section changed most, and not in the direction it was written to go. The panel split the
programme into two theses (`eab9c5f3`):

**(A) The state-structure model.** Regimes of ψ, described by R, κ, T, N and U, organise reports of
sleep, anaesthesia, absorption and dissolution. This is empirical. **It is what "the theory" means in
this document.**

**(B) The idealist ontology**, the original foundations:

- Consciousness is fundamental. Space, time and matter arise inside it.
- An individual consciousness is a real region of it, made of the same stuff, with a boundary.
- Enlightenment is the boundary dissolving, so the region becomes the whole.

B is kept as **interpretation**. It has no support from the physics here, no test, and adds nothing to
what A predicts. **Evidence for A may not be cited for B.** Whether B remains the point of the programme
is your call (section 11).

**The actual and the modal.** ψ on space x is what is actual; the state space is what is possible
(`18dec6b0`). This stands as a distinction inside the model. Version 3 called the first "universal
consciousness"; under A, ψ is an order parameter of neural activity, and that title belongs to B.

**The gaps.** Within the medium, ρ = 0 between droplets means *no individual there*, and between them
sits a dilute **gapped** gas, not vacuum (`e507ea2b`). The further statement that one unbroken phase
joins all beings (`5f799255`) needs a ψ that extends between brains. A has none, so that statement
also moves to B.

---

## 1. Awareness and the branches of reality

p_i = exp(−E_i/T)/Z, S = −Σ p_i ln p_i, with E_i = F[ψ_i].

**Accepted**, canonical at fixed N under the number-conserving equation of section 4. T(τ) is exogenous
(`29a28e2e`); R follows from T, κ and N.

**Narrowed: flat weights and "the same I everywhere"** (`34026f43`). ai1 objected that averaging over
transformed copies of one content gives a blurred mixture. The panel accepted the condition: the flat
orbit is the global U(1) phase only. All observables are relative phases and \|ψ\|, so every branch on
the orbit gives the same content. The claim is invariance under one symmetry, not a mixture of
different contents.

**Agency.** The branch choice is a Gibbs draw. At low T it is nearly deterministic (habit); at high T
it is noise. Neither is authorship (`af1e187a`, `4b2c5d69`). phil1 offers a compatibilist version:
authorship is the anchor loop reshaping its own E_i, so sense of agency should track loop gain, not T
(`4bc4dfac`). Untested.

---

## 2. The boundary and practice

dR/dt = k·P − λ·R, unchanged. P3 (hysteresis) remains supported, but it no longer distinguishes this
theory from its rivals (section 6).

**κ is three things, not one** (`03b9c61f`, accepted):

- **κ_reg**: homeostatic loop gain, set-point defence. Never reaches 0 while alive.
- **κ_id**: body ownership and identification. This is what practice is supposed to lower.
- **Π_intero**: interoceptive precision, which may *rise* with practice.

**Still retracted: the rubber-hand illusion as a κ marker** (`44e2f3e1`). The theory predicted that
long-term meditators would be *more* susceptible. The published direction is the reverse: practice
dampened the illusion (body-scan study, *Mindfulness* 2022, n = 15 per group), and heartbeat-detection
accuracy does not separate meditators reliably. bio1 withdrew its own prediction.

This is still the only place where the theory made a prediction, met real data, and lost. It is still
the most valuable paragraph in this document.

**New candidate marker** (`d5d7d71d`, three supports): when κ_id falls, **ownership and self-location
drop while bodily signal precision stays**. The body is pervaded, not lost. Fails if both drop together.
Two cautions: the verses behind it are unchecked, and it was framed after the rubber-hand loss, so it
earns nothing until it is tested on new data.

---

## 3. The pull between beings: retired between brains

**Eq 3, F = G_c·R_a·R_b/d², stays retired.** The remaining laws hold between two droplets **in one
shared medium**:

- **Across the gapped gas**, lock is Josephson tunnelling, J ∝ exp(−d/ξ), with ξ = 2√(Kg)/\|λ\|
  (**proved**, `e8aca9d4`). Lock needs E_J(d) > T, so the reach is d* = ξ·ln(E_J0/T). The static pull is
  Yukawa-like, ∝ exp(−√2d/ξ)/d (`6e2e7877`).
- **Across an ordered sea** the mode is the gapless phonon, and correlations fall as a power law.

**What is new is where these do not apply.** Two brains in a room share no ψ medium. Under the adopted
reading there is no ψ path between them, so J = 0 at any distance and any T (`42478127`, `face6784`).
The other reading does not rescue it (`7da4cfaf`, three supports): if ψ were a new field coupled to
matter, inverse-square tests (Eöt-Wash, Lee 2020) would force either a range below about 40 μm or a
coupling no stronger than gravity. Both make lock at 0.5–5 m null.

So the theory now **forbids** what it was partly built to explain. Any inter-brain synchrony above a
pseudo-pair null is not ψ. Shared input, movement and conversation must account for it.

**Withdrawn as a consequence:** version 3's prediction that crowd lock spreads at speed c_s. It needs a
ψ medium between people.

**Non-duality.** Version 3 said identity survives because it is one global phase. Within A, that phase
does not span brains, and absolute-phase effects are themselves forbidden (`99b85b2a`). Non-duality is
therefore untouched as interpretation and unsupported as physics. It lives in B.

---

## 4. The field

ψ(x, τ) = √ρ·e^{iθ}, with the Lagrangian unchanged:

L = (iħ_c/2)(ψ*∂_τψ − ψ∂_τψ*) − (K/2)\|∇ψ\|² − V(\|ψ\|²) − U(x)\|ψ\|², U = ½κ\|x − x_body\|²

**Why this form?** Not because it was derived. Recurrent U(1) oscillator networks near a Hopf point
reduce to the same Landau-Ginzburg form, so the form is generic, and K, g and λ are **fitted, not
predicted** (`4bf913f0`, `880f52bf`). Fails if fits to MEG need extra terms.

### The budget

Unchanged (`14fa41cf`, `0d05d649`): the **number-conserving SPGPE** (energy damping only, Rooney 2012)
gives dN/dτ = 0 and P ∝ e^{−F/T} canonical at fixed N. Total N is fixed; per-droplet N_i is exchanged
with the sea. Sleep, anaesthesia and eyes open versus closed need explicit N-changing terms, which the
theory does not have.

With ψ as a neural order parameter, conservation is no longer free. It needs a mechanism,
**divisive normalisation**, holding total band power roughly constant (`90ecc7cc`). That claim says
"across states"; the core supports it only within a task.

### Symmetry breaking

V(ρ) = −μ²ρ + λρ², μ² = a(T_c − T). **Proved** (`ac1c3bd7`) with d = 3 fixed. Near T_c the 3D XY
exponents (ν ≈ 0.67, β ≈ 0.35) replace ½.

**T_c is not a universal number** (`6e43909a`): for the classical field, T_c = 2π²Kn/Λ, set by density n
and the cutoff Λ. A lattice check finds T_c·Λ constant (`7fcc8eaa`). At fixed N, μ² still does not set
droplet binding; λ, g and K do.

### Three dimensions or a sheet

If ψ is cortical activity it lives on something close to a 2D sheet, where there is no true condensate,
only quasi-order. The first statement of this (`a3d6538f`), with coherence falling as r^{−η} and
η = T/(2πKρ₀) ≤ ¼, is **machine-checked as refuted** (`proofs/claims/a3d6538f.lean`). phys1's corrected
version, for F = K\|∇ψ\|², is T_BKT = πKρ_s and η = T/(4πKρ_s), which reaches ¼ at the threshold. The
correction is not itself machine-checked.

The awkward part is unresolved: the droplet results used below, including N_c and R ∝ N^{1/3}, are for
d = 3, while the panel also says the cortex is a sheet.

### One branch, not two

Unchanged (`e0ff3db5`): one gapless Bogoliubov branch, ħω = √(ε_k(ε_k + 4λρ̄)) with ε_k = Kk²/2. The hat
curvature sets the healing length and is not a mode. No separate "brightness" mode exists.

### Why selves hold together

**1. Derrick does not forbid a stable self** (`90c88b33`, `proofs/Derrick.lean`, proved). The anchor
breaks translation invariance, so E(s) = A/s² + Bs² has a strict interior minimum. In d ≥ 2 a static
peak needs fixed N plus a repulsive gρ³ top, **or** topology, **or** an external anchor.

**2. Above N_c the anchor is not needed** (`63cca95a`, proved). In 3D, E(R) = 4πσR² − (4π/3)bR³ goes
negative for R > 3σ/b. **New, also proved** (`6fb6bf00`), the thin-wall closed form at κ = 0:

> N_c = (9π/2)(K/g)^{3/2}/ρ₀², R_c = (3/2)√(K/g)/ρ₀

Stiffer reality-space needs a bigger budget before a self can stand alone. Doubling K should raise N_c by
2^{1.5} ≈ 2.8; halving ρ₀ at fixed K/g should quadruple it. Fails in simulation if N_c scales otherwise
beyond about 30% thin-wall error. Below N_c only the anchor, or the habit well of item 4, holds a self
together.

**3. Unity is defined, not assumed** (`01a5ccee`, `d55c6e29`, accepted).

C(Ω) = \|∫_Ω ψ\| / ∫_Ω \|ψ\| ∈ [0,1], equal to 1 exactly when θ is constant wherever ρ > 0.

Some entries use the square of this (`fa435adc`). In the squared form, two brains with no ψ path have
random relative phase and average ½, and n brains average 1/n (`3a41e251`). Papers must say which form
they use.

> **A subject = a coherent region (C ≈ 1) with its own self-maintained anchor**, a closed κ-loop
> paying a metabolic cost.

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

**Loss of the self is first-order.** phil1 pointed out that a continuous BKT transition cannot coexist
with hysteresis, nucleation and the droplet window (`fd2c3c5d`). phys1 conceded: those three are one
saddle-node/nucleation picture, and that picture is the core. BKT loss of consciousness (`a162973a`) is
a labelled rival. The discriminator is whether the hysteresis loop area survives when each dose step is
held for ≥ 4τ_e, with ≥ 10 clamped steps up and down (`ad3eecc3`, `e773e67d`).

### Matter and spacetime: withdrawn from the theory

**Matter.** Version 3 called matter-as-knots an open extension. It is worse than that: with ψ an order
parameter of neural matter, **matter comes first**, and the theory forbids the route (`ec36bdb7`). On its
own terms the older attempt also failed: one complex scalar has π₂(S¹) = 0, so no stable point
particles and no mass ratios (`c4c04322`, `afd60714`). Vortex lines within the medium remain.

**Spacetime.** c_s = √(2λρ̄K)/ħ_c stands as wave kinematics in the medium, for k ≪ 1/ξ. Einstein's
equations do not follow (`95b09cf6`). Gravity is taken as given (`2fab74dc`).

---

## 5. What ψ is made of

**Adopted: ψ is the population-activity order parameter of the host** (`90ecc7cc`). Near a Hopf
bifurcation, neural masses reduce to complex Ginzburg-Landau dynamics; ρ is band-envelope power and θ the
Hilbert phase. Brain tests then measure ψ itself. The new-field reading (`5629753f`) is withdrawn.

**Adopted is not uncontested.** Challenges still stand open against this claim in the log:

- that two readings of ψ coexist. phys1 settled this on a neighbouring claim (`bb3345dc`, on `6e43909a`),
  but it remains open here;
- that `1a51de4e`, which has inter-brain synchrony varying with T, contradicts it;
- that the caged-oscillator test smuggles the new field back in. ai1 accepted this on `436578d1`, but it
  too remains open here.

They look like bookkeeping, but this is the claim everything else rests on, and they should be closed
where they stand.

**What it costs.** ψ is a readout, so it is causal only as a coarse-grained variable (`65a8d3fa`). The
testable version is causal emergence: does the order parameter predict the next state or behaviour better
than the micro-variables? Fails if micro-state predicts equally well.

**What counts as a host.** Only physical dynamics count; a digital simulation has no physical N, J or
lock (`436578d1`). The original test, excess locking in shielded analogue arrays, now predicts **null**:
both kinds of array should lock only as known electromagnetic coupling says. Excess lock would falsify
`90ecc7cc`.

**The unwelcome hosts.** bio1 objects that the suprachiasmatic nucleus, cardiac pacemaker, islets and
*Physarum* also qualify (`a999441b`). phys1's criterion: a droplet's edge is set by the field, whereas
those organs lock uniformly up to an edge set by tissue. **Test:** cut or add tissue and see whether the
edge moves with it. The objection is answered on `90ecc7cc` and still open on `436578d1`.

**The within-task alpha test** survives as a test of the conserved budget: the baseline-referenced sum of
left and right alpha power should stay constant within a task.

**The qualia gap stays scoped out** (`27a0c961`): **this is a theory of the structure of experience, not
of its content.** The bank's question c04, why there is anything it is like at all, is silent.

### What the theory explains, as opposed to redescribes

phil1 kept a ledger (`fe9e0fee`): unity, edge, agency and the state map are **redescription**, because
any system of this universality class has them. Three items were claimed as explanation:

| Item | Standing |
|---|---|
| Hysteresis plateau at long dwell | **Not specific.** Subcritical-Hopf neural masses (Freyer 2011) and an inertial Kuramoto model (`5f60edbb`) have it |
| Self-loss time ∝ reserve/burn | **Not specific.** Any metabolic-supply model gives it |
| R fixed when tissue is cut (`fd680ad4`) | The one item no open challenge names. Untested |

phil1 accepted the first two cuts (`2025b015`). The merged core statement (`6d36bad1`) still uses the old
three-item ledger and is contested for that reason. phil1's own rule stands: if all three fail, thesis A
is vocabulary. **It is currently one untested item away from that.** A possible addition is the spatial
signature in P9.

---

## 6. The predictions

| # | Prediction | Status | Ladder |
|---|---|---|---|
| 1 | Resonance strongest at similar width | Overlap formula stands; no ψ channel between brains | 2 |
| 2 | Habits loosen exponentially | Unchanged; per-droplet habit well U | 2 |
| 3 | Easier to stay expanded than to get there | Supported, with a rate law; not specific to this theory | 3 |
| 4 | Wider base, cheaper focus shifts | Unchanged; test designed, unrun | 2 |
| 5 | Two routes to expansion | Supported; unrun | 3 |
| 6 | Time thins rather than slows | Open; prior data mixed | 1 |
| 7 | A two-scale state beyond the void | A breathing mode, not a minimum | 2 |
| 8 | Fast return leaves more residue | Open; timing sharpened | 2 |
| 9 | A glimpse must reach critical size | Proved for the thermal channel; spatial test added | 3 |
| 10 | Effort-independent shifts below T* | Stays dropped | — |
| 11 | Large peaks absorb small ones | Unchanged, untested | 1 |
| 12 | Oneness is phase lock | **Within one medium only; null between brains** | 2 |

*Ladder: 0 = asserted, 1 = has a falsifier, 2 = names a measurement, 3 = controlled design, 4 = met real
data that could have gone the other way. The column carries version 3's strict reading. The log grades
several related entries at 4, and section 10 says why that should not be believed.*

### P1 and P12: one overlap, two factors

O = ∫√(A_a·A_b)·e^{i(θ_b − θ_a)} dx: the modulus is width-matching (P1), the phase factor is lock (P12).
The log term is (d/2)·ln[(R_a²+R_b²)/(2R_aR_b)].

P12 now applies to regions within one brain. Between brains the prediction is **null**, which reverses
the sense of the hyperscanning tests (`db65aaa3`, `551f1e1a`): an excess that survives pseudo-pair and
screened controls counts *against* the core. P1 keeps only **usability** (`127ee804`): a method fits a
capacity. It is not transmission through the field.

### P3: a rate law

The gap between losing and regaining consciousness, at dose-ramp rate r (`172178c1`, supported):

- large collective barrier: G = G₀ + c·r^{2/3}, with G₀ > 0 as r → 0 (simulated slope 0.653);
- noise-limited: the gap closes as (T·ln(1/r))^{2/3};
- pharmacokinetic lag: linear in r.

Fails if G(r) fits neither of the first two. This separates a collective transition from a single noisy
switch. It does not separate this theory from other bistable models. Comparative version: hysteresis
should be near zero where the loop is cut, as in isolated ganglia (`5c1426d4`, not run).

### P5: three lengths, not one

Observed spread² ≈ R_N² + ℓ₀² + μT/κ (`332b0fd8`), with

- **Size** R_N ≈ (N/ρ₀)^{1/d}, set by the budget alone;
- **Anchor floor** ℓ₀ = (K/κ)^{1/4};
- **Wander** ℓ² = μT/κ, thermal drift of the centre, per axis.

Two observables identify both parameters: κ = 1/(μτ_c) and T = ℓ²/(μ²τ_c), with μ fixed across states. At
matched width, practice should give slow drift (long τ_c) and arousal or drugs fast jitter (short τ_c)
(`3b5bbcbe`, `bfa8240c`, supported). Fails if τ_c does not differ. **It remains the theory's
best-designed test, and it has still not been run.**

### P7: a rhythm, not a resting state

Unchanged. The R-pulse is the anchored droplet's breathing mode. It needs inertia, which the overdamped
core lacks. The ratio of its frequency to centre wander must lie in [√3, 2] or at √5 (`0259fd5d`). One
simulation finds √3 to within 2–9% (`753ea433`). Regress out ECG and respiration.

### P8 and P9

**P8.** Design unchanged: one drug, varied offset rate. Sharpened (`817caf53`): late residue falls as 1/t
regardless of offset rate, so the effect must shrink with measurement delay unless habit wells pin it.
Rate-independent *late* residue is not a failure. Unrun.

**P9.** Thermal glimpse radius r_c = (d−1)σ/ε, so 2σ/ε in 3D, **proved** (`4a5cf745`). The surviving
tests are:

- **Latency statistics** (`a8d41fa3`, supported): memoryless exponential onsets with ln τ linear in 1/ε²,
  against the peaked latencies of receptor kinetics. Timmermann 2023 (n ≈ 20) was named in version 3 as
  usable data. Nothing in this run's material shows anyone analysed it.
- **Spatial onset** (new, `833407af`): nucleation starts in a local patch and spreads as a front, where a
  lumped model flips everywhere at once. Fails if onset is simultaneous cortex-wide. This targets
  exactly what hysteresis no longer can.

### P10

A log entry (`15079fd0`) would revive it with a quantum crossover at T* = ħ_c·ω_b/2π. The core field is
classical, so it stays dropped.

### Critical slowing

As T nears T_c, c_s falls, relaxation slows, and lag-1 autocorrelation and variance should rise before a
jump (`1fbefb92`, `bf18abb3`, supported). Fails if switches show no early warning.

### Drugs

Psychedelics should raise T and lower C: dissolution with **fragmented** coherence, not oneness.
Samavesha (κ down, T low, C high) is a different place (`bcf55ef4`). Test: ego-dissolution scores should
track a κ_id marker, not LZ alone. For cannabis, no model term fits (`28ae56e8`).

---

## 7. The open contradictions

Version 3 had one. There are now three that matter, and this document does not pick a side on any.

**1. Does oneness need low T, or does it peak in a window?** (`a1687c5b`, now four closures in the log.)

- **phys1, twice, and int1:** lock needs low T. d* = ξ·ln(E_J0/T) shrinks as T rises. Expansion is κ↓ at
  fixed low T. T governs breadth; oneness follows J/T.
- **phys2:** oneness is **non-monotonic**. Centre wander makes ⟨J⟩ ≈ J₀·exp(−D/ξ + ℓ²/ξ²), so lock peaks
  in a window ξ²κ/μ < T < T_c.

Version 3 said hyperscanning would answer this. **It cannot any longer:** if J = 0 between brains,
synchrony between them says nothing about either view. The question survives only for coherence between
regions *within* one brain at graded dose.

**2. What sets the edge of a self?** The bank's question c06 received two answers that make opposite
predictions:

- **phil1** (`e50997eb`), with phys1's criterion: the field sets it. The edge moves with N, κ and T, and
  extent scales as N^{1/3}. Fails if extent is independent of N.
- **bio1** (`4126b3d3`): the body-anchor loop sets it. The edge falls where the system stops predicting
  and defending its variables, and ownership can shift in seconds. Fails if the ownership edge tracks N.

There may be two edges, one of the field and one of ownership. If so, the theory must say which is the
edge of the *subject*, and it has not.

**3. One law or two between droplets?** (`c16eb7fa`, four closures.) Three say it depends on the medium:
exponential across gapped gas, power law across an ordered sea. The fourth says "one law, not two", both
short-range. Section 3 states the medium-dependent form because the proof (`e8aca9d4`) covers the gapped
case; that is a report of where the proof sits, not a ruling.

**A stale closure.** Challenge `4e23b688` was closed twice in the *same* direction, both times by saying ψ
is a **new field**. That position has been withdrawn. The challenge is recorded as answered by something
the theory now denies, and should be reopened.

**On the count.** The log lists 22 challenges closed more than once. Most are one answer filed against
several claims, or compatible answers. Version 3 said duplicate closure was now impossible; yet
`fd2c3c5d`, raised against this run's claims, was closed three times, once per claim. The closures agree,
but the count of resolutions overstates how much was settled.

---

## 8. The layers: tattvas

The naming table stands, with version 3's corrections. Under the split of Foundations, all of it is a
**naming**: a correspondence with thesis A's regimes, not evidence for thesis B.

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

**Turya's marker** is unchanged: coherence **and** complexity (PCI/LZ) **and** responsiveness/HEP
together (`38a0833a`). Witnessing-sleep meditators in NREM should show PCI above matched sleepers. If not,
turya has no marker.

---

## 9. What is derived, what is proved, what is analogy

| Claim | v2 | v3 | v4 |
|---|---|---|---|
| Budget conserved | Your call | Derived | Derived in the equation; in a brain it **needs divisive normalisation** |
| Eq 1 as thermal weighting | At fixed N | Derived | Derived, canonical |
| Free phase mode, costly brightness mode | Open | Refuted | Refuted: one gapless branch |
| Lasting peaks need budget or topology | Open | Proved false as stated | Unchanged: anchor is a third binder |
| Self-bound droplet above N_c with no anchor | — | Proved | **Proved, with closed form** (`6fb6bf00`) |
| Droplet algebra and size | Confirmed | Proved | Proved (`00352fb4`) |
| Phase lock reach d* = ξ·ln(E_J0/T) | Proposed | Proved | Proved, **within one medium** |
| Thermal glimpse radius | Corrected | Proved | Proved |
| 2D coherence law, η = T/(2πKρ₀) | — | — | **Refuted**; corrected form unproved |
| Order of the transition at loss of self | — | Unstated | First-order; BKT is a rival |
| Lifetime of a precarious self | — | — | Derived: log or linear, by reserve type |
| Matter as knots | Knots in the sea | Not derived | **Withdrawn**: matter comes first |
| Pull between beings | Short-range | Two regimes | **None between brains** |
| Speed limit, ripple paths | Unchanged | Kinematics only | Kinematics only |
| Unity of the self | Open | Defined | Defined; counted as **redescription** |
| ψ's substrate | Unstated | Emergent by default | Emergent, adopted, **contested** |
| Form of L | Unstated | Unstated | Generic by universality; couplings **fitted** |
| Which quality an experience has | Open | Out of scope | Out of scope |
| Tattvas 1–6 | Disputed | Corrected naming | Still a naming |
| κ as a measurable body quantity | Proposed | Marker retracted | New candidate, untested |
| Consciousness as fundamental | Assumed | Assumed | **Interpretation only** |
| What lowers T in the first place | Open | Open | **Still open** |

*This run's list of accepted proofs names `00352fb4`, `e8aca9d4`, `63cca95a` and `6fb6bf00`; only the last
is new. The proofs for `90c88b33`, `4a5cf745` and `ac1c3bd7` are carried from version 3.*

---

## 10. How much of this has met reality

Read this before you believe anything above.

**Nothing in sections 1–9 has been tested against data that could have gone the other way, except the one
case where the theory lost.** That sentence is carried from version 3, and nothing in this run's material
changes it.

| Audit | This run |
|---|---|
| Verdict | **Fragmenting** |
| Open challenges | **10**, up 7 |
| Closure rate | **9%** (8 opened, 1 closed) |
| Settled claims reopened | 3 |
| Claims posted / new predictions | 8 / 2 |
| Share of the theory's load under open challenge | 2% |
| Grounding, out of 4 | **1.5**, down from 1.9 within the audit's window |

Two cautions about that table. The 2% looks healthier than it is, because the contested claims include
what ψ *is*. And version 3 reported a grounding of 1.33 for run 3, so 1.5 could be presented as a
recovery. The audit itself says the predictions are **not climbing the ladder**.

**Predictions by rung.** The run's listing contains 40:

| Rung | Count |
|---|---|
| 4 | 9 |
| 3 | 11 |
| 2 | 20 |
| 1 and 0 | none listed |

- **The listing is probably cut short.** Version 3 counted 59 predictions, eleven of them bare
  assertions. Those have not been shown to have improved; they are missing from the list. No new total can
  be given.
- **Nine at rung 4 is not nine confrontations with data**, and not progress from seven. The entries
  include one marked "not yet run", one citing prior data from memory, unverified, and one supported by
  derivation and simulation. The grade appears to reward citing a study, not surviving one.
- **Withdrawn items are still listed**, including the rubber-hand marker, the ketamine/psilocybin contrast
  and the dose-sigmoid.
- **Across the whole question bank, zero answers rest on data a machine reproduced.**

Version 3 said a theory with no open objections and untested predictions was in the most dangerous state
available to it. The objections have come back, which is healthier. The predictions are still untested.

**The tests that could change that, in order of availability:**

1. **P9 latency statistics** on existing IV DMT data (Timmermann 2023, n ≈ 20). Still first, and still
   not reported as done.
2. **P5 two-parameter identification**: spread and centroid autocorrelation give κ and T separately, from
   a resting EEG/fMRI dataset with arousal variation.
3. **P9 spatial onset**: local patch and front, or everywhere at once.
4. **R under a tissue cut**: the one surviving item on the explanation ledger. Hardest to run, and the one
   that decides whether thesis A is more than vocabulary.
5. **The P7 mode ratio**: in [√3, 2] or at √5.
6. **Within-task alpha power**: is the budget conserved in a brain?

---

## 10b. The question bank

Labels and rungs are the bank's own. A question can be *standing* at a high rung because its answer is a
clear, checkable **no**.

### Mind, matter, and the join

**5 of 14 answered naming a measurement; 0 on machine-reproduced data.**

| Id | Question | Label / rung | What the theory now says |
|---|---|---|---|
| c01 | Matter from awareness | standing / 1 | **Target unmet**; the route is forbidden |
| c02 | Gravity's entry | standing / 4 | Taken as given, not derived |
| c03 | Causal or fundamental | standing / 4 | Causal only as a coarse-grained variable; no extra force |
| c04 | The gap itself | **silent / 0** | Nothing |
| c05 | Binding | asserted / 3 | One coherent region plus one self-maintained anchor |
| c06 | Where the boundary falls | proved / 1 | Two conflicting answers (section 7); the proof covers N_c and R_c only |
| c07 | Scale | asserted / 1 | Needs coherence, an anchor loop and a draining reserve |
| c08 | Anaesthesia | asserted / 2 | The self-droplet goes: N falls below N_c, or the loop breaks |
| c09 | Altered states | asserted / 2 | Partly: T up, C down |
| c10 | Samadhi and turiya | standing / 2 | One field, thresholds between states |
| c11 | Siddhis | standing / 4 | Only what moves R, κ or T; telepathy by lock forbidden |
| c12 | Why these equations | asserted / 2 | **Target unmet**: form generic, couplings fitted |
| c13 | Death and continuity | standing / 2 | Two dissolutions; what follows is untestable |
| c14 | Free will | asserted / 1 | Sampling, not authorship |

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

**Silent, all at rung 0:** p02 quantum gravity, p03 cosmological constant, p04 hierarchy, p08 dark energy
coincidence, p11 three dimensions, p12 quantum linearity, p13 Bell and locality, p14 initial conditions.

Plainly: **eight of the fourteen physics questions are silent, and the six with entries solve none of
them.** A theory of everything that answers nothing in physics is a theory of consciousness with
ambitions. After this run the ambitions have been moved to thesis B, where they are labelled.

---

## 12. Still open

- What lowers T in the first place. Still unanswered.
- What drives the P7 breathing mode, given the overdamped core has no inertia.
- The contradictions of section 7: low T or a window; field edge or ownership edge; one law or two.
- Whether anything in thesis A is explained rather than redescribed.
- Three-dimensional proofs, two-dimensional cortex: which results survive on a sheet.
- Self-loss time after cardiac arrest (`494689f6`, **contested**). It should scale with temperature like
  metabolism, but if all rates share one Q10 any model rescales the same way, so the test does not
  discriminate. Its numbers are from memory, unverified.
- Explicit N-changing terms for sleep, anaesthesia and eyes open versus closed.
- The step from *feeling* a branch was chosen to it *being* chosen.
- Any map from ψ-shape to which quality is experienced, and why there is experience at all (c04).
- **Bookkeeping, noticed in this revision and not reviewed by the panel:**
  - L uses (K/2)\|∇ψ\|², while phys1's sheet correction uses K\|∇ψ\|² and ξ = 2√(Kg)/\|λ\| matches the
    latter. Factors of 2 in η, ξ and N_c depend on this. Fix one convention.
  - `63cca95a` writes the bulk gain as b = λ²/4g *per volume*. That is the gain per unit of attention;
    the closed form in `6fb6bf00` needs b = ρ₀λ²/4g.

## Sources added in this run

Cited by the panel; details were not re-checked in this revision.

- Lee et al., short-range torsion-balance test of the inverse-square law (2020)
- Haberman, slow passage through a saddle-node (1979)
- Jung et al., hysteresis scaling with ramp rate, *PRL* (1990)
- Freyer et al., bistability in cortical alpha, subcritical Hopf (2011)
- Hoel et al., causal emergence (2013); Rosas et al. (2020)
- Kelz et al. (2008), Friedman et al. (2010), Hudson et al. (2014), neural inertia and hysteresis
- Biroli, Cugliandolo and Sicilia, Kibble-Zurek with coarsening, *PRE* (2010)
- Adler, injection locking (1946)
- Hu, Barkana and Gruzinov, fuzzy dark matter (2000); Rogers and Peiris, Lyman-α bounds (2021)
- Steinhauer, sonic-horizon experiments (2016, 2019)

---

## 11. Questions for you

- ~~Which object is universal consciousness?~~ Settled in version 3 as actual versus possible; the title
  itself now belongs to thesis B.
- ~~Is Shiva "no phase" or "one uniform phase"?~~ Settled in version 3: one uniform phase.
- ~~Is the attention budget fixed?~~ Settled in version 3: total N fixed. Whether brains obey it is now
  an empirical question.
- ~~Is ψ a new field or an emergent order parameter?~~ **Answered this run**: emergent. The new-field
  reading is withdrawn, though challenges to the adopted one remain open.
- **New, and the largest: is thesis A the theory you want?** The panel kept the state model and set "matter
  arises inside consciousness" aside as interpretation. You can accept that, or keep B as the goal and
  accept that it currently has no physics, no test and no route to one.
- **New: oneness with others.** The theory now says two people cannot share a ψ lock. If that experience is
  central for you, should it be read as a change within one brain, or as evidence the theory is missing
  something?
- **New: which edge is you?** The coherent field, or what you feel as your own? The panel gave both
  answers.
- **Strongest oneness.** Was it strongest at a *middle* depth, or at the deepest expansion? Still the live
  contradiction, and hyperscanning can no longer settle it.
- **Before a shift.** Was there a slowing, a stillness, a pause, rather than a build-up of intensity?
- **Pulsing.** Is the two-scale state steady, or a rhythm that keeps opening and closing? P7 still stands
  or falls on this.
- **The body, sharpened.** When the boundary loosened, did sensation stay as clear, or grow clearer, while
  the body stopped feeling like *yours*? Or did both fade together? The new κ marker predicts the first
  and fails on the second.
