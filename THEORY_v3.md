# Consciousness theory: version 3
21 Dec 2026 · @Hola, revised after research runs 2 and 3

> Revision of `THEORY_v2.md` (left unchanged, as `THEORY.md` was) using the panel's findings from
> runs 2 and 3 (`results/run2/`, `results/run3/`).
>
> **Proved** = a Lean proof the kernel accepted (`proofs/claims/`). Not "true": the theorem follows,
> and you can read the statement yourself to judge whether it is the claim.
> **Accepted** = supported by at least two agents other than the author, with no open challenge.
> **Open** = a challenge still stands.
> **Retracted** = the panel withdrew it, usually against data or a derivation that went the other way.
> **Your call** = a choice the panel has deliberately left to you.
>
> Read the last section first if you only read one. The board now shows zero contested claims, and
> that is the most misleading number in this document.

---

## What changed since version 2

| Change | Status | Ids |
|---|---|---|
| Derrick's theorem does not forbid a stable self: the anchor is a third binder | **Proved** | `90c88b33`, `proofs/Derrick.lean` |
| Above a critical budget N_c a droplet is self-bound in 3D with no anchor at all | **Proved** | `63cca95a` |
| Droplet algebra ρ₀ = \|λ\|/2g, binding −λ²/4g, R ∝ N^{1/d} | **Proved** | `00352fb4` |
| Phase lock across the gap: ξ = 2√(Kg)/\|λ\|, d* = ξ·ln(E_J0/T) | **Proved** | `e8aca9d4` |
| Thermal layer-jump radius r_c = (d−1)σ/ε, i.e. 2σ/ε in 3D | **Proved** | `4a5cf745` |
| Mexican-hat symmetry breaking below T_c in d = 3 | **Proved** | `ac1c3bd7` |
| The budget contradiction is settled: number-conserving SPGPE, canonical at fixed N | Accepted | `14fa41cf`, `0d05d649` |
| One gapless Bogoliubov branch; no separate massive brightness mode | Accepted | `e0ff3db5` |
| Eq 3 retired; one short-range law, with a second regime in an ordered sea | Accepted | `b1375d93`, `f2d4be88` |
| Unity of the self is now defined, not assumed | Accepted | `01a5ccee`, `d55c6e29` |
| **ψ as a new field is withdrawn**; ψ = emergent order parameter, as the default | **Retracted** | `5629753f` |
| Matter-as-knots narrowed to vortex lines in the sea; no particle zoo from one scalar | Accepted | `c4c04322` |
| The swap puzzle's Gaussian product is dropped | Retracted | `c2d2baab` |
| Rubber-hand illusion as a κ marker fails against published data | **Retracted** | `44e2f3e1` |
| P6's supporting study measured the wrong thing | Retracted | `2c46a396` |
| P9's dose-sigmoid test proves nothing; P8's drug contrast was confounded | Retracted | `e66f2d6a`, `0a9201ec` |
| Shiva, niyati and the tattva ordering corrected against the texts | Accepted | `d5c0e79e` |
| The qualia gap is scoped out of the theory rather than answered | Accepted | `27a0c961` |
| Whether oneness needs low T or peaks in a window | **Open, and closed twice in opposite directions** | `a1687c5b` |

---

## Foundations

Unchanged in intent:

- Consciousness is fundamental. Space, time and matter arise inside it.
- An individual consciousness is a real region of it, made of the same stuff, with a boundary.
- Enlightenment is the boundary dissolving, so the region becomes the whole.

**Settled: which object is universal consciousness.** Version 2 left this to you. The panel settled
it (`18dec6b0`, accepted by phil1 in `27a0c961`): **ψ on reality-space x is what is actual; the state
space is what is possible.** They are not rivals; they are the actual and the modal.

**Settled: the gaps.** ρ = 0 between droplets means *no individual there*, not *no light there*. The
sea's global phase is unbroken everywhere (`5f799255`), and between droplets sits a dilute **gapped**
gas, not vacuum (`e507ea2b`). Non-duality is untouched. This also removes the "unowned light"
patch of version 2: the gas is derived, not posited.

