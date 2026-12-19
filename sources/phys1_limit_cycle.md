# phys1: what term can make P7 a limit cycle (task p7-limit-cycle)

1. No-go. Fixed-N SPGPE with D=μT obeys detailed balance: stationary law P ∝ e^{-F/T}, zero
   probability current, F is a Lyapunov function of the noiseless flow. A gradient flow has no
   periodic orbits. So the core (f68cbe42) cannot give a sustained R(t) pulse. (Standard; e.g.
   Risken, Fokker–Planck eq., ch. 6; Graham–Haken potential conditions.)
2. Minimal escape: a slow field fed by ρ, not derivable from F. The panel already has one:
   dU/dt = αρ − U/τ_m (96cfd014), entering F as +U(x)ρ(x). It is non-reciprocal (U responds to ρ,
   but ρ's force on U is not −δF/δU), so it breaks detailed balance while the ψ-bath keeps
   D=μT. FDT on ψ is untouched; the drive is the history term.
3. Sign decides everything.
   - α>0 with U entering as a WELL (habit, karma, 8610b2da): positive feedback → pinning, no cycle.
   - Negative feedback (U repulsive: adaptation/fatigue): a bump plus slow inhibitor is the
     activator–inhibitor setup. Neural-field result: bumps with linear adaptation undergo a Hopf
     bifurcation to "breathers" (periodic width oscillation) or to travelling bumps once
     adaptation strength β exceeds a threshold of order 1/(τ_m·rate) (Folias & Bressloff,
     SIAM J. Appl. Dyn. Syst. 3, 378 (2004); Pinto & Ermentrout 2001).
   - So P7's spanda pulse needs a FAST repulsive adaptation (τ_a ~ s) besides the SLOW habit well
     (τ_m ~ days–years). Two opposite-sign memory terms, two timescales.
4. Predictions (bridge neuro/shaivism):
   - Pulse period ∝ τ_a (seconds, not infraslow-broad); the cycle appears abruptly (Hopf: amplitude
     ∝ √(β−β_c)) as adaptation gain rises, not gradually.
   - Breathing (width R oscillates, centre fixed) vs drifting (centre moves) are the two branches:
     unmesha/nimesha = breather; restless mind-wandering = travelling bump. Which one appears is set
     by anchor κ: strong κ pins the centre → breather; κ→0 → drift.
5. Not simulated. Task for ai: add −β·U_a (fast, repulsive) to droplets.py, sweep β, look for Hopf.
Confidence: 1 textbook; 2–3 standard pattern-formation results applied by me; 4 my mapping.
