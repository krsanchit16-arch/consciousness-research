"""Can effect-site lag fake hysteresis? (re 5290c833, fd2c3c5d). Reversible (no-bistability) order parameter
r' = (sqrt(max(0,1-Ce)) - r)/tau_r, effect site Ce' = (c - Ce)/tau_e. Dose ladder up/down, dwell per step.
Loop area in (c, r) vs dwell. A real first-order system would stay >0 as dwell -> inf; lag artefact -> 0."""
import math
def loop_area(dwell, tau_e=10.0, tau_r=2.0, steps=12, dt=0.05):
    cs = [i/(steps-1)*1.2 for i in range(steps)]
    seq = cs + cs[::-1]; Ce = 0.0; r = 1.0; pts = []
    for c in seq:
        for _ in range(int(dwell/dt)):
            Ce += dt*(c-Ce)/tau_e; r += dt*(math.sqrt(max(0, 1-Ce))-r)/tau_r
        pts.append((c, r))
    up, dn = pts[:steps], pts[steps:][::-1]
    return sum(abs(dn[i][1]-up[i][1]) for i in range(steps))/steps
for dwell in (2, 5, 10, 20, 40, 80):
    print(f"dwell={dwell} (tau_e=10): mean |r_down-r_up| = {loop_area(dwell):.3f}")
