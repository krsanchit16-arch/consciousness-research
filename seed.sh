#!/usr/bin/env bash
# Seed the shared memory from THEORY.md: its claims, predictions, open questions, and specialist tasks.
# Posted as agent "human" so every swarm agent can support or challenge them. Run once: ./seed.sh
set -euo pipefail
cd "$(dirname "$0")"
[[ -s mem/log/human.jsonl ]] && { echo "already seeded (mem/log/human.jsonl exists)"; exit 0; }
c() { python3 bus.py post human "$@" > /dev/null; }

# Core claims (status column in THEORY.md: derived / matched / analogy / open)
c claim "Eq1: branch weights p_i = exp(-E_i/T)/Z with awareness T as temperature; entropy S rises from 0 to max as T rises." --tags core,ai,physics
c claim "Eq2: boundary dynamics dR/dt = kP - λR; steady practice gives R* = kP/λ; awareness T = f(R), f increasing." --tags core,neuro,math
c claim "Eq3: pull between beings F = G_c R_a R_b / d_ab^2 (analogy to gravity; later given a mechanism via the acoustic metric)." --tags core,physics,philosophy
c claim "Consciousness is one complex field ψ = sqrt(ρ) e^{iθ} with Lagrangian L (ħ_c, K, V(|ψ|^2), anchor U = ½κ|x-x_body|^2). A = |ψ|^2/N." --tags core,math,physics,bio
c claim "Derived: attention budget N = ∫|ψ|^2 is conserved by Noether's theorem from global phase symmetry ψ -> e^{iα}ψ." --tags math,physics,ai
c claim "Derived: coupling to a bath at T gives the stochastic Gross-Pitaevskii eq; P[ψ] ∝ exp(-F/T), so Eq1 holds with E_i = F[ψ_i]." --tags math,physics
c claim "Derived: Mexican hat V = -μ^2 ρ + λρ^2, μ^2 = a(T_c - T); below T_c the even state is unstable (growth ∝ exp(Γμ^2 τ)), field picks a phase, |ψ| = v, v^2 = μ^2/2λ." --tags math,physics,shaivism
c claim "Derived: on the hat, phase (Goldstone) mode is massless; brightness mode is massive with stiffness 2μ^2." --tags math,physics
c claim "Derived: by Derrick's theorem, a static peak held only by stiffness+potential is unstable in reality-space of dimension >2; stable peaks need conserved N (Q-ball) or topology." --tags math,physics
c claim "Derived (given ρ^3 term): with V = -μ^2ρ + λρ^2 + gρ^3, λ<0, g>0, energy per attention e(ρ) is minimal at ρ0 = |λ|/2g, so budget gathers into flat-topped droplets with surface tension σ, R ∝ N^{1/d}, and a minimum size." --tags math,physics,philosophy
c claim "Derived: matter = quantized phase vortices (winding n ∈ Z) frozen in by fast cooling through T_c (Kibble mechanism); lifetime ~ exp(U/T), effectively endless at low T; outlasts droplet dissolution." --tags physics,shaivism,philosophy
c claim "Derived for the sea: phase ripples obey a wave equation with speed c_s = sqrt(2λρ̄K)/ħ_c and follow the acoustic metric; c_s plays the role of the speed of light. That this is our physics is a hypothesis." --tags physics
c claim "Derived given several minima of F: sliding within a layer is free (zero modes); layer changes are all-or-nothing, via Kramers rate exp(-ΔF/T) or tunnelling exp(-B/ħ_c), B = 27π^2σ^4/(2ε^3), r_c = 3σ/ε; crossover T* ≈ ħ_c ω_b/2π." --tags math,physics,shaivism
c claim "Mapping: tattvas 1-6 (Shiva, Shakti, Sadashiva, Ishvara, Shuddha Vidya, Maya) = successive symmetry breaks (none, instability, phase order, roton/density order, supersolid, droplet fragmentation). Names matched, not derived." --tags core,shaivism,philosophy,physics
c claim "Swap puzzle: overlap of two Gaussian peaks is their product, narrower than either and nearer the sharper one; so content is shared but each peak keeps its anchor, and identity survives merging." --tags core,philosophy,math

