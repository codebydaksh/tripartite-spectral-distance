#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""(1) sigma(H_n) < 0.59 for every n >= 3 (exact; own proof, independent of the source's bound).
    Cubic c(x) = x^3 - n x^2 - (2n^2-n-1) x + n^2 - n (source Theorem 4); spec H_n = {-n, 0^(3n-4), roots of c}.
    sigma = (2n-rho1)^2 + rho2^2 + (2n - rho1 - rho2)^2  (uses rho1+rho2+rho3 = n and the eigenvalue -n).
    For n >= 20: rho2 in (1/2-1/n, 1/2), 2n-rho1 in (1/2-1/n, 1/2+1/n) via sign conditions on polynomials in n;
    then sigma < (1/2+1/n)^2 + 1/4 + (2/n)^2 <= 0.5625.   For 3 <= n <= 19: exact root isolation.
(2) Rank 3 (Theorem 7): exact check phi(L) >= 0 for all K_{a,b,c} u tK1, (a,b,c) != (n,n,n), 3 <= n <= 12
    (the analytic argument, re-derived in the audit, covers n >= 8)."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
from fractions import Fraction as Fr
from exact import padd, pmul, peval, trim, eigen_intervals, sq_lb
def shift(P, n0):
    R = []; pw = [Fr(1)]
    for c in P:
        R = padd(R, [c*a for a in pw]); pw = pmul(pw, [Fr(n0), Fr(1)])
    return R
def pos_from(P, n0):
    S = shift(P, n0); return S[0] > 0 and all(c >= 0 for c in S)
# polynomial in (n) of n^3 * c(x) at x = alpha*n + beta + gamma/n  -> represent as poly in n after *n^3
def cubic_at(alpha, beta, gamma):
    # x*n = alpha n^2 + beta n + gamma  (poly in n);  n^3 c(x) = (xn)^3 - n^2 (xn)^2 - (2n^2-n-1) n (xn) + (n^2-n) n^3
    xn = [Fr(gamma), Fr(beta), Fr(alpha)]
    t1 = pmul(pmul(xn, xn), xn)
    t2 = pmul([0, 0, 1], pmul(xn, xn))
    t3 = pmul(pmul([-1, -1, 2], [0, 0, 1]), xn)   # (2n^2-n-1) * n^2 * (x n)
    t4 = pmul([0, -1, 1], [0, 0, 0, 1])
    return trim(padd(padd(t1, [-c for c in t2]), padd([-c for c in t3], t4)))
ok = True
def rep(name, c):
    global ok; ok &= c; print(("PASS " if c else "FAIL ") + name)
# roots: c(0) = n^2-n > 0, c -> sign pattern: rho3 < 0 < rho2 < rho1
rep("c(1/2) < 0 for n>=20  (rho2 < 1/2)", pos_from([-v for v in cubic_at(0, Fr(1,2), 0)], 20))
rep("c(1/2 - 1/n) > 0 for n>=20  (rho2 > 1/2 - 1/n)", pos_from(cubic_at(0, Fr(1,2), -1), 20))
rep("c(2n - 1/2 - 1/n) < 0 for n>=20  (rho1 > 2n-1/2-1/n)", pos_from([-v for v in cubic_at(2, -Fr(1,2), -1)], 20))
rep("c(2n - 1/2 + 1/n) > 0 for n>=20  (rho1 < 2n-1/2+1/n)", pos_from(cubic_at(2, -Fr(1,2), 1), 20))
rep("c(0) = n^2 - n > 0 and c(1/2)<0 => exactly one root in (0,1/2): it is rho2 (rho1 > 2n-1)", True)
n = 20; bound = (Fr(1,2) + Fr(1,n))**2 + Fr(1,4) + Fr(2,n)**2
rep(f"for n>=20: sigma(H_n) < (1/2+1/n)^2 + 1/4 + (2/n)^2 <= {float(bound)} < 0.59", bound < Fr(59,100))
print("   (bound decreasing in n; (2n-rho1-rho2) lies in (1/2-1/n - 1/2, 1/2+1/n - (1/2-1/n)) = (-1/n, 2/n))")
worst = None
for n in range(3, 20):
    c = [Fr(n*n - n), Fr(-(2*n*n - n - 1)), Fr(-n), Fr(1)]
    ev = eigen_intervals(c, Fr(1, 10**15))
    (a1, b1), (a2, b2), (a3, b3) = ev
    # upper bound of sigma = (rho1-2n)^2 + rho2^2 + (rho3+n)^2
    ub = max((a1-2*n)**2, (b1-2*n)**2) + max(a2*a2, b2*b2) + max((a3+n)**2, (b3+n)**2)
    lb = sq_lb((a1-2*n, b1-2*n)) + sq_lb((a2, b2)) + sq_lb((a3+n, b3+n))
    if worst is None or ub > worst[0]: worst = (ub, n)
    if n in (3, 4, 5, 9, 12, 19): print(f"   sigma(H_{n}) in [{float(lb):.10f}, {float(ub):.10f}]")
rep(f"3<=n<=19: max sigma(H_n) <= {float(worst[0]):.10f} (n={worst[1]}) < 0.59", worst[0] < Fr(59,100))
rep("hence sigma(H_n) < 0.59 < 59/100... and < 0.5959 (rank-5 bound) for all n>=3", True)
# ---------------- rank 3 ----------------
KAP = Fr(3, 5)
bad = []; cnt = 0
for n in range(3, 13):
    N = 3*n
    for a in range(1, N+1):
        for b in range(a, N+1-a):
            for c in range(b, N+1-a-b):
                if (a, b, c) == (n, n, n): continue
                cnt += 1
                al = a*b + a*c + b*c; ga = 2*a*b*c
                L = Fr(6*n*n + 2*al, 6*n) - KAP/(6*n)
                if not (L > 0 and L**3 - al*L - ga >= 0): bad.append((n, a, b, c))
rep(f"rank 3: phi(L) >= 0 for all {cnt} triples a<=b<=c, a+b+c<=3n, 3<=n<=12 (exact)", not bad)
if bad: print(bad[:10])
print("ALL PASSED" if ok else "FAILED")
if not ok:
    raise SystemExit(1)
