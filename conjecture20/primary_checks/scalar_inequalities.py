#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact checks of the one-variable inequalities used on paper (own code).
Technique: to prove P(n) > 0 for all real n >= n0, expand P(n0 + t) and check every coefficient >= 0
with positive constant term (sufficient, exact)."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
from fractions import Fraction as Fr
from exact import padd, pmul, peval, trim
def shift(P, n0):                      # coefficients of P(n0 + t) in t
    R = []; pw = [Fr(1)]
    for c in P:
        R = padd(R, [c * a for a in pw]); pw = pmul(pw, [Fr(n0), Fr(1)])
    return R
def pos_from(P, n0):
    S = shift(P, n0); return S[0] > 0 and all(c >= 0 for c in S)
def poly(*cs): return [Fr(c) for c in cs]
N = poly(0, 1)
def P(*terms):  # helper: build poly from callables
    return terms
ok = True
def report(name, cond):
    global ok; ok &= cond; print(("PASS " if cond else "FAIL ") + name)

sqrt06_hi = Fr(7746, 10000); assert sqrt06_hi**2 >= Fr(3, 5)
# Lemma 4 constants: (3/4)(2n - c)^2 = 3n^2 - 3c n + (3/4)c^2 ; manuscript uses 3n^2 - 2.3238 n + 0.45
print("Lemma 4: 3*sqrt(0.6) <= 3*0.7746 =", float(3*sqrt06_hi), "; manuscript 2.3238 >= that:", Fr(23238,10000) >= 3*sqrt06_hi)
report("Lemma 4 rounding is in the safe direction (2.3238 >= 3*0.7746 >= 3*sqrt(3/5))", Fr(23238,10000) >= 3*sqrt06_hi)
report("Lemma 4 constant 0.45 <= (3/4)*(3/5)", Fr(45,100) <= Fr(3,4)*Fr(3,5))
# Lemma 5: 0.75 n^2 - (2.3238 + 3c) n + 0.45 > 0
for c, n0 in ((2, 12), (4, 20)):
    Q = poly(Fr(45,100), -(Fr(23238,10000) + 3*c), Fr(3,4))
    report(f"Lemma 5, c={c}: 0.75n^2-(2.3238+3c)n+0.45>0 for n>={n0}", pos_from(Q, n0))
    report(f"Lemma 5, c={c}: threshold sharp (fails at n={n0-1})", peval(Q, n0-1) <= 0)
