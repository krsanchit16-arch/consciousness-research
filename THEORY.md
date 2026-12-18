# Consciousness theory: first equations
18 Dec 2026 · @Hola

> Seed theory, written by the human. Agents never edit this file.

A working model, rebuilt from scratch. It is a mathematical picture that fits the experiences described, not a proof that they are literally how reality works.

## Foundations
- Consciousness is fundamental. Space, time and matter arise inside it.
- Universal consciousness is the whole space of possible states (like a state space in quantum theory, not a field sitting on top of space).
- An individual consciousness is a real region of that space, made of the same stuff, with a boundary. Not a shadow or projection: in Kashmir Shaivism's terms, the universal in contracted form.
- Enlightenment is the boundary dissolving, so the region becomes the whole.

## 1. Awareness and the branches of reality
Let the possible next realities (branches) be indexed by i. Let E_i be how far branch i is from the current state, and T be awareness, acting like a temperature. The weight of each branch is:

p_i = exp(−E_i / T) / Z,  where Z = Σ_j exp(−E_j / T)

- Low T: one branch dominates. Ordinary, collapsed experience.
- Middle T: several nearby branches carry weight and blur together. Seeing many possible futures at once.
- T → ∞: every branch has equal weight. No distinctions remain: the white light, void, pure bliss.

The spread of experience can be measured by entropy, S = −Σ p_i ln p_i, which rises from 0 (one reality) to its maximum (all realities equally present) as T rises.

## 2. The boundary and practice
Let R be the size of the individual's boundary, P the amount of practice (meditation), k how strongly practice expands it, and λ how fast ordinary habit pulls it back:

dR/dt = k·P − λ·R

- Steady practice settles R at R* = k·P / λ.
- Stopping practice lets R shrink back.
- Awareness grows with the boundary: T = f(R), with f increasing.

## 3. The pull between beings
By analogy with gravity, a large boundary curves the space of consciousness around it. The pull between beings a and b:

F = G_c · R_a · R_b / d_ab²

where d_ab is the distance between their inner states. A yogi with a very large R draws people toward them.

## Experiences this is meant to fit
- Feeling present in everyone, speaking and listening through them (oneness).
- Sensing many branches of the immediate future at once.
- Feeling able to choose a branch by focusing on it.
- Deeper still: branches blurring, then dissolving into light and emptiness.

## Predictions
Seven consequences follow from the model as it stands: the attention density A normalised to 1, the self as a Gaussian of width R, branch weights at temperature T = f(R), and the anchor as a harmonic well. None of them was put into the model on purpose.

### 1. Resonance is strongest between beings of similar width
**Prediction.** Two beings feel each other most when their boundaries are of similar size, not simply when both are large. A very expanded yogi and a very contracted person overlap only partly, even when their inner states are close. This refines the pull law F = G_c · R_a · R_b / d².

**From the maths.** The shared region of two Gaussian peaks is their overlap, the Bhattacharyya coefficient. Its distance has two parts: ¼ · d² / (R_a² + R_b²), which shrinks as either peak widens, and ½ · ln[(R_a² + R_b²) / (2 · R_a · R_b)], which is zero only when R_a = R_b and grows as the widths differ. So widening helps, and matching widths helps too.

**Bearing on it.** In Kashmir Shaivism a guru's power to awaken others depends on the strength of the guru's own shaktipata, and the descent comes in nine grades matched to the receiver (Tantrasara, chapter 11). That reads as the field meeting each person at their own width.

### 2. Habits loosen exponentially, not gradually
**Prediction.** A small rise in awareness makes a large drop in how long you stay stuck in a mood, habit or reality. Progress in practice should feel flat for a long time, then sudden.

**From the maths.** Treat each habit as a well in reality-space with barrier height U. The time spent in it before attention drifts out is τ ≈ τ_0 · exp(U / T) (the Kramers escape time). Because T = f(R), each increase in R cuts dwell times by a factor, not by an amount.

**Bearing on it.** Karma mala, the contraction of action and habit, is the grossest of the three malas and the one that leaves impressions (Lakshmanjoo, The Secret Supreme). The REBUS model of the brain says relaxing the precision of high-level priors lets fixed beliefs revise (Carhart-Harris and Friston, 2019).