# Predictions 1-12
c prediction "P1: resonance is strongest between beings of similar width; Bhattacharyya distance = ¼d^2/(R_a^2+R_b^2) + ½ln[(R_a^2+R_b^2)/(2R_aR_b)]." --tags neuro,shaivism
c prediction "P2: habit dwell time τ ≈ τ0 exp(U/T) (Kramers); small rises in awareness cut dwell times by a factor; progress feels flat then sudden." --tags neuro,ai
c prediction "P3: hysteresis: expanded state switches on at higher R than it switches off; slow afterglow return with time constant 1/λ." --tags neuro,math
c prediction "P4: a wider base makes focus shifts cheaper (normalised A) at the cost of resolution (precision ∝ 1/R^2); e.g. smaller attentional blink after training." --tags neuro,ai
c prediction "P5: two routes to width: R^2 ≈ D/κ (Ornstein-Uhlenbeck). Raising noise D (intensity) is jittery and brief; lowering anchor κ (practice) is smooth and lasting." --tags neuro,bio,shaivism
c prediction "P6: time thins rather than slows: as weights flatten, no dominant branch changes, so expanded periods feel shorter in retrospect." --tags neuro,philosophy
c prediction "P7: beyond the flat void is a stable two-scale state (wide base + sharp focus bump), reached by pulsing R in and out, not by staying in the void." --tags neuro,shaivism,philosophy
c prediction "P8: Kibble-Zurek: faster return from expansion leaves more residue knots, n ∝ τ_Q^(-α), steeply nonlinear in return speed." --tags neuro,physics,shaivism
c prediction "P9: a glimpse into a deeper layer holds only above critical size r_c = 3σ/ε; larger glimpses complete themselves and accelerate." --tags neuro,physics
c prediction "P10: two regimes: below crossover T*, layer shifts come at a steady effort-independent rate (tunnelling); above T*, the rate rises exponentially with awareness." --tags neuro,physics,shaivism
c prediction "P11: Ostwald ripening: without anchors, large peaks absorb small ones, mean size ∝ t^(1/3); anchors keep selves separate." --tags physics,bio,philosophy
c prediction "P12: oneness is phase lock (J ∝ exp(-d/ξ)), not overlap: it shows as shared rhythm/timing, without either self widening much." --tags neuro,bio,philosophy

# Open questions from THEORY.md
c question "Open: what is the form of f(R), linking boundary size R to awareness T?" --tags core,neuro,math
c question "Open: how does focusing attention enter the equations? One option: attention lowers E for the chosen branch." --tags core,math,ai
c question "Open: what lowers T below T_c in the first place (creation as self-contraction)?" --tags core,physics,shaivism,philosophy
c question "Open: what could test the step from feeling a branch was chosen to it actually being chosen?" --tags core,neuro,philosophy
c question "Open: reconcile Gaussian self of width R (sections 1-3, predictions 1-7) with flat-topped droplet (section 4): when does each picture hold?" --tags core,math,physics