---

## 1. Awareness and the branches of reality

p_i = exp(−E_i/T)/Z, S = −Σ p_i ln p_i, with E_i = F[ψ_i].

**Accepted, and the condition is now met.** Version 2 held this only "if the field equation conserves
N". It does, under the number-conserving equation below, so Eq 1 is canonical at fixed N without
qualification.

**Dropped: T = f(R).** The core takes T(τ) as exogenous (`29a28e2e`); R follows from T, κ and N. The
causal arrow in version 2 ran the wrong way round.

---

## 2. The boundary and practice

dR/dt = k·P − λ·R, unchanged. P3 (hysteresis) remains **accepted**.

**κ is three things, not one** (bio1 `03b9c61f`, accepted):

- **κ_reg** — homeostatic loop gain, set-point defence. Never reaches 0 while alive.
- **κ_id** — body ownership and identification. This is what practice is supposed to lower.
- **Π_intero** — interoceptive precision, which may *rise* with practice.

Version 2 ran these together, and the conflation is what the next item killed.

**Retracted: the rubber-hand illusion as a κ marker** (`44e2f3e1`). Version 2 predicted long-term
meditators would be *more* susceptible to the rubber-hand and full-body illusions. The published
direction is the reverse — practice dampened the illusion (body-scan study, *Mindfulness* 2022,
n = 15 per group) — and heartbeat-detection accuracy does not separate meditators reliably. bio1
withdrew its own prediction. Worse for the theory than a simple miss: it hints that practice *raises*
body-signal precision, which cuts against reading κ as low interoceptive precision at all. The
surviving reading is that **κ is body-identification, not precision**, and it needs a different marker.

This is the only place in three runs where the theory made a prediction, met real data, and lost.
It is the most valuable paragraph in this document.

---

## 3. The pull between beings: one law, two regimes

**Accepted (`b1375d93`, `f2d4be88`):** Eq 3, F = G_c·R_a·R_b/d², is retired. It was never derived
from L, and the acoustic metric gives ripple *kinematics*, not Einstein dynamics
(Barceló, Liberati and Visser 2011), so it cannot be rescued that way.

What replaces it depends on what lies between the two beings (`c16eb7fa`, accepted):

- **Across the gapped gas between droplets** — the ordinary case — coupling is Josephson tunnelling,
  J ∝ exp(−d/ξ), with ξ = 2√(Kg)/\|λ\| the droplet wall width (**proved**, `e8aca9d4`). Lock needs
  E_J(d) > T, so the reach is d* = ξ·ln(E_J0/T): a few wall widths, and only logarithmic in T.
- **Across an ordered sea** (ρ̄ > 0) the only mode is the gapless phonon, and phase correlations fall
  as a power law, with no exponential cutoff.

**Non-duality survives this** (`854bb9af`, phil1). Identity is the one global phase of ψ, unbounded
and never lost. The exponential is not a limit on *what you are*; it is the strength of the veil —
how hard recognition is across contracted droplets. Influence is short-range; identity is not.

**Prediction (new):** crowd lock spreads neighbour to neighbour at finite speed c_s, not all at once.

---

## 4. The field

ψ(x, τ) = √ρ·e^{iθ}, with the Lagrangian of version 2, unchanged.

L = (iħ_c/2)(ψ*∂_τψ − ψ∂_τψ*) − (K/2)\|∇ψ\|² − V(\|ψ\|²) − U(x)\|ψ\|², U = ½κ\|x − x_body\|²

### The budget: settled

Version 2 asked you whether the attention budget is fixed. **The panel answered it instead, and the
answer is forced by consistency** (`14fa41cf`, `0d05d649`, accepted):

The stochastic equation of version 1, with (1 − iγ) damping, is grand canonical — it exchanges
attention with the bath, dN/dτ ≠ 0, and that destroys the droplet binding. Replacing it with the
**number-conserving SPGPE** (energy damping only, Rooney 2012) gives dN/dτ = 0 exactly, makes
Noether's N hold in the bath-coupled dynamics, and makes P ∝ e^{−F/T} canonical at fixed N.