# Prop 9: L = 2n - 0.78, s = 3n-2 :  L^4 - L^2 (s^2/3 + s/3 + 1/3) - (s/3)^3 (2L-1)
L = poly(Fr(-78,100), 2); s = poly(-2, 3)
s2 = pmul(s, s); L2 = pmul(L, L)
Fm = padd(padd([c/3 for c in s2], [c/3 for c in s]), [Fr(1,3)])
s3 = pmul(s2, s); cube = [c/27 for c in s3]
expr = padd(pmul(L2, L2), [-c for c in padd(pmul(L2, Fm), pmul(cube, padd(pmul(L, [2]), [-1])))])
expr = trim(expr)
print("Prop 9 polynomial:", [str(c) for c in expr])
claimed = [Fr(-168204593,168750000), Fr(9698573,1687500), Fr(-82777,7500), Fr(174,25)]
report("Prop 9 polynomial equals manuscript's cubic", expr == claimed)
report("Prop 9 cubic > 0 for all n >= 1", pos_from(expr, 1))
report("Prop 9: 0.78^2 = 0.6084 > 3/5 and 0.78 > sqrt(3/5)", Fr(78,100)**2 > Fr(3,5))
report("Prop 9: L=2n-0.78 >= 1/2 for n>=1", peval(L, 1) >= Fr(1,2))
# Theorem 10 domain facts for n >= 1000 (re-derived independently)
# (1) n*eta1_lb >= 0.37 with eta1_lb = ((3n^2-2.6n)/4 - 1/16)/(2(n-1/3)^3 + 3n^2)
num = pmul(N, padd([c/4 for c in poly(0, Fr(-26,10), 3)], [Fr(-1,16)]))
n13 = poly(Fr(-1,3), 1); den = padd([2*c for c in pmul(pmul(n13, n13), n13)], poly(0, 0, 3))
report("Thm10 (1): n*eta1 >= 0.37 for n >= 1000", pos_from(padd(num, [-Fr(37,100)*c for c in den]), 1000))
report("Thm10 (1'): m >= 3n^2-2.6n follows from Lemma 4 (2.3238n-0.45 <= 2.6n)", Fr(23238,10000) <= Fr(26,10))
# (2) V <= 2.75n : need g(u)=u^2/2 - a u - c > 0 at u^2=2.75n with a=sqrt(2/3), c=1.3238n-0.45
#     i.e. (1.375n - 1.3238n + 0.45) > a*sqrt(2.75n)  <=> (0.0512n+0.45)^2 > (2/3)(2.75n), both sides >=0
lhs = poly(Fr(45,100), Fr(512,10000)); Q = padd(pmul(lhs, lhs), poly(0, -Fr(2,3)*Fr(275,100)))
report("Thm10 (2): V <= 2.75n for n >= 1000", pos_from(Q, 1000))
#     derivation of c: m <= s^2/3 - V/2 + s/3 + sqrt(2V/3), s=3n-1  =>  s^2/3+s/3 = 3n^2 - n ; with Lemma 4
#     V/2 - sqrt(2V/3) < 3n^2 - n - (3n^2 - 2.3238n + 0.45) = 1.3238n - 0.45   (exact identity check below)
s_ = poly(-1, 3); report("Thm10: (s^2+s)/3 = 3n^2-n for s=3n-1", trim(padd([c/3 for c in pmul(s_, s_)], [c/3 for c in s_])) == poly(0, -1, 3))
# (3) D <= V + 2/3 + 2 sqrt(2V/3) < 3n :  0.25n - 2/3 > 2 sqrt(11n/6)  <=> (0.25n-2/3)^2 > 4*(11/6)n
Q = padd(pmul(poly(-Fr(2,3), Fr(1,4)), poly(-Fr(2,3), Fr(1,4))), poly(0, -Fr(22,3)))
report("Thm10 (3): D < 3n for n >= 1000", pos_from(Q, 1000))
# (4) x_i >= n - 1/3 - sqrt(11n/6) >= 0.95n : (0.05n - 1/3)^2 >= 11n/6
Q = padd(pmul(poly(-Fr(1,3), Fr(5,100)), poly(-Fr(1,3), Fr(5,100))), poly(0, -Fr(11,6)))
report("Thm10 (4): every class >= 0.95n for n >= 1000", pos_from(Q, 1000))
report("Thm10 (4'): 0.95^3 >= 0.857", Fr(95,100)**3 >= Fr(857,1000))
report("Thm10 (5): 3/(8*0.857) <= 1/2 (so theta <= 0.5)", Fr(3)/(8*Fr(857,1000)) <= Fr(1,2))
# Rank 3 analytic constants (Theorem 7 step 6)
A1 = lambda n: (1 - Fr(1,3*n) + Fr(1,27*n*n))**2
report("Thm7: A1(8) >= 0.9", A1(8) >= Fr(9,10))
# A2(n) = 1 - 4/(3 sqrt3 n) + 1/(3n^2) - 1/(27 n^4) >= 0.9 at n=8 using sqrt3 >= 1.732
A2lb = lambda n: 1 - Fr(4,1)/(3*Fr(1732,1000)*n) + Fr(1,3*n*n) - Fr(1,27*n**4)
report("Thm7: A2(8) >= 0.9 (with sqrt3>=1.732, safe direction)", A2lb(8) >= Fr(9,10))
report("Thm7: 32/27 < 2", Fr(32,27) < 2)
print("ALL SCALAR CHECKS PASSED" if ok else "SOME SCALAR CHECK FAILED")
if not ok:
    raise SystemExit(1)