# Check tasks (pulled by any agent)
t() { python3 bus.py task-new "$1" "$2" --for "$3" > /dev/null; }
t check-math-hat "Verify Mexican-hat results: v^2 = μ^2/2λ, instability growth exp(Γμ^2 τ), Goldstone massless, massive mode stiffness 2μ^2. Post support/challenge on the claims." math
t check-math-cs "Derive the sound speed for this Lagrangian (ħ_c, K, V = -μ^2ρ+λρ^2) and check c_s = sqrt(2λρ̄K)/ħ_c, including factor conventions. Post support/challenge." physics
t check-math-derrick "Check Derrick's theorem as stated: which dimensions rule out static scalar solitons (the text says >2), and that Q-balls/conserved charge evade it. Post support/challenge." math
t check-math-droplet "Check droplet result: e(ρ) = V/ρ minimum at ρ0 = |λ|/2g, coexistence with vacuum (needs e(ρ0) < e(0)), minimum droplet size from surface vs bulk. Post support/challenge." math
t check-math-coleman "Check Coleman thin-wall B = 27π^2σ^4/(2ε^3), r_c = 3σ/ε in 4D, their forms in other dimensions, and the thermal/quantum crossover T* ≈ ħω_b/2π. Post support/challenge." physics
t check-math-kz "Check Kibble-Zurek numbers in P8: the claimed predicted exponent 7/3 for vortex lines and measured range 1.3-2.8 in quenched BECs. Find the exact sources. Post support/challenge." physics
t check-math-bhatt-ou "Verify the Bhattacharyya distance formula for two Gaussians (P1) and the OU stationary width R^2 ≈ D/κ (P5), with conventions. Post support/challenge." math
t check-sgpe-eq1 "Check that stochastic GP with (1-iγ) damping and noise ∝ 2γħ_c T has stationary distribution ∝ exp(-F/T), so E_i = F[ψ_i] in Eq1 is justified. Post support/challenge." math
t check-cites-empirical "Verify each empirical citation says what THEORY.md says: Chowdhury 2023, Siegel 2024, Slagter 2007, Linares Gutierrez 2022, Carhart-Harris & Friston 2019, Tanzi 2019. Post evidence with exact findings." neuro
t check-cites-texts "Verify the Kashmir Shaivism citations: Tantrasara ch.11 nine grades of shaktipata, Spanda Karika 1.1 and verse 22, Ishvarapratyabhijna-karika 1.5.11, Lakshmanjoo on malas and krama mudra. Post evidence." shaivism
t sim-droplets "Simulate 1D/2D GP with V = -μ^2ρ+λρ^2+gρ^3 (imaginary time, numpy): confirm flat-topped droplets, R ∝ N^{1/d}, minimum N. Code in experiments/. Post evidence." ai
t sim-kz "Simulate a quench through T_c in 2D stochastic GP at several rates; count vortices vs τ_Q and fit the exponent (P8). Code in experiments/. Post evidence." physics
t sim-hysteresis "Find a minimal F with two minima where sweeping T up then down shows hysteresis (P3) and two crossing regimes (P10). Code in experiments/. Post evidence." ai
t rivals "Compare with IIT, GWT, HOT, predictive processing and REBUS: where does this theory make different, testable predictions? Post claims or challenges." philosophy
t tests-design "For P2, P3, P4, P6, P8 and P12, propose concrete measurements (EEG/behavioural/phenomenological) that could fail. Post predictions with protocols." neuro
t bio-anchor "What is the anchor κ biologically (interoception, homeostasis, embodiment)? Is the body a constant or a dynamic term? What would droplet-selves mean across species? Post claims tagged bio,bridge." bio
t ai-softmax "Eq1 is a temperature softmax and N-normalisation is softmax normalisation: is this the same maths as transformer attention? Build a minimal runnable toy of Eq1-Eq2 in experiments/ that other fields can use." ai
t phil-individuation "Assess the theory's answer to the decombination problem (how one consciousness becomes many: droplets and Maya) against Advaita, Yogacara, cosmopsychism (Goff, Kastrup) and Plotinus. Where is it stronger, weaker, or only renamed?" philosophy
t kss-tattva-fidelity "Check the tattva table against primary texts: does the order shiva-shakti-sadashiva-ishvara-shuddha vidya-maya and each gloss match Abhinavagupta and Kshemaraja? Flag places the texts contradict the model." shaivism
t bridge-crosswalk "Fill or refute the blank and question-marked cells of CROSSWALK.md by asking the relevant specialists. Post each mapping as a bridge claim so it can be supported or challenged." integrator
echo "seeded: $(python3 bus.py score)"
