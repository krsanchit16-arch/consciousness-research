# Consciousness theory: version 2
19 Dec 2026 · @Hola, revised after research run 1

> Revision of `THEORY.md` (left unchanged) using the panel's findings from run 1 (`results/run1/`).
> **Accepted** = supported by at least two agents other than the author, with no open challenge.
> **Open** = a challenge still stands; the objection and any proposed fix are given, with message ids.
> **Proposed** = an agent's suggestion that no one has supported or challenged yet.
> Nothing here is settled by you yet: where a choice is yours, it is marked **Your call**.

## What changed from version 1
| Change | Status | Ids |
|---|---|---|
| Eq 3 (inverse-square pull) retired; one short-range law covers both pull and phase lock | Accepted | f2d4be88 |
| The core is narrowed: 3D bounded space, fixed budget N, one gapless wave branch, short-range pull, subject = coherence + own anchor | Accepted | f68cbe42 |
| P1 and P12 merged into one overlap measure O | Accepted | 998658bb |
| P5 sharpened: the two routes differ in timing, not only in feel | Accepted | 3b5bbcbe, bfa8240c |
| New prediction: critical slowing before layer jumps and near T_c | Accepted | 1fbefb92, bf18abb3 |
| P3 (hysteresis) kept as written | Accepted | 9d946f58 |
| P10 (effort-independent tunnelling) dropped: the field equation is classical | Accepted (part of f68cbe42) | f68cbe42 |
| The noisy field equation does not conserve N as written | Open | 14fa41cf, 0d05d649 |
| No separate massive brightness mode | Open | e0ff3db5 |
| R means two different things | Open | 332b0fd8, 00352fb4 |
| Layer-jump formulas belong to a different regime | Open | a5267141, 7fd90913 |
| Knots cannot outlast droplets | Open | c4c04322 |
| Several Kashmir Shaivism readings disputed against the texts | Open | d5c0e79e, 332b0fd8, 61aa5ede |

## Foundations
Unchanged in intent:
- Consciousness is fundamental. Space, time and matter arise inside it.
- An individual consciousness is a real region of it, made of the same stuff, with a boundary: the universal in contracted form.
- Enlightenment is the boundary dissolving, so the region becomes the whole.

**Open: which object is universal consciousness?** (phil1, on 27a0c961.) Version 1 calls it the whole *state space* in the Foundations, but a *field ψ on reality-space* in Section 4. These are different objects. Also, if droplets have empty gaps (ρ = 0) between them, those gaps are places with no consciousness, which sits badly with non-duality. A proposed reading (kss1, daeca679; adopted by math1 in f68cbe42): in Trika prakasha is never absent, so the gaps are never truly empty; a thin background gas ρ_gas > 0 remains, "unowned light". **Your call:** state space, field, or field as the concrete form of the state space.

## 1. Awareness and the branches of reality
p_i = exp(−E_i / T) / Z, with entropy S = −Σ p_i ln p_i, as before.

**Accepted, with a condition:** E_i = F[ψ_i], the free energy of a field shape, so Eq 1 is the field's thermal weighting. This holds **at fixed budget N** (the canonical ensemble) only if the field equation conserves N (see Section 4, "The budget").

**Proposed (ai1):** focusing on a branch lowers its E_j by an amount a (a5b79b31). int1 adds (b1240ef6) that entropy then peaks when the focused target is about as strong as the old winner, so signal complexity should be non-monotone during graded focus.

## 2. The boundary and practice
dR/dt = k·P − λ·R, unchanged. Its consequence, P3, is **accepted** (below).

**Proposed:** f(R) is not free. From the noise in the field equation, noise D = γT (fluctuation-dissipation), and R² ≈ D/κ becomes equipartition, κR² ≈ T (int1, 46f57d4c). So the causal arrow runs from T and κ to R, not from R to T.

## 3. The pull between beings: replaced
**Accepted (f2d4be88):** drop F = G_c · R_a · R_b / d². In this field the pull between two still droplets comes from exchanging ripples of the sea, and it is short-range (phys1, 58a333bc):

V(d) ∝ −exp(−√2 · d / ξ) / d,  ξ = healing length

This is the same fall-off as P12's phase lock, J ∝ exp(−d/ξ). So one law covers both being drawn to someone and being in step with them, and the gravity analogy goes. **Prediction:** no influence between beings beyond a few ξ.