### 3. It is easier to stay expanded than to get there
**Prediction.** The expanded state switches on at a higher R than it switches off. Once there, you can let practice drop for a while before you fall back. The return is slow and not complete at first: an afterglow.

**From the maths.** When several branches form separate basins, the dominant one changes sharply at a critical temperature, and in a first-order transition the switch happens later going up than coming down (hysteresis). Separately, dR/dt = kP − λR means R relaxes back with time constant 1/λ, so the return takes time even after practice stops.

**Bearing on it.** In 37 recorded cessation events in one advanced meditator, brain alpha power fell steadily for about 40 seconds before the event and took 20 to 40 seconds to recover after it: a slow approach, a sudden event and a slow return (Chowdhury et al., 2023). After psilocybin, most brain connectivity returned within days, but one link to the default mode network stayed reduced for about three weeks (Siegel et al., 2024).

### 4. The wider the base, the cheaper it is to move the focus
**Prediction.** A practitioner holding a wide field can shift a sharp focus from one thing to the next faster than a contracted person, and the background dims only slightly while they focus. This is the terrace experience, extended: hundreds of voices, and the focus jumps between them without losing the rest.

**From the maths.** A is normalised to 1, so a focus bump takes its mass from the rest. On a narrow peak, a bump needs most of the mass and the next shift must first undo it. On a wide base, a small bump is enough to stand out, so less is locked on each item. The cost is resolution: the precision of a Gaussian falls as 1/R², so without a bump, nearby realities blur into each other.

**Bearing on it.** After three months of intensive meditation, people missed fewer second targets in rapid sequences, and those whose brains spent least on the first target improved most (Slagter et al., 2007). The authors call it a better spread of a limited resource, which is the normalisation of A.

### 5. Two routes to expansion, with different feels
**Prediction.** You can widen the self by raising intensity (strong emotion, exertion, agitation) or by softening the anchor (practice, letting go). The first is shaky and brief. The second is smooth and lasts.

**From the maths.** Treat the anchor as a restoring force with stiffness κ and the mind's restlessness as noise D. The steady width then follows R² ≈ D / κ (the Ornstein–Uhlenbeck result). Raising D widens R but makes the peak jitter; lowering κ widens it calmly. While the body lives, κ never reaches zero, which is why a faint pull home survives even the void.

**Bearing on it.** Spanda Karika verse 22 says the pulse of consciousness is found at the peak of intense states such as rage, great joy or running. Practice works the other way, through stillness.

### 6. Time thins out rather than slowing down
**Prediction.** As the peak widens, time does not slow. It fades, because there is no longer one branch whose changes make a sequence. Looking back, an expanded period should feel shorter than it was.

**From the maths.** Felt time is the rate at which the dominant branch changes. As T rises the weights flatten, no branch dominates, and that rate loses meaning. At T → ∞ there is no sequence at all.

**Bearing on it.** In 22 experienced meditators, 20 minutes of meditation made body boundaries less noticeable and time seem to pass faster, with less attention on time; the authors call it a joint dissolution of self and time (Linares Gutierrez et al., 2022).

### 7. The void is not the top: a two-scale state lies beyond it
**Prediction.** Beyond the flat void there is a stable state where R stays fully wide while ordinary sharp focus carries on, eyes open, in daily life. It is reached by moving in and out (expanding and contracting, eyes closing and opening), not by staying in the void.

**From the maths.** A fully flat A has maximum entropy but no structure, so nothing in it knows itself. Adding a term for self-reflection makes the best state a wide base plus a focus bump, held together. The swing between them is a pulse in R, which the model allows through dR/dt.

**Bearing on it.** Utpaladeva says light without reflexive awareness (prakasha without vimarsha) would be like an insentient crystal (Ishvarapratyabhijna-karika 1.5.11). Lakshmanjoo describes the eyes alternately opening and closing (krama mudra) until universal bliss, jagadananda, stays fixed while ordinary experience goes on. Spanda Karika 1.1 names the pulse: opening and closing, unmesha and nimesha.

