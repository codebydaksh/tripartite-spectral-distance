#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent check of sigma(H_n) (no Sturm code): exact bisection on the source cubic
c(x) = x^3 - n x^2 - (2n^2-n-1) x + n^2 - n  (spec H_n = {-n, 0^(3n-4), roots of c}).
(i) 3 <= n <= 19: rational brackets of all three roots by sign changes, exact sigma interval.
(ii) n >= 20: the four sign conditions, as polynomials in n, are checked by an exact Sturm-free method:
     P(n) > 0 on [20, inf) via P(20) > 0 and all coefficients of P(20+s) >= 0  (here re-implemented)."""
from fractions import Fraction as Fr
from ic_common import need
def c(n, x): return x**3 - n*x**2 - (2*n*n - n - 1)*x + n*n - n
def bisect(n, a, b, it=80):
    fa = c(n, a); fb = c(n, b); need(fa * fb < 0, "no sign change")
    for _ in range(it):
        mdl = (a + b) / 2; fm = c(n, mdl)
        if fm == 0: return mdl, mdl
        if fa * fm < 0: b, fb = mdl, fm
        else: a, fa = mdl, fm
    return a, b
results = {}
for n in range(3, 20):
    # sign pattern: c(-2n)<0<c(0), c(1/2)<0, c(3n)>0  (checked) -> rho3 in (-2n,0), rho2 in (0,1/2), rho1 in (1/2,3n)
    need(c(n, Fr(-2*n)) < 0 < c(n, Fr(0)) and c(n, Fr(1, 2)) < 0 < c(n, Fr(3*n)), "sign pattern")
    r3 = bisect(n, Fr(-2*n), Fr(0)); r2 = bisect(n, Fr(0), Fr(1, 2)); r1 = bisect(n, Fr(1, 2), Fr(3*n))
    def rng(f, iv):  # range of a monotone-in-each-endpoint square expression via endpoints (convex: max at ends)
        vals = [f(iv[0]), f(iv[1])]; return vals
    hi = max((r1[0]-2*n)**2, (r1[1]-2*n)**2) + max(r2[0]**2, r2[1]**2) + max((r3[0]+n)**2, (r3[1]+n)**2)
    lo_t = lambda a, b: min(a*a, b*b) if a*b > 0 else Fr(0)
    lo = lo_t(r1[0]-2*n, r1[1]-2*n) + lo_t(r2[0], r2[1]) + lo_t(r3[0]+n, r3[1]+n)
    results[n] = (lo, hi)
lo3, hi3 = results[3]
print(f"sigma(H_3) in [{lo3.numerator}/{lo3.denominator}, ...] ~ [{float(lo3):.12f}, {float(hi3):.12f}]")
need(hi3 < Fr(5748, 10000), "sigma(H_3) < 0.5748 strictly")
need(max(h for l, h in results.values()) == hi3, "n=3 is the maximum for 3..19")
need(all(h < Fr(5959, 10000) for l, h in results.values()), "below rank-5 bound")
print("3<=n<=19: max sigma(H_n) attained at n=3, strictly < 0.5748 (exact)")
# (ii) polynomial conditions for n >= 20 ; build n^3*c(alpha n + beta + gamma/n) as poly in n
def padd(a, b):
    m = max(len(a), len(b)); return [(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(m)]
def pmul(a, b):
    r = [0]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b): r[i+j] += x*y
    return r
def sc(a, s): return [s*x for x in a]
def poly_cond(alpha, beta, gamma):
    X = [Fr(gamma), Fr(beta), Fr(alpha)]                       # x*n as poly in n
    t1 = pmul(pmul(X, X), X)                                    # (xn)^3
    t2 = pmul([0, 0, 1], pmul(X, X))                            # n^3 * n x^2 = n^2 (xn)^2
    t3 = pmul(pmul([-1, -1, 2], [0, 0, 1]), X)                  # n^3 (2n^2-n-1) x = (2n^2-n-1) n^2 (xn)
    t4 = pmul([0, -1, 1], [0, 0, 0, 1])                         # (n^2-n) n^3
    return padd(padd(t1, sc(t2, -1)), padd(sc(t3, -1), t4))
def positive_from(P, n0):
    S = []; pw = [Fr(1)]
    for cf in P:
        S = padd(S, [cf*a for a in pw]); pw = pmul(pw, [Fr(n0), Fr(1)])
    while S and S[-1] == 0: S.pop()
    return S[0] > 0 and all(v >= 0 for v in S)
# sanity of construction against direct evaluation
for n in (20, 37, 1000):
    for (al, be, ga) in [(0, Fr(1,2), 0), (2, Fr(-1,2), 1)]:
        P = poly_cond(al, be, ga); val = sum(cf * n**i for i, cf in enumerate(P))
        need(val == n**3 * c(n, al*n + be + Fr(ga, n)), "construction mismatch")
need(positive_from(sc(poly_cond(0, Fr(1,2), 0), -1), 20), "c(1/2)<0")
need(positive_from(poly_cond(0, Fr(1,2), -1), 20), "c(1/2-1/n)>0")
need(positive_from(sc(poly_cond(2, Fr(-1,2), -1), -1), 20), "c(2n-1/2-1/n)<0")
need(positive_from(poly_cond(2, Fr(-1,2), 1), 20), "c(2n-1/2+1/n)>0")
b20 = (Fr(1,2) + Fr(1,20))**2 + Fr(1,4) + 4*Fr(1,400)
need(b20 < Fr(5748, 10000), "n>=20 bound")
print(f"n>=20: sigma(H_n) < (1/2+1/n)^2+1/4+4/n^2 <= {float(b20)} < 0.5748; and sigma(H_n) >= 2(1/2-1/n)^2 -> 1/2")
print("IC5 PASSED: sigma(H_n) < 0.5748 for every n >= 3 (strict, exact); max at n=3")