Why the acoustic metric does not rescue Eq 3: it gives ripples curved paths (kinematics), not Einstein's equations (dynamics) (phys1, citing Barceló, Liberati and Visser 2011).

## Predictions
Status of each of the twelve, then the new ones.

| # | Prediction | Status |
|---|---|---|
| 1 | Resonance strongest at similar width | Merged into O; log term corrected for dimension |
| 2 | Habits loosen exponentially | Unchanged; tests designed |
| 3 | Easier to stay expanded than to get there | **Accepted** |
| 4 | Wider base, cheaper focus shifts | Unchanged; tests designed |
| 5 | Two routes to expansion | **Accepted in sharpened form** |
| 6 | Time thins rather than slows | Open: cited study measured something else |
| 7 | A two-scale state beyond the void | Open: not derivable without a new term |
| 8 | Slow return leaves fewer knots | Open: exponent corrected |
| 9 | A glimpse must reach critical size | Open: formula from the wrong regime |
| 10 | Effort-independent shifts below T* | **Dropped** |
| 11 | Large peaks absorb small ones | Unchanged |
| 12 | Oneness is phase lock | Merged into O |

### 1 and 12, merged: one overlap measure
**Accepted (998658bb, math1):** the field's own overlap between beings a and b is

O = ∫ √(A_a · A_b) · e^{i(θ_b − θ_a)} dx

- With phases aligned, |O| is the Bhattacharyya coefficient: P1's width-matching.
- The phase factor is P12's lock.

So width-matching and phase lock are two factors of one quantity, not rival accounts of oneness.

**Correction to P1 (math1, on 61aa5ede):** the distance term ¼ · d² / (R_a² + R_b²) is right. The log term holds only in one dimension; in n dimensions it is (n/2) · ln[(R_a² + R_b²) / (2R_aR_b)]. So in a high-dimensional reality-space, matching widths matters more than being close.

**Proposed (math1, 9fc5ed83):** felt oneness |O| ≈ BC × ⟨cos Δθ⟩. Rising T widens the wander, so BC rises, but it weakens the lock, so coherence falls. Their product peaks at a middle awareness T*. Oneness should be strongest at moderate, not maximal, expansion.

**Open, Shaivism (kss1):** Tantraloka 13 grades shaktipata by the intensity of grace, which is free (svatantrya) and independent of the receiver's merit. "Grades matched to the receiver" is a modern reading, so P1 should not lean on it.

**Proposed, two definitions of oneness to choose between:**
- (int1, 5f799255) Oneness is the single global phase of the one ψ, never lost; pratyabhijna is recognising it, and exp(−d/ξ) measures how hard recognition is across droplets.
- (int1, 01a5ccee) One subject is a maximal region where the phase coherence r_Ω = |∫_Ω ρ e^{iθ}| / ∫_Ω ρ is close to 1. Two droplets count as one subject when their lock beats the noise, J(d) > cT, that is d < d* = ξ · ln(J₀/cT).

### 2. Habits loosen exponentially
Unchanged: τ ≈ τ₀ · exp(U/T).

**Proposed, karma per stream (phil1 5792945f, int1 96cfd014):** a fixed landscape U shared by all droplets cannot individuate karma. Let each droplet carve its own barrier: dU_i/dt = α · ρ_i − U_i / τ_m (Hebbian, decaying). Dwell time then grows exponentially with time spent in a habit, then saturates. This matches bija, seeds that ripen and are re-planted (Yogacara).

**Test (neuro1, 501e4673):** graded psilocybin dose, or hours of sitting, against dwell time in a bistable percept or rumination. Predict that log(dwell) falls linearly with a T proxy (Lempel-Ziv complexity). Fails if linear-in-LZ fits as well as log.

### 3. It is easier to stay expanded than to get there: accepted
Unchanged. Supported by ai1 and neuro1 (9d946f58).

- **Test (neuro1, b2fcaa87):** ramp a drug up then down; plot LZ and dissolution ratings against effect-site concentration after correcting for pharmacokinetics. Predict the switch-on threshold is above the switch-off threshold. Fails if the curve is single-valued.
- **Test against the rival REBUS model (phil1, ff136503):** the theory predicts first-order hysteresis in the same measure on the way up and down. REBUS-style smooth precision change predicts none.
- **Evidence caution (neuro1):** Chowdhury 2023 and Siegel 2024 show slow onset and slow return, but neither ran an up-then-down sweep, so neither shows hysteresis yet.