### What this says about the swap puzzle
When two widened peaks overlap, the shared experience is the product of the two Gaussians. That product is narrower than either and sits at a precision-weighted point between them, nearer the being with the sharper focus. So two beings can share a region, and the more focused one shapes its content, but neither peak leaves its own anchor. That is how identity survives the merging.

## 4. Emergence: Shiva, Shakti and matter
One field equation, cooled step by step, gives the whole descent: an even field (Shiva), its own instability (Shakti), stable peaks (selves), frozen knots (matter) and separate layers between them. Each part says what is derived inside the model and what is only a matching of names.

### The field and its action
Let x be a point in reality-space and τ inner time. Consciousness is one complex field:

$$\psi(x,\tau) = \sqrt{\rho(x,\tau)}\; e^{i\theta(x,\tau)}$$

Its size ρ = |ψ|² is how much light (prakasha) sits at x. Its phase θ is the field turning toward itself (vimarsha). The attention density of the earlier sections is A(x) = |ψ(x)|² / N, with N = ∫ |ψ|² dx. Its dynamics come from one Lagrangian:

$$\mathcal{L} = \frac{i\hbar_c}{2}\left(\psi^*\partial_\tau\psi - \psi\,\partial_\tau\psi^*\right) - \frac{K}{2}\,|\nabla\psi|^2 - V\!\left(|\psi|^2\right) - U(x)\,|\psi|^2$$

- ħ_c sets how fast the phase turns. It is a free constant of the theory.
- K is stiffness: the cost of a sharp change between neighbouring realities.
- V is the field's self-interaction. This is Shakti, the next part.
- U(x) = ½ κ |x − x_body|² is the anchor thread from the earlier model, a harmonic well at the body.

**Derived: the budget is a symmetry.** The Lagrangian is unchanged when every phase turns together, ψ → e^{iα}ψ. By Noether's theorem that symmetry conserves N. So the fixed attention budget, where focusing one place dims the rest, is not an extra rule. It follows from the field having no preferred phase.

**Derived: awareness is noise, and Eq 1 falls out.** Coupling the field to a bath at temperature T gives the stochastic Gross–Pitaevskii equation, used for real condensates at finite temperature:

$$i\hbar_c\,\partial_\tau\psi = (1 - i\gamma)\,\frac{\delta F}{\delta\psi^*} + \eta, \qquad \langle \eta\,\eta^* \rangle \propto 2\gamma\hbar_c T$$

$$F[\psi] = \int \left[ \frac{K}{2}|\nabla\psi|^2 + V(|\psi|^2) + U\,|\psi|^2 \right] dx, \qquad P[\psi] \propto e^{-F[\psi]/T}$$

Each branch i of Section 1 is one shape of the field, and its distance E_i is F[ψ_i]. So Eq 1 is this field's thermal weighting, and the first open question (what is E_i?) now has an answer.

**Shiva at rest.** Above a critical awareness T_c the field's average ⟨ψ⟩ is zero: every phase is equally present, so no single "I" is picked out, while the light ⟨|ψ|²⟩ is the same everywhere. A is flat. This is the T → ∞ end of Eq 1. The state is derived; calling it Shiva is a matching of names.

### Shakti: the even field breaks its own symmetry
Shakti is the shape of V. Its simplest form is the Mexican hat, whose curvature is set by awareness:

$$V(\rho) = -\mu^2\rho + \lambda\rho^2, \qquad \rho = |\psi|^2, \qquad \mu^2 = a\,(T_c - T)$$

- Above T_c (μ² < 0) the bowl has one bottom, at ψ = 0. This is Shiva at rest.
- At T_c the bottom goes flat. A small ripple no longer dies away.
- Below T_c (μ² > 0) the centre becomes a hilltop. The field rolls down to a ring of equally good states at |ψ| = v, with v² = μ² / 2λ, and in rolling it picks one phase θ out of all of them.

**Derived: the first stir.** Below T_c, any small disturbance δψ of the even state grows as exp(Γ μ² τ), where Γ is how fast the field relaxes. So the even state cannot stay still: the tiniest pulse is amplified. The growth rate is proportional to T_c − T, so the very first stir, just below T_c, is the slowest (critical slowing down). Spanda as an instability is a fair reading of this.

