#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Self-contained proof (no use of the source's Theorem 6) that sigma_1(K_{n,n,n}, H_n) = 2(2n - lambda1(H_n))
for all n >= 3. H_n = paw(n,n,n-1,1); its quartic is q = t^4 - M t^2 - 2R t + R with M = 3n^2-n-1, R = n^2(n-1).
Plan: (1) q = (t+n) c(t) exactly; (2) c(-n) < 0 < c(0) for all n>=3, so c has a root r in (-n,0);
(3) then the negative eigenvalues are -n and r >= -n, lambda2 > 0, lambda1 <= 2n (Turan), so
sigma = (2n-l1) + l2 + (r+n) = 2(2n-l1) by the trace identity l1+l2+r-n = 0."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import MP
ok=True
def need(name,c):
    global ok; ok&=bool(c); print(("PASS " if c else "FAIL ")+name)
NV=2; n=MP.var(0,NV); t=MP.var(1,NV)
M=3*n*n-n-1; R=n*n*(n-1)
q=t**4-M*t*t-2*R*t+R
# synthetic division by (t+n): coefficients in n
coef=[MP.const(1,NV), MP.const(0,NV), -1*M, -2*R, R]   # t^4..t^0
b=[coef[0]]
for k in range(1,5): b.append(coef[k]-n*b[-1])
need("remainder q(-n) = 0", b[4].is_zero())
c=b[:4]   # c(t)= b0 t^3 + b1 t^2 + b2 t + b3
cpoly=c[0]*t**3+c[1]*t*t+c[2]*t+c[3]
need("q = (t+n) c(t)", (q-(t+n)*cpoly).is_zero())
def univ(P):   # polynomial in n only -> dict power->coef
    return {k[0]:v for k,v in P.t.items()}
def shift_coeffs(d, n0):  # coefficients of P(n0 + k) in k
    deg=max(d); out=[Fr(0)]*(deg+1)
    from math import comb
    for p,v in d.items():
        for j in range(p+1): out[j]+=v*comb(p,j)*Fr(n0)**(p-j)
    return out
# evaluate c at t=-n and t=0 as polynomials in n
cm=sum((c[i]*(-1*n)**(3-i) for i in range(4)), MP.const(0,NV)); c0=c[3]
for name,P,sgn in (("c(-n)",cm,-1),("c(0)",c0,1)):
    sc=shift_coeffs(univ(P),3)
    allsign=all(sgn*x>=0 for x in sc) and any(x!=0 for x in sc)
    need(f"{name} = {sorted(univ(P).items(),reverse=True)}; with n=3+k all coefficients have sign {'+' if sgn>0 else '-'}  => {name} {'>' if sgn>0 else '<'} 0 for all n>=3", allsign)
print("so c has a root r in (-n,0); c also has the two positive roots l1>l2>0 (q has inertia (2,.,2)), hence nu1 = r >= -n = nu2.")
print("sigma = |l1-2n| + l2 + |r+n| + 0 = (2n-l1) + l2 + (r+n) = 2(2n-l1)   [trace: l1+l2+r-n=0; l1<=2n by Turan]")
print("ALL PASS" if ok else "FAILURE"); sys.exit(0 if ok else 1)