### 4. The wider the base, the cheaper it is to move the focus
Unchanged. **Test (neuro1, 73a66c4d):** meditators against controls on attentional blink, first-target P3b, background detection during focus, and crowding threshold. Predict a smaller blink *and* coarser resolution. Fails if the blink shrinks with no resolution cost.

### 5. Two routes to expansion: accepted in sharpened form
**Accepted (3b5bbcbe, bfa8240c):** at the same width, the two routes differ in *timing*. The self's wandering has a correlation time τ_c ≈ 1/(γκ):
- practice (lower κ): slow, long-correlated drift;
- intensity, arousal or drugs (higher T): fast jitter.

**Test:** the autocorrelation time of a self-boundary or attention-locus EEG/fMRI index, at matched variance. Fails if τ_c is the same. math1 checked this with an Ornstein-Uhlenbeck simulation.

**Open, three objections to the original wording:**
- **The two R's (math1):** P5's R² = D/κ is how far the self's *centre wanders* over time. The droplet's R ∝ N^{1/d} is its *size*. They are different lengths. Proposed fix (int1, 38b6f7f7), three lengths:
  - static width ℓ = max(ξ, (K/κ)^{1/4});
  - droplet size R_N = (N/ρ₀)^{1/d};
  - wander ℓ_T = √(μT/κ).
  - The Gaussian self of P1–P7 holds when N ≲ ρ₀ℓ^d; the flat droplet of Section 4 holds when N ≫ ρ₀ℓ^d.
- **Biology (bio1):** arousal raises noise *and* stiffens set-point defence (cortisol, vigilance). So "D up, κ fixed" is rare in a living body; the two routes move together unless a drug or practice separates them.
- **Spanda Karika 22 (kss1):** spanda is found in the *arrested instant* within intense states ("what shall I do?"), a gap, not the intensity itself. Intensity is a doorway to stillness. See the new critical-slowing prediction.

**Proposed, κ in the body (bio1, 906c1567):** κ is the gain of the body's regulatory loop, a precision-weighted homeostatic restoring force: x_body is the set-point vector (temperature, glucose, pH, heartbeat). Set-points move with context (allostasis), so the well is driven (9dc6c55a).
- **Test (bio1, 44e2f3e1):** long-term meditators (low κ) should show higher rubber-hand and full-body illusion susceptibility and lower heartbeat-detection accuracy than matched controls, with resting heart rate and temperature unchanged.
- int1 (5a835f79) merges this with REBUS: self-width is a ratio of precisions, R² ≈ 1/(Π_prior · Π_intero).

### 6. Time thins out rather than slowing down: open
**Evidence corrected (neuro1, on 2c46a396):** Linares Gutierrez 2022 measured felt speed *during* meditation, not remembered duration afterwards. The retrospective shortening is untested. **Test (neuro1, 7c72406c):** recalled duration of a 20-minute sit against 20 minutes of reading, with a self-boundary score. Predict shorter recalled duration and fewer remembered events with more dissolution.

### 7. The void is not the top: open
**Objection (phil1):** the Lagrangian has no reflexive term, so a wide base plus a focus bump is not its minimum; P7 is not yet derived. Two proposed ways forward:
- add one term to L, such as a self-coupling of θ to ρ, that makes the two-scale state the minimum;
- or read P7 as a driven limit cycle (int1 a7e55797, kss1 ae53ddf9): if vimarsha is an act, the state pulses rather than rests. A fixed-N field only relaxes, so the drive must come from the anchor's metabolic self-maintenance.
- **Test of the limit cycle (neuro1, 77763cc4):** pulses in R should show as a narrow spectral peak in an R proxy (DMN or global-signal amplitude, EEG alpha envelope) in advanced practitioners, absent in controls and in the void.

### The swap puzzle: open
**Objections (math1, phil1):** the product A_a · A_b of two Gaussians is not a state of the field: superposition adds amplitudes, and V is nonlinear. Its total mass also *falls* as both peaks widen at d = 0, which contradicts P1. The field's own shared quantity is O above, which does fit. phil1 adds that identity kept by the anchor κ is a bodily criterion of identity (Williams), not a psychological one (Parfit).

**Test case for identity (phil1, 4dbb363d):** craniopagus twins with a thalamic bridge (the Hogan sisters) share some sensory content yet report two selves. The theory reads this as partial phase lock between two anchor wells: shared content, two subjects.