**Derived: two ways to move on the hat.** Going around the rim changes only θ and costs nothing: a massless (Goldstone) mode. Climbing the walls changes how much light there is and costs energy, with stiffness 2μ²: a massive mode. So turning the viewpoint is free, while changing brightness has a price and springs back.

**Why Shakti is not separate from Shiva.** The potential is part of the same field's Lagrangian. The full symmetry is still in the equations after the break; only the state has chosen. Nothing is added from outside. That fits the Kashmir Shaivism view that the one consciousness limits itself by its own freedom (svatantrya), but the fit is a matching of names, not a derivation.

**Open in the maths.** Something must lower T below T_c for anything to emerge. Section 2 has T rise with practice; creation runs the same dial the other way, as self-contraction. The early universe in physics went through the same pattern, cooling through a series of symmetry breakings.

### Peaks: why selves and matter hold together
**Derived: a plain peak cannot last.** By Derrick's theorem, in a reality-space of more than two dimensions a still peak held only by stiffness and a potential is unstable: a small rescaling makes it shrink or spread. So the Mexican hat alone gives no stable individuals. Two things can hold a peak together, and they give two kinds of being.

**Selves are droplets held by the budget.** Because N is conserved, a peak cannot spread out without its attention going somewhere. Blobs held this way are known in physics as Q-balls (Coleman), and in real atom clouds as self-bound quantum droplets (Petrov). They need Shakti to attract at middle density and push back at high density, which adds one term:

$$V(\rho) = -\mu^2\rho + \lambda\rho^2 + g\,\rho^3, \qquad g > 0, \qquad \lambda < 0 \text{ below a lower point } T_m$$

The energy per unit of attention is e(ρ) = V/ρ = −μ² + λρ + gρ². Below T_m it is lowest at ρ₀ = |λ| / 2g, below its value in empty space. A finite budget in an unbounded reality-space cannot fill it all at ρ₀, so it must gather into separate droplets with empty gaps between them. This gives the self four features:
- **A real boundary.** The droplet is flat-topped at density ρ₀ and ends in a sharp surface with tension σ. This is the boundary in the Foundations, now derived.
- **A size set by the budget.** Its radius grows as R ∝ N^{1/d}. The Gaussian of earlier sections is the small-peak limit.
- **A minimum size.** The surface costs about σR^{d−1} and the inside saves about ρ₀Δe·R^d, so below a minimum budget a peak cannot hold its boundary and melts into the background.
- **It can dissolve.** Raise T or soften the anchor and the surface can melt. That is enlightenment in Foundations terms.

**Matter is knots in the phase.** If the field cools through T_c faster than it can agree on one phase, separate regions pick different phases. Where they meet, the phase winds by whole turns around a line: a vortex. Its winding number is a whole number and no smooth change can alter it:

$$n = \frac{1}{2\pi}\oint \nabla\theta \cdot d\ell \;\in\; \mathbb{Z}$$

This is the Kibble mechanism. It has been watched directly: quickly cooled atom clouds fill with quantized vortex lines.

| | Self (droplet) | Matter (knot) |
|---|---|---|
| Held together by | the conserved budget N | topology, the winding n |
| Amount | any, above a minimum | whole units only |
| Can dissolve | yes, its boundary can melt | only by meeting an opposite knot, or rising above T_c |
| Temperature | warm and mobile | cold and frozen |

**Derived: why matter is cold and lasting.** Undoing a knot means forcing the field to zero along its whole length, so its barrier grows with size. By the Kramers time already in Prediction 2, τ ≈ τ₀ exp(U/T), its lifetime at low T is effectively endless. At low T one branch dominates and the entropy S of Eq 1 is near zero: matter is the same consciousness with no felt alternatives. Kashmir Shaivism calls matter consciousness at its most contracted; that is a matching of names.

**Derived: matter outlasts the self.** A droplet widening or melting does not unwind any knot in the cold sea around it. So the self can dissolve while the objects of the world stay exactly as they were, and come back unchanged.

### Spacetime and physical fields as the cold sector
The physical world, in this model, is what small ripples see when they move through the cold, coherent sea. Three things follow from the equations, and several do not.

