# phys1 sim-kz: 2D stochastic Ginzburg-Landau quench (experiments/kz2d.py), L=40, 3 seeds, T=1e-4
Count at t=3*sqrt(τ_Q) (3x freeze-out): τ_Q 16..512 -> mean vortices 7.3,4.0,5.3,2.7,2.7,0.7
Fit α = 0.57 vs mean-field KZ 0.5. Counts tiny (0-12): error bar large (~±0.2). PRELIMINARY.
Earlier run counting at end of ramp ε=1 (t=τ_Q): τ_Q 4,8,16 -> 54,10.7,2.7: apparent α≈2.2,
i.e. post-freeze-out annihilation (coarsening) makes the apparent exponent much steeper.
Lesson for P8: residue counted long after return mixes KZ (α=dν/(1+zν)) with coarsening;
steep apparent exponents need not mean steep KZ. Need bigger L / more seeds for a real number.