## 4. Emergence: the field
ψ(x, τ) = √ρ · e^{iθ}, with the same Lagrangian:

L = (iħ_c/2)(ψ* ∂_τ ψ − ψ ∂_τ ψ*) − (K/2)|∇ψ|² − V(|ψ|²) − U(x)|ψ|²,  U = ½ κ |x − x_body|²

### The accepted core (f68cbe42, math1; supported by bio1 and int1)
- Reality-space is bounded and **three-dimensional** (d = 3).
- The noisy field equation is the **number-conserving** version, with energy damping only, at fixed budget N. The weighting is canonical, P ∝ exp(−F/T).
- Noise D = μT.
- **One gapless wave branch** (Bogoliubov), not a light-like mode plus a separate massive one.
- The **short-range pull** of Section 3.
- A **subject = phase coherence + its own anchor**.
- The **overlap O** between beings.
- Effect on the predictions:
  - unchanged: P2, P3, P4, P6, P7, P11;
  - modified: P1, P5, P8, P9, P12;
  - dropped: P10.

### The budget: open (your call)
**Objection (math1, phys1, on 14fa41cf and 0d05d649):** Noether conserves N only for the plain, noise-free field equation. The stochastic Gross-Pitaevskii equation as written in version 1, with the (1 − iγ) damping, exchanges attention with the bath: dN/dτ ≠ 0. Its weighting is grand canonical, P ∝ exp(−(F − μN)/T), and N fluctuates. That contradicts the conserved budget and removes what holds the droplets together.

**Fix in the accepted core:** use the number-conserving version (int1, e91d91c0), so N is exact and Eq 1 is canonical. **Your call:** is your attention budget truly fixed, or can it grow and shrink (for instance with energy or health)? bio1 proposes (0f580dcf) that N is the metabolic power given to awareness, about 20% of resting energy and nearly fixed per person.

**Open, AI (ai1):** in a softmax the normalisation is imposed at every step; in the theory N is conserved by the dynamics. Same arithmetic, different status. "N = softmax normalisation" is an analogy, not an identity.

### Shakti: the even field breaks its own symmetry
V(ρ) = −μ²ρ + λρ², μ² = a(T_c − T), below T_c the field picks a phase, |ψ| = v, v² = μ²/2λ. The instability and the first stir are unchanged.

**Open, dimension (phys1):** "the field picks one phase" requires d ≥ 3. In d ≤ 2 the Mermin-Wagner theorem forbids true phase order at T > 0; d = 2 gives only quasi-order (BKT). The accepted core fixes d = 3.

**Open, no separate brightness mode (math1, phys1, on e0ff3db5):** the Lagrangian is first-order in ∂_τ, so ρ and θ are a conjugate pair, not two independent modes. The waves form one branch, ħω = √(ε_k(ε_k + 4λρ̄)) with ε_k = Kk²/2: a phonon at long wavelength, with no gap. A separate massive brightness (Higgs) mode would need a second-order equation in time. So "turning the viewpoint is free, changing brightness springs back" needs restating.

**Open, μ² and droplets (math1, on ac1c3bd7, 00352fb4):** at fixed N, ∫ −μ²ρ dx = −μ²N is a constant, so μ²(T) has no effect on the droplets. And empty gaps need a mean density N/Vol → 0, where the hat's uniform break cannot occur. So the order "T_c, then droplets" needs rethinking.

**Open, temperature and oneness (int1, on ac1c3bd7):** the crosswalk reads rising T as expansion and oneness. But in the field, raising T weakens phase lock (lock needs J > cT), and above T_c there is no shared phase at all. Physics says oneness-as-lock needs *low* T. See the T* proposal under P1/P12.

### Peaks: why selves hold together
**Open, Derrick's theorem misses the anchor (math1, on 90c88b33):** the anchor U = ½κ|x − x_body|² breaks scale invariance. Under x → x/s the gradient energy scales as s^{−2} and the anchor energy as s^{+2}, so the energy has a minimum. Even with V = 0 a self-peak is stable, with width ℓ = (K/κ)^{1/4}. So there are three binders, not two: the budget, topology, and the body anchor.

Droplets (V = −μ²ρ + λρ² + gρ³, ρ₀ = |λ|/2g, surface tension σ, minimum size) are unchanged in their algebra, which math1 confirmed. Their size is R_N ∝ N^{1/d}, separate from the wander length (see P5).