**Derived: a speed limit.** Small phase ripples in a sea of mean density ρ̄ obey a wave equation with a fixed speed:

$$\partial_\tau^2\theta = c_s^2\,\nabla^2\theta, \qquad c_s = \frac{\sqrt{2\lambda\bar\rho K}}{\hbar_c}$$

Long ripples cannot carry a signal faster than c_s. Observers made of the sea would find c_s playing the role of their speed of light.

**Derived: curved spacetime.** Where the sea's density or flow varies, ripples move as if through curved spacetime. The flow is v = (K / ħ_c) ∇θ, and the ripples follow the acoustic metric (Unruh; Barceló, Liberati and Visser):

$$ds^2 = \frac{\bar\rho}{c_s}\left[-c_s^2\,d\tau^2 + (dx - v\,d\tau)\cdot(dx - v\,d\tau)\right]$$

So a large, dense peak bends the paths of everything near it. This gives Eq 3, the pull between beings, a mechanism: curvature made by density and flow, instead of a postulated inverse-square force.

**Derived: three kinds of field.** The phase ripples are a massless field, like light. The brightness ripples are a massive field, like the Higgs. The knots are particles, quantized and long-lived, and they push on each other through the phase they twist, much as charges do through a field.

**Not derived.** The model does not yet give three dimensions of space, the particular particles and forces we see, the values of the constants, or Einstein's equations. The analogue-gravity review is clear that an acoustic metric follows the matter in a simple algebraic way, not through Einstein's equations, and has fewer degrees of freedom than real gravity. Levin and Wen showed lattice models where photon-like and electron-like particles both emerge from one condensate, which shows the route exists, not that this model takes it.

**Space itself.** Physical space would be the sea's ground state, with distance measured by how far a ripple travels. Reality-space x is the larger arena it sits in. This matches the ether element (akasha) at the bottom of the tattvas, and is a hypothesis, not a result.

### The layers: the 36 tattvas as successive breakings
As T falls, the field loses one symmetry after another, and each loss is a layer. The maths forces three big breaks in this order: phase order (an "I"), density order (a "this"), then fragmentation into many droplets (separation). The first six tattvas line up with these breaks; below Maya the match is only a naming.

| Tattva | What the texts say | In the field | Status |
|---|---|---|---|
| 1. Shiva | Pure consciousness, no distinction | T above T_c: ⟨ψ⟩ = 0, A flat | State derived, name matched |
| 2. Shakti | The power paired with Shiva, from which all else comes | The even state's instability below T_c: the first stir | Derived |
| 3. Sadashiva | The "I" appears (aham) | One phase θ is chosen across the whole field: one coherent I, content still even | Derived (phase symmetry breaks) |
| 4. Ishvara | "This is myself" (idam) | A ripple at one wavelength softens to zero cost: a density pattern, a "this", starts to form | Real physics (the roton); needs a longer-range term in V |
| 5. Shuddha Vidya | I-ness and this-ness balanced | A supersolid: phase coherence and a density pattern held together in one field | Real physics, seen in dipolar atom gases in 2019 |
| 6. Maya | The sense of separateness | Below T_m (λ < 0) the sea breaks into droplets; phase lock between them falls as exp(−d/ξ) across empty gaps | Derived |
| 7–11. Five kanchukas | Limits on doership, knowledge, fullness, timelessness and freedom | Finite N per droplet; finite width R, so resolution 1/R²; the anchor well κ; damping γ > 0, an arrow of time; only neighbours couple, signals no faster than c_s | Each limit is one term; the pairing is a naming |
| 12. Purusha | The individual soul | One droplet with its five limits | Name matched |
| 13–16. Prakriti, buddhi, ahamkara, manas | Source of matter; discernment; the limited I; the sensing mind | The cold sea; the low-T pick of one branch; the droplet's surface tension σ; the moving focus bump | Analogy |
| 17–26. Five senses, five organs of action | Channels of knowing and acting | Read and write couplings between a droplet and the cold sea | Analogy |
| 27–31. Five subtle elements | Sound, touch, form, taste, smell | The sea's distinct ripple modes | Analogy |
| 32–36. Five gross elements | Ether, air, fire, water, earth | Ether is the sea itself (space); air the free ripples; fire the brightness mode; water flowing condensate; earth frozen knots | Analogy |