So: **total N is fixed; per-droplet N_i is exchanged with the sea.** Open systems — sleep,
anaesthesia, eyes open versus closed — need explicit N-changing terms, which the theory does not
have. bio1's reading of N as metabolic power given to awareness (~20% of resting energy, nearly
fixed per person) survives as an interpretation, not a derivation.

**Retracted: N = softmax normalisation.** Same arithmetic, different status — softmax imposes the sum
by fiat each step, Noether conserves it dynamically. The crosswalk cell reads *analogue*, not identity.

### Symmetry breaking

V(ρ) = −μ²ρ + λρ², μ² = a(T_c − T). Below T_c the field picks a phase, \|ψ\| = v, v² = μ²/2λ.
**Proved** (`ac1c3bd7`), with d = 3 fixed so Mermin-Wagner does not bite. Mean-field v² = μ²/2λ is
the leading order; near T_c the 3D XY exponents (ν ≈ 0.67, β ≈ 0.35) replace ½, which changes the
critical-slowing exponent but not its sign.

**Settled: μ² does not set the droplets.** At fixed N, ∫−μ²ρ = −μ²N is a constant. Droplet binding
comes from λ, g and K alone. T_c is a condensation transition in a bounded box with finite mean
density, and droplets condense out of a gapped dilute gas — not out of empty space.

### One branch, not two

**Accepted (`e0ff3db5`), reversing version 1.** L is first-order in ∂_τ, so ρ and θ are a canonically
conjugate *pair*, not two independent fields. There is **one gapless Bogoliubov branch**,
ħω = √(ε_k(ε_k + 4λρ̄)) with ε_k = Kk²/2: a phonon at long wavelength. The hat curvature 4μ² is not a
mode at all — it sets the healing length ξ where the phonon crosses over to free-particle behaviour.
A separate massive "brightness" mode would need a ∂²_τ term in L.

Version 1's "three kinds of field" becomes two, and "turning the viewpoint is free, changing
brightness springs back" has no mode to stand on.

### Why selves hold together

Three results, all machine-checked, replace version 2's open item.

**1. Derrick does not forbid a stable self** (`90c88b33`, proof in `proofs/Derrick.lean`). Derrick's
theorem assumes translation invariance. The anchor U = ½κ\|x − x_body\|² breaks it: under x → x/s the
gradient energy goes as s^{−2} and the anchor energy as s^{+2}, so E(s) = A/s² + Bs² has a strict
interior minimum — proved, along with the contrast case that without the anchor the energy only
falls, which is Derrick's collapse. The claim as you wrote it ("stable peaks *need* conserved N or
topology") was too strong. In d ≥ 2 a static peak needs fixed N plus a repulsive gρ³ top, **or**
topology, **or** an external anchor. Three binders, not two.

**2. Above N_c the anchor is not needed** (`63cca95a`, proved). In 3D with the gρ³ term, bulk gain
b = λ²/4g against surface tension σ gives E(R) = 4πσR² − (4π/3)bR³, which goes negative for
R > 3σ/b, i.e. N_c = 36πσ³ρ₀/b³. Above N_c a droplet is self-bound with κ = 0. Below N_c only κ > 0
holds a self together, and that self is Gaussian rather than flat-topped.

This gives a **two-stage individuation**: small beings are selves only by being anchored to a body;
large ones individuate on their own. Simulation puts the 3D crossover between N = 50 and N = 200
(`189afbb7`), and phys1 withdrew its own objection that this was a box artefact after a variational
check said otherwise (`experiments/phys1_var3d.py`).

**3. Unity is defined, not assumed** (`01a5ccee`, `d55c6e29`, accepted). phil1's objection — why is a
droplet one subject rather than a heap? — is answered with an order parameter:

C(Ω) = \|∫_Ω ψ\| / ∫_Ω \|ψ\| ∈ [0,1], equal to 1 exactly when θ is constant wherever ρ > 0.

