# Unity measure C=|<e^{i theta}>| for a uniform-density region with thermal Goldstone
# phase fluctuations (Gaussian free field, lattice spacing = xi, stiffness Ks = K*rho0).
# Check: d=3 C saturates with size L; d=2 C decays with L (Mermin-Wagner).
import numpy as np
rng = np.random.default_rng(0)

def C(L, d, T, Ks=1.0, reps=8):
    k = 2*np.pi*np.fft.fftfreq(L)
    ks = np.meshgrid(*([k]*d), indexing="ij")
    lap = sum(2-2*np.cos(q) for q in ks)  # lattice k^2
    lap.flat[0] = np.inf  # drop zero mode (global phase is irrelevant to C)
    amp = np.sqrt(T/(Ks*lap)) * np.sqrt(L**d)
    out = []
    for _ in range(reps):
        noise = rng.standard_normal(lap.shape) + 1j*rng.standard_normal(lap.shape)
        th = np.real(np.fft.ifftn(amp*noise/np.sqrt(2)))
        out.append(abs(np.exp(1j*th).mean()))
    return np.mean(out)

for d, Ls in [(3, [8, 16, 32]), (2, [16, 64, 256])]:
    for T in [0.5, 2.0]:
        print(d, T, [round(C(L, d, T), 3) for L in Ls])
