#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Manhattan Step 3, family A: G = K_{a,b,c} u tK1 on 3n vertices. Exact checks of every numeric
inequality used in the analytic proof (valid for all n >= 3), plus an independent exact enumeration."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import eigen_intervals, charpoly_int
ok = True
def need(name, cond):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name)
T = lambda n: 1 + Fr(2, 3*n)
# (0) sigma(H_n) < T(n) is Lemma M1 step 3 (exact, proved there). Here: target is sigma >= T(n).
# (1) t >= 1:  lambda1 <= 2(3n-1)/3 = 2n - 2/3, so sigma >= 2u >= 4/3 > 11/9 >= T(n).
need("t>=1: 4/3 > 11/9 >= T(n) for n>=3", Fr(4,3) > Fr(11,9) and T(3) == Fr(11,9))
# (2) Q >= 3 (Loeschian values: Q in {1,3,4,7,...}, never 2):
res = {(d1*d1 + d1*d2 + d2*d2) % 3 for d1 in range(3) for d2 in range(3)}
need("Q = d1^2+d1d2+d2^2 = (d1-d2)^2 + 3d1d2, so Q mod 3 in {0,1} (all 9 residue pairs checked): Q != 2", res == {0, 1})
rho = Fr(385,1000); need("rho=0.385 >= 2/sqrt(27)  (rho^2 >= 4/27)", rho*rho >= Fr(4,27))
# bound: 4 <= T^2 + 8 rho sqrt(1.5 T/n) + T^3/(24 n); every term decreasing in n -> check n=3 with r >= sqrt(1.5T/3)
n=3; r=Fr(7818,10000); need("r^2 >= 1.5*T(3)/3", r*r >= Fr(3,2)*T(n)/n)
lhs = T(n)**2 + 8*rho*r + T(n)**3/(24*n)
need(f"Q>=3 impossible: T^2 + 8 rho sqrt(1.5T/n) + T^3/(24n) = {float(lhs):.4f} < 4 at n=3 (decreasing in n)", lhs < 4)
# (3) Q = 1: sigma >= 4/(9n) + 2/sqrt3 >= T  <=>  4/3 >= (1 + 2/(9n))^2 ; check n=3 (RHS decreasing)
need("Q=1: 4/3 >= (1+2/(9n))^2 at n=3 (hence all n>=3)", Fr(4,3) >= (1+Fr(2,27))**2)
# (4) independent exact enumeration: all K_{a,b,c} u tK1, 1<=a<=b<=c, a+b+c<=3n, n=3..NMAX
if len(sys.argv) > 1: sys.exit("REFUSED: no arguments (enumeration range is fixed)")
NMAX = 25   # cross-check range (the proof itself covers all n >= 3)
W = Fr(1, 10**9); worst = None; cnt = 0
for n in range(3, NMAX+1):
    N = 3*n; Tn = T(n)
    for a in range(1, N+1):
        for b in range(a, N+1):
            for c in range(b, N+1):
                if a+b+c > N or (a,b,c) == (n,n,n): continue
                cnt += 1
                m = a*b+b*c+c*a
                if 4*m < 3*(2*n - Tn/2)**2:     # Turan: lambda1 < 2n - T/2  =>  sigma > T
                    continue
                cp = [-2*a*b*c, -m, 0, 1]       # t^3 - m t - 2abc (ascending coefficients)
                (l1, v1, v2) = eigen_intervals(cp, W)
                dist = lambda iv, t: max(Fr(0), iv[0]-t, t-iv[1])
                lb = dist(l1, 2*n) + dist(v1, -n) + dist(v2, -n)
                if worst is None or lb - Tn < worst[0]: worst = (lb - Tn, n, (a,b,c,N-a-b-c))
                if lb < Tn: print("FAIL certified bound below T for", n, (a,b,c), float(lb)); sys.exit(1)
indep = sum(1 for n in range(3, NMAX+1) for c in range(1, 3*n+1) for b in range(1, c+1) for a in range(1, b+1) if a+b+c <= 3*n) - (NMAX-2)
need(f"enumeration n=3..{NMAX}: {cnt} tripartite graphs other than K_n,n,n (independent recount {indep}; expected 81180) all have sigma >= T(n); "
     f"smallest certified lower-bound margin {float(worst[0]):.5f} at n={worst[1]}, (a,b,c,t)={worst[2]} (among root-certified cases)", ok and cnt == indep == 81180)
print("ALL TRIPARTITE CHECKS PASS" if ok else "TRIPARTITE CHECK FAILURE"); sys.exit(0 if ok else 1)