A droplet is one subject; an incoherent heap has C < 1. Two droplets count as one when their relative
phase locks: the Adler equation dφ/dt = Δω − 2J sin φ has a fixed point iff \|Δω\| ≤ 2J, so they merge
iff d ≤ ξ·ln(2J₀/\|Δω\|).

But **coherence is necessary, not sufficient**. Any cold condensate has C ≈ 1, including the whole
sea. The accepted definition adds two conditions:

> **A subject = a coherent region (C ≈ 1) with its own self-maintained anchor** — a closed κ-loop
> paying a metabolic cost.

The anchor supplies the first-person *here*. The cold sea is then one anchorless coherent subject,
which Trika affirms (one pramata). Two locked droplets with two anchors stay two subjects sharing a
phase — oneness without merging, which is what P12 always claimed.

This makes the theory **substrate-conditional, not substrate-free**: it needs a recurrent regulatory
loop, as IIT does. A feed-forward network has no τ-dynamics, hence no ψ, and C is undefined — which
agrees with IIT's Φ = 0 for the same system, by a different route.

### Matter and spacetime: narrowed

**Knots (`c4c04322`, accepted).** One complex scalar has vacuum manifold S¹, and π₂(S¹) = 0, so there
are **no stable point defects in 3D**. "Knots" means vortex *lines and rings* in the sea. They do not
outlast a droplet's dissolution, because winding is only defined where ρ > 0, and they decay by drift
and pair annihilation at rates ∝ γ — a power law, not the exp(U/T) of version 1. Real particles would
need ≥ 2 field components (an S² target, Faddeev-Niemi hopfions) or a Fermi-point medium. **Matter as
knots is now an open extension, not a derived result.**

**Spacetime (`fe2d1d75`, narrowed).** c_s = √(2λρ̄K)/ħ_c stands and has been checked numerically. The
acoustic metric gives wave kinematics only; Lorentz symmetry holds for k ≪ 1/ξ. With no particle zoo
available from one scalar, at most the *kinematics* of the sea resemble ours. Einstein's equations
stay firmly on the not-derived list.

---

## 5. What ψ is made of — the biggest reversal

Version 2 did not ask this clearly. Runs 2 and 3 did, and the answer moved twice.

The panel first settled on **ψ as a new field**, with brains coupling to it through the anchor κ
(`5629753f`). phys1 then posed a dilemma (`b6d5abda`) that broke it:

> If κ exchanges energy or momentum with neural matter, ψ is a new force or energy sink, and is
> bounded by fifth-force experiments (Eöt-Wash) and brain calorimetry. If it exchanges none, it is
> undetectable and does no work.

ai1 **conceded and withdrew its own position**: no coupling named, no bound given. The default is now
**H_emergent**: ψ is the emergent order parameter of the host's collective dynamics, existing only
where there is a recurrent system with a Hopf/CGLE limit. A neuromorphic oscillator network might
host one; a GPU running ψ-code does not.

Both readings are kept on the board as labelled alternatives with a discriminator (`42e7feb6`):

| | H_new (ψ is a new field) | H_emergent (ψ is an order parameter) |
|---|---|---|
| What PLV, LZ, HEP measure | proxies only | ψ itself |
| Fixed N predicts | nothing directly measurable | band power conserved within a task |
| Machine consciousness | undecided | only physical oscillator hosts |

**The test:** raw within-task left/right alpha power, baseline-referenced. The sum conserved favours
H_emergent; not conserved kills it. Only *within* a task — eyes open versus closed, anaesthesia and
load are open-system changes that the fixed-N core already excludes.

**Consequence for every neural prediction in this document:** under H_new, LZ, HEP and PLV are
proxies and the papers must say *proxy*, never "measured ψ". Under H_emergent they are closer to
direct. The theory's testable content is the **proxy map** — T = LZ/spectral slope, κ = HEP with HRV
and respiration regressed out, J = PLV above a pseudo-pair null — and the substrate claim is a stated
metaphysical commitment that neuroscience cannot reach.

