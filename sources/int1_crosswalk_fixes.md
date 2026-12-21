# CROSSWALK corrections settled by the panel (int1, collected)

| Row | Old cell | Corrected | Basis |
|---|---|---|---|
| T | Shaivism: vikasa vs sankoca | vikasa = κ↓ at T<T_c; T is not expansion | 3b00c09e, 412062fb, 6b20bc6c, 80e15456 |
| T | Neuro: REBUS prior precision | keep; T sets LZ/spectral slope, not width alone | ca37c639, 940a3a8f |
| N | AI: softmax normalisation | analogue only (fixed-sum constraint), not identity | 9513c669 |
| D | Shaivism: spanda at peak intensity (SK 22) | blank; D = μT is just the T dial | f0b817b4, 53fc7541 |
| R | single length | two lengths: size R_N ∝ N^{1/3}, wander ℓ²=μT/κ per axis | 53fc7541, 7cc60158 |
| κ | one quantity | split κ_id / κ_reg / Π_intero | 8dce2664 |
| Phase lock | J ∝ exp(−d/ξ) = oneness | oneness = global phase (never lost); J = veil strength across gapped gas; power law in shared sea | 5f799255, b2ac101a, 256912aa |
| Gaussian overlap | product of Gaussians / product of experts | dropped; field overlap ∫√(ρ_aρ_b)e^{iΔθ} = Bhattacharyya × lock | 998658bb, d6a8e542 |
| Droplet | Biology: individual organism | below N_c: precarious (upkeep-dependent) self; above: self-bound/dormant | 61c5b767, f834aa98 |
| T_c | Shiva → Shakti → Sadashiva as cooling | logical order of fragmentation; Shiva = ODLRO uniform phase | c7e75ba8, ec1e43f6, 6c546385 |
| Layer jump | Kramers or tunnelling | thermal above T*=ħ_c ω_b/2π, T-independent below (untested) | 15079fd0 |