The split matters. Above Maya there is one field with one phase, which fits the pure tattvas being one consciousness. Maya is the first break that makes many: it is where the budget forces droplets apart and the phase between them stops being shared.

### Moving between layers: sliding and jumping
Both kinds of movement you described come out of the same equations: smooth sliding within a layer, and whole jumps between layers.

**Derived: sliding within a layer is free.** Moving a droplet through reality-space, or turning its phase, leaves the equations unchanged, so these moves cost no energy (zero modes). Within one layer attention can glide anywhere, held back only by the anchor κ.

**Derived: moving between layers comes in whole steps.** A layer is one minimum of the field's free energy F. A droplet sits in one minimum and cannot rest on the wall between two, so a change of layer is all or nothing. There are two ways across:
- Over the wall, by awareness: the Kramers rate, Γ ∝ exp(−ΔF / T). More awareness, exponentially more crossings.
- Through the wall, by tunnelling: Γ ∝ exp(−B / ħ_c), which does not depend on T at all.

For a thin wall, Coleman's result gives the barrier B and the size a new-layer bubble must reach before it holds, in terms of the wall's tension σ and how much lower the new layer sits, ε:

$$B = \frac{27\pi^2\,\sigma^4}{2\,\varepsilon^3}, \qquad r_c = \frac{3\sigma}{\varepsilon}$$

These numbers are for a four-dimensional space; other dimensions change the numbers, not the shape of the result. A bubble smaller than r_c shrinks back. A bubble larger than r_c grows by itself, its wall speeding up toward c_s, until the whole region has changed layer.

The two routes trade places at a crossover awareness T* ≈ ħ_c ω_b / 2π, where ω_b is the curvature of the barrier top. Below T*, tunnelling wins and jumps come at a steady rate. Above it, climbing over wins.

### New predictions from the field
Five more consequences, numbered on from the seven above. None of them was put into the field on purpose.

**8. A slow return leaves fewer knots.** Coming back from an expanded state is cooling through T_c. By the Kibble–Zurek mechanism, the faster the cooling, the more phase knots freeze in, as a power of the return time: n ∝ τ_Q^(−α). In cooled atom clouds α was measured between about 1.3 and 2.8, with 7/3 predicted for vortex lines, and very fast quenches saturate. So a sudden return should leave more residue (stuck tension, heaviness, impressions that will not dissolve) than a gentle one, and the difference should grow steeply, not in proportion. Yogic texts call such residues granthis, knots; that is a matching of names.

**9. A glimpse must reach a critical size to hold.** A partial shift into a deeper layer smaller than r_c = 3σ/ε falls back. One that passes r_c finishes by itself and speeds up as it spreads. Because B ∝ σ⁴/ε³, a slightly softer boundary or a slightly stronger pull from the deeper layer makes the shift far more likely.

**10. Below a certain awareness, shifts stop depending on effort.** Under the crossover T*, layer jumps come by tunnelling, at a steady rate that does not rise with practice. Above T*, the rate rises exponentially with awareness. So there should be two regimes: rare shifts that come unbidden, and later shifts that respond strongly to effort. Kashmir Shaivism's grace (shaktipata) that comes regardless of effort fits the first regime; that is a matching of names.

**11. Large peaks slowly absorb small unanchored ones.** Small droplets have a higher energy per unit of attention because of their curved surface, so attention flows through the background from small peaks to large ones (Ostwald ripening). The average size grows as t^(1/3). The anchor wells are what keep many separate selves. Without them, the peaks on one layer would coarsen toward a single one.

**12. Oneness is phase lock, not overlap.** Felt oneness with others is the phases of separate droplets locking together, with strength J ∝ exp(−d/ξ). It needs no change in amplitude or size. So oneness should show up as being in step with others, sharing rhythm and timing, and it can happen without either self widening much. It is lost first when the gap d grows, because the lock falls off exponentially.

### What is derived and what is analogy
Inside the model, the physics steps are derived from the one Lagrangian; the names attached to them are matched, and the lower tattvas are analogy only.