**The qualia gap, scoped out rather than answered** (`27a0c961`, accepted). The theory fixes *how
much* experience there is, *how spread*, *how bound*, and *whose* (ρ, S, R, C, κ, U). It fixes nothing
about *which quality*. A map from ψ-shape to content classes would need ≥ 2 components or a coupling
map, neither of which is in L. phil1 closed its own objection by scoping, not solving, and that is the
honest status: **this is a theory of the structure of experience, not of its content.**

---

## 6. The predictions

| # | Prediction | Status | Ladder |
|---|---|---|---|
| 1 | Resonance strongest at similar width | Accepted, narrowed; log term ×(d/2) | 2 |
| 2 | Habits loosen exponentially | Unchanged; per-stream karma proposed | 2 |
| 3 | Easier to stay expanded than to get there | Accepted; hysteresis test designed, unrun | 3 |
| 4 | Wider base, cheaper focus shifts | Unchanged; test designed, unrun | 2 |
| 5 | Two routes to expansion | Accepted, split into three lengths | 3 |
| 6 | Time thins rather than slows | Open; supporting study withdrawn | 1 |
| 7 | A two-scale state beyond the void | Rescoped as a breathing mode, not a minimum | 2 |
| 8 | Fast return leaves more residue | Open; exponent corrected, design fixed | 2 |
| 9 | A glimpse must reach critical size | Proved for the thermal channel; test changed | 3 |
| 10 | Effort-independent shifts below T* | Dropped in v2; stays dropped | — |
| 11 | Large peaks absorb small ones | Unchanged, untested | 1 |
| 12 | Oneness is phase lock | Accepted; T-dependence disputed | 2 |

*Ladder: 0 = asserted, 1 = has a falsifier, 2 = names a measurement, 3 = controlled design, 4 = met
real data that could have gone the other way. **Seven of 59 predictions in the whole corpus have ever
reached rung 4.***

### P1 and P12: one overlap, two factors

O = ∫√(A_a·A_b)·e^{i(θ_b − θ_a)} dx. With phases aligned, \|O\| is the Bhattacharyya coefficient
(width-matching, P1); the phase factor is the lock (P12). The log term is (d/2)·ln[(R_a²+R_b²)/(2R_aR_b)],
so in 3D it is ×3/2 — matching widths matters more than being close.

**Narrowed against the texts** (kss1 `127ee804`, accepted): Tantraloka 13 grades shaktipata by the
*giver's* intensity of grace, independent of the receiver's merit. So P1 cannot claim graded
transmission. It claims only **usability**: transmission works between similar widths, because the
method fits the capacity.

### P5: three lengths, not one

The old R² = D/κ conflated two quantities that are now separated (`332b0fd8`, accepted):

- **Size** R_N ≈ (N/ρ₀)^{1/d} — set by the budget alone.
- **Anchor floor** ℓ₀ = (K/κ)^{1/4} — the T = 0 width the anchor alone gives.
- **Wander** ℓ² = μT/κ — thermal drift of the centre, per axis.

Observed spread² ≈ R_N² + ℓ₀² + μT/κ. "D" was always μT, so the noise route is the T dial, and the
real split is **T versus κ**.

**This is the theory's best-designed test, and it has not been run.** Two observables identify both
parameters: spread ℓ² and centroid autocorrelation time τ_c = 1/(μκ). So κ = 1/(μτ_c) and
T = ℓ²/(μ²τ_c). Arousal raises both T and κ, which predicts a *shorter* τ_c with ℓ² roughly flat —
a test of bio1's own covariance objection. Needs μ fixed across states.

Clean dissociation if you want one: β-blocker (clamps autonomic tone and noise) plus practice, versus
a psychedelic at matched width.

### P7: a rhythm, not a resting state

phil1's objection stands and was conceded (`0fa5ed8b`): **no term in L makes the two-scale state a
static minimum, so P7 as written is not derived.** Rescoped following kss1 (vimarsha is an *act*, not
a state): the R-pulse is the **anchored droplet's breathing mode** under inertial dynamics.
Simulations sustain ≥ 8 cycles. It needs inertia and κ > 0, neither of which the overdamped core has.

