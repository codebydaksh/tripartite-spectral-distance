#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Attempts to FALSIFY Theorem 10 (n >= 1000, D >= 2):  Pi/n^4 >= 83.7 D - 36.9.
Pi is evaluated EXACTLY (Fractions) from its definition 216 n^3 c3(L) computed directly from (x,y,z) --
not from the Pi formula -- at admissible integer configurations at the extremes of the domain:
D tiny (2) and huge (close to the a-priori maximum ~2.75n), offsets concentrated in one class or spread,
k at both extremes of |k| <= sqrt(2D/3), and e = theta/n with theta at both ends [0.37, 0.4376] and beyond.
Also: overlap consistency for 1000 <= n <= 1500 is provided separately by the exact paw certificates."""
import math
from fractions import Fraction as Fr
from ic_common import need
KAP = Fr(3, 5)
def pi_direct(n, p, q, e):
    r = -1 - p - q; x, y, z = n + p, n + q, n + r
    m = x*y + x*z + y*z + x; T = x*y*z; r2 = Fr(1, 2) - e
    L = (2*m + 6*n*n - 2*n*r2 - KAP) / (6*n)
    c3 = L**3 + r2*L**2 + (r2*r2 - m)*L + r2**3 - m*r2 - 2*T
    return 216 * n**3 * c3, (p+1)**2 + q*q + r*r
worst = None; tested = 0
for n in [1000, 1001, 1499, 1500, 10**4, 10**6, 10**9, 10**12]:
    Rmax = math.isqrt(int(Fr(275, 100)*n)) + 1          # admissible |offsets| (V <= 2.75 n) and a bit beyond
    configs = set()
    for a in [0, 1, 2, 3, 5, Rmax // 4, Rmax // 2, Rmax - 1, Rmax]:
        for b in [0, 1, -1, a, -a, a // 2, -(a // 2)]:
            for p in [-1 - a, -1 + a, a, -a, -1]:
                q = b; configs.add((p, q))
    for (p, q) in configs:
        r = -1 - p - q
        D = (p+1)**2 + q*q + r*r
        if D < 2 or D > 3*n: continue
        for th in [Fr(37, 100), Fr(4376, 10000), Fr(1, 2)]:
            val, D2 = pi_direct(n, p, q, th / n)
            need(D2 == D, "D")
            lhs = val / n**4; bound = Fr(837, 10)*D - Fr(369, 10)
            tested += 1
            need(lhs >= bound, f"FALSIFIED at n={n}, p={p}, q={q}, theta={th}: {float(lhs)} < {float(bound)}")
            ratio = lhs - bound
            if worst is None or ratio < worst[0]: worst = (ratio, n, p, q, float(th), D)
print(f"tested {tested} exact extreme configurations; smallest slack Pi/n^4 - (83.7D - 36.9) = {float(worst[0]):.4f} at n={worst[1]}, (p,q)=({worst[2]},{worst[3]}), theta={worst[4]}, D={worst[5]}")
print("IC4: no counterexample to the tail inequality at the domain extremes")