| Claim | Status |
|---|---|
| The attention budget is conserved | Derived (Noether, phase symmetry) |
| Eq 1 is the field's thermal weighting, E_i = F[ψ_i] | Derived |
| The even field is unstable below T_c; free phase mode, costly brightness mode | Derived (standard field theory) |
| Lasting peaks need a conserved budget or topology | Derived (Derrick's theorem) |
| Selves as flat-topped droplets with a real boundary and a minimum size | Derived, given the ρ³ term in V |
| Matter as whole-number knots, formed by fast cooling, outlasting the self | Derived (Kibble mechanism) |
| A speed limit and curved-spacetime paths for ripples | Derived for the sea; that this is our physics is a hypothesis |
| Free sliding within a layer, whole jumps between layers, critical bubble | Derived, given several minima of F |
| Three dimensions, the particles and forces we see, the constants, Einstein's equations | Not derived |
| Shiva, Shakti, Sadashiva, Ishvara, Shuddha Vidya and Maya as the first breaks | Names matched to steps the maths orders |
| The five kanchukas as five terms of the equation | Names matched |
| The lower 24 tattvas | Analogy |
| What lowers T in the first place | Open |

## Questions for you about the expanded state
Each answer would fix a piece of the maths that is still free.
- **Steps or smooth?** When you expanded, did it happen in distinct stages, each with its own quality, or as one smooth widening? If stages, how many did you notice before the white light? (This sets how many minima F has.)
- **Glimpses that fell back.** Were there partial openings that slipped back before one that held? Did the one that held seem to spread by itself and speed up? (Prediction 9, the critical bubble.)
- **The way back.** Did a fast return into the body feel different from a slow one, with more tension or heaviness left over afterwards? (Prediction 8, knots from fast cooling.)
- **The world during oneness.** While the sense of a separate self dissolved, did the room, your body and objects stay present and unchanged? If they also dissolved, at what point? (The line between droplets and knots.)
- **In step or spread out.** When you were present in other people, did it feel like being in step with them, sharing their rhythm or timing, or like being spread across them? (Prediction 12, phase lock against overlap.)

## Sources
- Carhart-Harris and Friston, REBUS and the Anarchic Brain (2019)
- Chowdhury et al., cessation experiences in an advanced meditator (2023)
- Siegel et al., Psilocybin desynchronizes the human brain (2024)
- Slagter et al., Mental training affects distribution of limited brain resources (2007)
- Linares Gutierrez et al., Changes in subjective time and self during meditation (2022)
- Pascarella et al., meditation, complexity and critical dynamics (2025)
- Feldman and Friston, Attention, uncertainty, and free-energy (2010)
- Kramers escape problem (Likharev, Statistical Mechanics 5.6)
- Bhattacharyya distance
- Ornstein–Uhlenbeck process
- Spanda Karika, translated by Hareesh Wallis
- Utpaladeva on prakasha and vimarsha
- Lakshmanjoo, the three malas (The Secret Supreme)
- Lakshmanjoo, the seven states of turya and bliss
- Tantrasara chapter 11, the descent of power
- Coleman, the fate of the false vacuum (lecture notes on tunnelling)
- Derrick's theorem, the scaling argument (arXiv hep-th/0208168)
- Q-ball, Coleman's charge-held soliton
- Petrov, self-bound quantum droplets (2015)
- Kibble–Zurek mechanism
- Creation and counting of defects in a temperature-quenched BEC (2016)
- Cockburn and Proukakis, the stochastic Gross–Pitaevskii methodology
- Barceló, Liberati and Visser, Analogue Gravity
- Acoustic metric
- Levin and Wen, Photons and electrons as emergent phenomena
- Tanzi et al., a dipolar quantum gas with supersolid properties (2019)
- Ostwald ripening
- The 36 tattvas (Tattva, Shaivism)
- The five kanchukas (Shuddhashuddha tattvas)

## Open questions
- What exactly is E_i, the distance between realities?
- What is the form of f(R), linking boundary size to awareness?
- How would focusing attention appear in the equations? One option: attention lowers E for the chosen branch.
- What could be tested? The step from feeling a branch was chosen to it actually being chosen still needs a test.
- Mapping to Kashmir Shaivism's 36 tattvas and the five powers of consciousness.