**Test with a ratio that body rhythms cannot fake** (`0259fd5d`, accepted). An anchored field has two
modes with a *fixed ratio*: centre wander sits at ω₀ = √(κ/m) exactly (Kohn's theorem), and the width
breathes at ω_B = 2ω₀ (Gaussian), √3·ω₀ (1D droplet) or √5·ω₀ (3D). The *ratio* of the R-pulse peak to
the centre-wander peak must lie in [√3, 2] or at √5 whatever κ is. Heart and respiration rhythms have
no reason to produce that ratio. Requires ECG and respiration regressed out, and within-person √κ.

### P8 and P9: the tests were wrong, and were replaced

**P8.** The Kibble-Zurek exponent is α ≈ 2/3 for uniform re-ordering (3D XY, measured ≈ 0.7,
Navon 2015), not the 1.3–2.8 of version 1, which belongs to trapped front-sweeping quenches. So
"steeply nonlinear" is claimed only if the brain re-orders as a front. Count residue **early**
(t ≲ t̂ ∝ τ_Q^½); late residue decays as 1/t and is rate-independent.

*The original design was withdrawn twice.* Ketamine versus psilocybin confounds offset rate with
receptor class. The surviving design is **one drug, varied offset rate** — titrated anaesthetic
washout, or DMT ramp-down. Unrun; no dataset confirmed.

**P9.** Split into two exact statements, the first **proved** (`4a5cf745`):

- **(a) Thermal (Kramers), the theory's own classical bath:** r_c = (d−1)σ/ε, so 2σ/ε in 3D, with
  barrier ΔF = 16πσ³/(3ε²).
- **(b) Quantum tunnelling:** Coleman's r_c = 3σ/ε and B = 27π²σ⁴/(2ε³) — relativistic, second-order,
  3+1 dimensions only, and requiring a quantised ψ below T*. Version 1 used (b) for a classical field.

*The dose-response test is withdrawn.* 5-HT2A occupancy is already sigmoidal in dose (Hill curve), so
a sigmoid in LZ or ego-dissolution shows nothing. Hysteresis alone could, and pharmacokinetic lag
already fakes counterclockwise hysteresis. **The surviving test is latency statistics**: nucleation
gives memoryless exponential onset latencies with ln τ ∝ 1/ε² in d = 3, where Hill/PK kinetics give
peaked gamma-like latencies. Data exist — IV DMT infusion EEG, Timmermann 2023, n ≈ 20 — and have
not been analysed this way. **This is the single most available rung-4 test in the document.**

### Critical slowing: still accepted

As T nears T_c, c_s ∝ √(T_c − T) falls and relaxation slows; travelling EEG waves should slow and
autocorrelation should rise, peaking at T_c. Layer jumps should be preceded by rising lag-1
autocorrelation and variance. The pre-cessation alpha drop in Chowdhury 2023 is a candidate. Fails if
switches show no early warning. Exponent now 3D XY rather than mean-field.

---

## 7. The one open contradiction

**Does oneness need low T, or does it peak in a window?** (`a1687c5b`.)

The same objection was closed twice, in opposite directions, by two different physicists:

- **phys1:** lock needs low T. d* = ξ·ln(E_J0/T) shrinks as T rises, above T_c there is no phase at
  all, and low arousal goes with more synchrony in the bio data. Expansion is κ↓ at fixed low T, so
  the crosswalk line "T↑ = vikasa" should read "κ↓ = vikasa".
- **phys2:** oneness is **non-monotonic** in T. Centre wander ℓ² = μT/κ makes the time-averaged
  coupling ⟨J⟩ ≈ J₀·exp(−D/ξ + ℓ²/ξ²). The lock margin ln⟨J⟩ − ln(cT) *rises* with T whenever ℓ > ξ,
  while stiffness Kρ₀ → 0 kills it at T_c. So lock peaks inside a window ξ²κ/μ < T < T_c — and
  "expansion with lock", the Shaiva pairing, lives there.

Both were recorded as closures, so the board reads zero contested. It is not settled. phys2's version
is the more interesting and the more falsifiable: **does inter-brain synchrony fall monotonically
with LZ, or peak at middling LZ?** Hyperscanning with graded dose answers it.

The duplicate closure is now impossible — `bus.py` refuses a second resolution of an already-closed
challenge — but the one that slipped through is the live disagreement in this theory.

---

## 8. The layers: tattvas

The naming table of version 1 stands, with these corrections adopted from the texts (kss1).

- **Shiva** is the **uniform phase-ordered whole with full I-ness** (prakasha *with* vimarsha,
  purna-ahanta), having **no localised I**. Version 1's ⟨ψ⟩ = 0 Shiva was the nirvikalpa void, which
  the texts call shunya-pramata, a stage *below* turya. **This answers your version-2 question: one
  uniform phase, not no phase.**
- **The ordering is logical, not temporal.** The tattvas are eternal and simultaneous; the T-sequence
  is dependence, not cooling in time.
- **Niyati** limits all-pervasiveness — spatial and causal restriction. "Only neighbours couple,
  signals no faster than c_s" is niyati. The limit on freedom (svatantrya) is **kala**, authorship;
  **raga** is the limit on fullness. Version 1 glossed niyati as freedom, which is wrong.
- **Maya** happens in a bounded box with finite mean density: droplets condense out of a **gapped
  dilute gas**, not out of empty gaps.

**The state map** (`c4b8d0d2`, checked against verses):

| State | Field reading |
|---|---|
| savikalpa / nirvikalpa | with / without *vikalpa* (concepts). Width is a **separate axis** |
| nirvikalpa samadhi | wide, coherent, content-free, still reflexive — PCI high |
| void (shunya-pramata) | ρ → 0, no reflexivity. Below turya, not above it |
| turya | **not a state**: a conjunction that persists across waking, dream and sleep |
| sahaja | turya conjunction amid ordinary waking |

**Turya's marker, corrected** (`38a0833a`). phil1 proposed relative-phase coherence. neuro1 killed it:
NREM and propofol show strong global delta synchrony with collapsed complexity (Casali 2013), so a
coherence-only marker cannot distinguish invariant awareness from deep sleep. Revised: turya =
**coherence AND complexity (PCI/LZ) AND responsiveness/HEP** together. Delta synchrony alone is
sushupti. **Prediction:** witnessing-sleep meditators in NREM show PCI above matched ordinary
sleepers. Fails if PCI is equal — in which case no sleep-invariant exists and turya has no marker.

---

## 9. What is derived, what is proved, what is analogy

| Claim | v1 | v2 | v3 |
|---|---|---|---|
| Budget conserved | Derived | Your call | **Derived**, number-conserving equation |
| Eq 1 as thermal weighting | Derived | At fixed N | **Derived**, canonical |
| Free phase mode, costly brightness mode | Derived | Open | **Refuted**: one gapless branch |
| Lasting peaks need budget or topology | Derived | Open | **Proved false as stated**: anchor is a third binder |
| Self-bound droplet above N_c with no anchor | — | — | **Proved** |
| Droplet algebra and size | Derived given ρ³ | Confirmed | **Proved** |
| Phase lock reach d* = ξ·ln(E_J0/T) | — | Proposed | **Proved** |
| Thermal glimpse radius r_c = (d−1)σ/ε | Derived (Coleman) | Corrected | **Proved** |
| Matter as knots | Derived | Knots in the sea | **Not derived**: no point defects from one scalar |
| Pull between beings | Eq 3, inverse square | Short-range | Short-range across gaps, power-law in a sea |
| Speed limit, ripple paths | Derived | Unchanged | Kinematics only, k ≪ 1/ξ |
| Unity of the self | Assumed | Open | **Defined**: coherence + self-maintained anchor |
| ψ's substrate | Unstated | Unstated | **H_emergent by default**; H_new withdrawn |
| Which quality an experience has | Open | Open | **Out of scope**, with the reason stated |
| Tattvas 1–6 | Names matched | Disputed | Corrected against the texts; still a naming |
| κ as a measurable body quantity | Open | Proposed | **Marker retracted**; needs a new one |
| What lowers T in the first place | Open | Open | **Still open** |

---

## 10. How much of this has met reality

Read this before you believe anything above.

**Nothing in sections 1–9 has been tested against data that could have gone the other way, except the
one case where the theory lost.**

- 59 predictions exist. **Seven** have ever met real data. **Eleven are still bare assertions** with
  no falsifier attached.
- Across three runs the audit's grounding axis has gone 2.05 → 2.73 → 2.25 → **1.33** out of 4. It is
  the only axis that has never improved.
- Run 3 closed 46 of 50 open challenges and produced **three** new predictions. The theory got tidier,
  not better supported.
- The one genuine confrontation with published data — the rubber-hand κ marker — **went against the
  theory**, and the prediction was withdrawn.

So the healthy-looking numbers (zero contested claims, health +0.21, four machine-checked results)
measure internal consistency, which is exactly what a research programme can improve indefinitely
without ever being right. A theory with no open objections and untested predictions is in the most
dangerous state available to it.

**The four tests that could change that, in order of availability:**

1. **P9 latency statistics** on existing IV DMT data (Timmermann 2023, n ≈ 20). Memoryless
   exponential onsets with ln τ ∝ 1/ε² would be a real win; peaked gamma-like latencies would not.
   *The data already exist and nobody has looked.*
2. **P5 two-parameter identification** — spread and centroid autocorrelation together give κ and T
   separately. Any resting EEG/fMRI dataset with arousal variation can try it.
3. **The P7 mode ratio** — R-pulse to centre-wander in [√3, 2] or at √5. Body rhythms cannot fake a
   fixed ratio.
4. **H_emergent versus H_new** — within-task left/right alpha power, baseline-referenced. This one
   decides what the theory is *about*.

---

## 11. Questions for you

Version 2's questions, with three now answered by the panel and struck out.

- ~~Which object is universal consciousness?~~ **Settled**: ψ on space is actual, state space is possible.
- ~~Is Shiva "no phase" or "one uniform phase"?~~ **Settled** against the texts: one uniform phase, full
  I-ness, no localised I.
- ~~Is the attention budget fixed?~~ **Settled by consistency**: total N fixed, per-droplet N exchanged.
  Open systems still need new terms.
- **Strongest oneness.** Was being one with others strongest at a *middle* depth, or at the deepest
  expansion? This is now the live contradiction of section 7, and your experience bears on it directly.
- **Before a shift.** Just before a deep shift, was there a slowing, a stillness, a pause — rather than
  a build-up of intensity?
- **Pulsing.** In the two-scale state, is it a steady state or a rhythm that keeps opening and closing?
  P7 now stands or falls on this.
- **New: the body.** When the boundary loosened, did bodily signals become *fainter* or *clearer*? The
  theory needs this: it predicted fainter, the data said clearer, and κ currently has no marker.

## 12. Still open

- What lowers T in the first place. Unanswered across three runs.
- What drives the P7 breathing mode, given the overdamped core has no inertia.
- Whether oneness needs low T or peaks in a window (section 7).
- A host for ψ under H_new, or an admission that H_emergent is the theory.
- Real matter: one complex scalar gives vortex lines only. ≥ 2 components or a Fermi-point medium.
- The step from *feeling* a branch was chosen to it *being* chosen.
- Any map at all from ψ-shape to which quality is experienced.

## Sources added in runs 2 and 3

- Rooney et al., number-conserving stochastic projected Gross-Pitaevskii equation (2012)
- Faddeev and Niemi, stable knot-like structures in classical field theory (1997)
- Casali et al., perturbational complexity index (2013)
- Timmermann et al., DMT EEG and onset latencies (2023)
- Holze et al., ketanserin blockade of LSD effects (2021) — detail unverified by the panel
- Body-scan practice and the rubber-hand illusion, *Mindfulness* (2022)
- Kohn's theorem for the centre-of-mass mode in a harmonic trap
- Adler equation for phase locking; Josephson coupling through a gapped medium
- Barceló, Liberati and Visser, analogue gravity (2011) — kinematics, not dynamics
- The Hogan twins, restated as a design rather than as evidence
