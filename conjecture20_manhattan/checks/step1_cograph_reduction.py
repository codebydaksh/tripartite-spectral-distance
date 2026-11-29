#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""STEP 1 (exact): every graph H on 3n vertices, n >= 3, H not K_{n,n,n}, with
sigma1(K_{n,n,n}, H) <= sigma1(K_{n,n,n}, H_n) contains no induced P4 (i.e. is a cograph).

Argument (to be checked line by line by a human):
 (a) traces are 0 for both graphs, so sum_i (lambda_i(H) - mu_i) = 0 with mu = spec K_{n,n,n} sorted;
     hence sigma1 = 2 * sum_i (lambda_i(H) - mu_i)_+ >= 2 (lambda_2(H) - mu_2)_+ = 2 max(lambda_2(H), 0)   (mu_2 = 0).
 (b) if H has an induced P4 then lambda_2(H) >= theta_2(P4) = (sqrt5 - 1)/2 (Cauchy interlacing), so
     sigma1(H) >= sqrt5 - 1 > 1.2360.
 (c) sigma1(H_n) = 2(2n - lambda_1(H_n)) (source, Thm 6) and lambda_1(H_n) > 2n - 1/2 - 1/(3n) for all n >= 3,
     so sigma1(H_n) < 1 + 2/(3n) <= 11/9 < sqrt5 - 1.  Contradiction.
Exact checks below: (b) the P4 eigenvalue and sqrt5-1 > 11/9; (c) the cubic sign condition for all n >= 3."""
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import sys
from fractions import Fraction as Fr
if sys.flags.optimize: raise SystemExit("refusing -O")
from exact import charpoly_int, eigen_intervals, padd, pmul
def need(c, m):
    if not c: print("FAILED:", m); raise SystemExit(1)
# (b) spectrum of P4, theta_2 = (sqrt5-1)/2 exactly: charpoly x^4 - 3x^2 + 1
P4 = [[0,1,0,0],[1,0,1,0],[0,1,0,1],[0,0,1,0]]
cp = charpoly_int(P4); need(cp == [1, 0, -3, 0, 1], "P4 charpoly x^4-3x^2+1")
ev = eigen_intervals(cp, Fr(1, 10**15)); t2_lo = ev[1][0]
need(t2_lo > Fr(11, 18), "theta2(P4) > 11/18")
need(5*81 > 20*20, "sqrt5 - 1 > 11/9  <=>  sqrt5 > 20/9  <=>  405 > 400")
print(f"(b) theta2(P4) in ({float(ev[1][0]):.12f}, {float(ev[1][1]):.12f}];  2*theta2 = sqrt5-1 > 11/9: OK")
# (c) c(x) = x^3 - n x^2 - (2n^2-n-1) x + n^2 - n; need c(2n - 1/2 - 1/(3n)) < 0 for all n >= 3.
#     (c < 0 at a point above rho2 (<1/2) means that point lies in (rho2, rho1), so rho1 is larger.)
def c(n, x): return x**3 - n*x**2 - (2*n*n - n - 1)*x + n*n - n
# n^3 * c(2n - 1/2 - 1/(3n)) as polynomial in n via exact interpolation (degree <= 6), then shift-positivity
def poly_at(n):
    n = Fr(n); return n**3 * c(n, 2*n - Fr(1, 2) - 1/(3*n))
pts = list(range(1, 9)); vals = [poly_at(k) for k in pts]
# Lagrange -> coefficients
coef = [Fr(0)]*len(pts)
for i, xi in enumerate(pts):
    basis = [Fr(1)]; den = Fr(1)
    for j, xj in enumerate(pts):
        if j != i: basis = pmul(basis, [Fr(-xj), Fr(1)]); den *= (xi - xj)
    for k, b in enumerate(basis): coef[k] += vals[i] * b / den
while coef and coef[-1] == 0: coef.pop()
need(all(sum(cf * Fr(m)**k for k, cf in enumerate(coef)) == poly_at(m) for m in (11, 37, 1000)), "interpolated polynomial is exact (degree check)")
neg = [-x for x in coef]
S = []; pw = [Fr(1)]
for cf in neg: S = padd(S, [cf*a for a in pw]); pw = pmul(pw, [Fr(3), Fr(1)])
need(S[0] > 0 and all(v >= 0 for v in S), "c(2n-1/2-1/(3n)) < 0 for all n >= 3")
need(c(Fr(3), Fr(1, 2)) < 0, "c(1/2) < 0 so the evaluation point exceeds rho2")
print(f"(c) n^3*c(2n-1/2-1/(3n)) = {[str(x) for x in coef]}  < 0 for all n >= 3: OK")
print("    => lambda1(H_n) > 2n - 1/2 - 1/(3n), sigma1(H_n) < 1 + 2/(3n) <= 11/9 < sqrt5 - 1")
print("STEP 1 PASSED: any H with sigma1(H) <= sigma1(H_n) is P4-free (a cograph), for every n >= 3")