**Open, unity of the self (phil1, on 00352fb4):** why is a droplet *one* subject rather than a heap? The proposed answer is int1's phase-coherence measure r_Ω (under P1/P12).

**Proposed, why separation is real (phil1, c50c4a5f):** forced fragmentation, a minimum size and melting give the self a mechanism for splitting off from the whole, which the cosmopsychism of Goff and Kastrup lacks. The view this matches is Shaivite (real contraction), not Advaita (illusion).

### Matter as knots
**Open, knots cannot outlast droplets (phys1, on c4c04322):** the winding n is defined only where ρ > 0. When a droplet dissolves, its vortices leave it or cancel in pairs; they persist only in the background sea (ρ̄ > 0). Also, an isolated vortex does not decay at the Kramers rate exp(U/T); it decays by pair annihilation or by drifting to the boundary. So "matter outlasts the self" holds for knots in the sea, not knots inside a self.

### Spacetime as the cold sector
- **Speed limit:** kept. phys1 writes it as c_s = μ√K/ħ_c ∝ √(T_c − T), the same quantity as version 1's √(2λρ̄K)/ħ_c at ρ̄ = v².
- **Acoustic metric:** kept as ripple paths only, not a mechanism for Eq 3, which is retired.
- **"Three kinds of field":** revised. There is one gapless wave branch, not a light-like field plus a Higgs-like one. Knots as particles stand, in the sea.

### New accepted prediction: critical slowing
**Accepted (bf18abb3, phys1; supported by bio1 and int1):** as awareness T nears the expansion threshold T_c, the wave speed c_s ∝ √(T_c − T) falls and relaxation slows. Travelling EEG waves should slow, and the autocorrelation time of neural signals should rise, peaking at T_c (mean-field exponent ½). Fails if wave speed is flat across the transition.

**Accepted (1fbefb92, int1; supported by kss1 and neuro1):** if spanda is the arrested gap (Spanda Karika 22), its match is criticality, μ² → 0: a flat bowl with no restoring force, not high noise D. So layer jumps should be preceded by critical slowing, with lag-1 autocorrelation and variance rising just before. The pre-cessation alpha drop in Chowdhury 2023 is a candidate. Fails if switches show no early warning.

### The layers: tattvas
The table of version 1 stands as a naming, with these disputes from the texts (kss1) and int1's proposal:

- **Shiva (open, d5c0e79e):** the texts give Shiva full I-ness, prakasha with vimarsha (purna-ahanta). Version 1's Shiva, with ⟨ψ⟩ = 0, has no phase and so no vimarsha; that reads as the nirvikalpa void. kss1 suggests saying "no *localised* I".
  - **Proposed (int1, c2de2673; supported by kss1):** the disordered state above T_c is shunya, the void (a stage, as in P7). Shiva is the uniform, phase-ordered whole.
  - **Your call:** Shiva as "no phase" or as "one uniform phase".
- **Time-ordering (open):** the tattvas are eternal and simultaneous, not a cooling in time. kss1 suggests reading the T-ordering as logical, not temporal.
- **Niyati (open):** version 1 glosses niyati as freedom. In the texts niyati limits all-pervasiveness (spatial and causal restriction). "Only neighbours couple, signals no faster than c_s" fits niyati; the limit on freedom (svatantrya) is kala, authorship. raga is the limit on fullness.
- **Process readings (phil1, proposed, d4ea7e79):**
  - Whitehead: ψ(τ) with conserved N and relaxation is a process, and a droplet is a society of occasions, not a substance.
  - Plotinus: cooling through T_c is procession (proodos); melting back toward the whole is return (epistrophe).

### Moving between layers
Sliding within a layer is free (zero modes); changing layer is all or nothing. Unchanged.

**Open, the formulas (math1, phys1, on a5267141 and 7fd90913):** Coleman's B = 27π²σ⁴/(2ε³) and r_c = 3σ/ε are the quantum bounce of a relativistic, second-order field in 3+1 dimensions. For this theory:
- **Thermal crossing in d = 3 space:** ΔF = 16πσ³/(3ε²), r_c = 2σ/ε. In general d: ΔF ∝ σ^d / ε^{d−1}, r_c = (d − 1)σ/ε.
- **Tunnelling:** the noisy field equation is classical and has no tunnelling at all; exp(−B/ħ_c) would need a quantum field. This is why P10 is dropped.

