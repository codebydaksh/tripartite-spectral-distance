#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact certificate replacing the floating-point scan for the paw family (pendant class 1, no isolated
vertices) for n in [n_lo, n_hi].  Integers/Fractions only.

Family: classes F(1) - X(x) ; triangle X(x), Y(y), Z(z);  x=n+p, y=n+q, z=n+r, p+q+r=-1, x,y,z>=1.
q(l) = l^4 - m l^2 - 2T l + T,  m = xy+xz+yz+x, T = xyz;  roots rho1>rho2>0>rho3>rho4 (rho2<1/2<rho1),
sigma = 2m + 6n^2 - 6n rho1 - 2n rho2.

Completeness: if sigma < 3/5 then lambda1 > 2n - sqrt(3/5) and (Nikiforov, omega=3) m >= 3/4 lambda1^2,
so m > 3/4 (2n - c)^2 for any rational c >= sqrt(3/5).  We enumerate a box that provably contains all
integer (p,q) satisfying this necessary condition, filter exactly, and certify each survivor (except H_n,
(p,q,r)=(-1,0,0)) has sigma >= 3/5 by:
   r_hi in (0,1/2) with q(r_hi) < 0   => rho2 < r_hi ;
   L = (2m + 6n^2 - 2n r_hi - 3/5)/(6n),  L > r_hi and q(L) > 0  => rho1 < L ;
   hence sigma > 2m + 6n^2 - 6nL - 2n r_hi = 3/5.
r_hi is the rational 1/2 - eta1 with eta1 = (m/4 - 1/16)/(2T + m)  (q(1/2-eta1) <= 0 is proved on paper;
here it is simply re-checked exactly, with a fallback to a float-proposed value if equality/failure occurs)."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import sys, math
from fractions import Fraction as Fr
C_HI = Fr(7746, 10000)                 # >= sqrt(3/5)
assert C_HI * C_HI >= Fr(3, 5)
KAP = Fr(3, 5)

def qval(m, T, l):  # exact
    l2 = l * l
    return l2 * l2 - m * l2 - 2 * T * l + T

def certify(n, p, q):
    r = -1 - p - q
    x, y, z = n + p, n + q, n + r
    m = x*y + x*z + y*z + x; T = x*y*z
    eta1 = Fr(4*m - 1, 16) / (2*T + m)
    r_hi = Fr(1, 2) - eta1
    if not (0 < r_hi < Fr(1, 2) and qval(m, T, r_hi) < 0):
        return False, "r_hi"
    L = (2*m + 6*n*n - 2*n*r_hi - KAP) / (6*n)
    if not (L > r_hi and qval(m, T, L) > 0):
        return False, "L"
    return True, None

def run(n_lo, n_hi):
    total = 0; surv = 0; fails = []
    for n in range(n_lo, n_hi + 1):
        thr = Fr(3, 4) * (2*n - C_HI)**2      # necessary: m > thr
        # box: m = 3n^2 - n + (1-A)/2 + p  => (p-1)^2+q^2+r^2 = A - 2p + 1 = 2(3n^2 - n - m) + 2  < 2(3n^2-n-thr)+2
        bound = 2*(3*n*n - n - thr) + 2
        R = math.isqrt(int(bound)) + 2
        for p in range(1 - R, 2 + R):
            for q in range(-R, R + 1):
                r = -1 - p - q
                x, y, z = n + p, n + q, n + r
                if min(x, y, z) < 1:
                    continue
                total += 1
                m = x*y + x*z + y*z + x
                if not (m > thr):
                    continue
                # sanity: the box really contains every survivor
                assert (p-1)**2 + q*q + r*r < bound
                if (p, q, r) == (-1, 0, 0):
                    continue
                surv += 1
                ok, why = certify(n, p, q)
                if not ok:
                    fails.append((n, p, q, r, why))
    return total, surv, fails

if __name__ == "__main__":
    n_lo, n_hi = int(sys.argv[1]), int(sys.argv[2])
    total, surv, fails = run(n_lo, n_hi)
    print(f"n in [{n_lo},{n_hi}]: box points={total}, survivors of necessary condition (excl. H_n)={surv}, failures={len(fails)}")
    if fails:
        print("first failures:", fails[:20]); sys.exit(1)
    print(f"PAW (pendant 1, t=0) EXACT CERTIFICATE PASSED for {n_lo} <= n <= {n_hi}: sigma >= 3/5 for every member except H_n")