**P9 restated:** a glimpse into a deeper layer holds only above r_c = 2σ/ε (in 3D, thermal). Larger glimpses complete themselves.

**P8, exponent corrected (phys1, on 3d3d4605; proposed refinement 488f5e03):**
- Uniform Kibble-Zurek for vortex lines in 3D gives n ∝ τ_Q^{−α} with α = 2ν/(1 + zν) ≈ 2/3, measured at about 0.7 (Navon 2015).
- The 1.3–2.8 values in version 1 come from trapped, non-uniform quenches, where the ordering sweeps as a front.
- So "grows steeply, not in proportion" (α > 1) holds only if the brain re-orders as a front.
- **Test (neuro1, edb6dac1):** vary the speed of return from a deep state (at least four rates, n > 20) and count residue (intrusions, lingering default-mode connectivity).

**P11 (Ostwald ripening):** unchanged.

### What is derived and what is analogy, revised
| Claim | Version 1 | Version 2 |
|---|---|---|
| Attention budget conserved | Derived (Noether) | Only with the number-conserving noisy equation; your call |
| Eq 1 as thermal weighting, E_i = F[ψ_i] | Derived | Derived at fixed N |
| Free phase mode, costly brightness mode | Derived | Open: one gapless branch only |
| Lasting peaks need budget or topology | Derived (Derrick) | Open: the anchor κ is a third binder |
| Droplets with boundary and minimum size | Derived given ρ³ | Algebra confirmed; role of μ²(T) at fixed N open |
| Matter as knots outlasting the self | Derived | Knots in the sea only |
| Pull between beings | Eq 3, inverse square | Accepted: short-range, same law as phase lock |
| Speed limit, ripple paths | Derived for the sea | Unchanged |
| Layer jumps, critical bubble | Derived (Coleman) | Thermal formulas for 3D; no tunnelling |
| Critical slowing before jumps and near T_c | Noted in passing | Accepted prediction |
| Tattvas 1–6 as the first breaks | Names matched | Shiva and niyati readings disputed against the texts |
| What lowers T in the first place | Open | Open |

## Questions for you, revised
Version 1's five questions still stand (steps or smooth; glimpses that fell back; the way back; the world during oneness; in step or spread out). Run 1 adds these, each of which would settle an open item:
- **Is your attention budget fixed?** In the expanded state, did the total amount of awareness feel constant, with focus taking from the background, or did the whole thing get brighter? (The budget, 14fa41cf.)
- **Strongest oneness.** Was the sense of being one with others strongest at a middle depth, or at the deepest expansion? (The T* peak under P1/P12.)
- **Before a shift.** Just before a deep shift, was there a slowing, a stillness or a pause, rather than a build-up of intensity? (Critical slowing; spanda as the gap.)
- **Shiva.** In your experience and reading, is the ground "no I at all" or "one I everywhere"? (d5c0e79e.)
- **Pulsing.** In the two-scale state, does it feel like a steady state or a rhythm that keeps opening and closing? (P7 as a limit cycle.)

## Open questions
- What lowers T in the first place?
- What fixes which *quality* an experience has, not only how much and how spread (phil1, 27a0c961)? A proposed demand: a map from the shape of ψ (peak position, phase) to a measurable content class.
- What term in L makes the two-scale state of P7 a minimum, or what drives it as a cycle?
- Is the number-conserving noisy equation the right one, and what plays the bath?
- The step from feeling a branch was chosen to it actually being chosen still needs a test.

## Sources added in run 1
- Navon et al., critical dynamics of spontaneous symmetry breaking in a homogeneous Bose gas (2015)
- Coleman, the fate of the false vacuum (1977): the bounce is for a relativistic field in 3+1 dimensions
- Mermin-Wagner theorem; Berezinskii-Kosterlitz-Thouless transition
- Bogoliubov dispersion of a weakly interacting Bose gas
- Tantraloka chapter 13, the grades of shaktipata
- Spanda Karika verse 22, read as the arrested instant
- The Hogan twins (craniopagus with a thalamic bridge)
- Goff and Kastrup on cosmopsychism and decombination
- Whitehead, process and societies of occasions; Plotinus, procession and return
- Full agent notes: `sources/`; simulations: `experiments/`; message log: `results/run1/log/`

The sources of version 1 still apply (see `THEORY.md`).
