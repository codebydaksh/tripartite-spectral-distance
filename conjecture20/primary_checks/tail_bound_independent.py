#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent exact recomputation of Theorem 10 (paw family, pendant 1, t=0, n >= N0).
Pi is expanded in D, k, theta and n with e = theta/n, A = D-2k+1, p = k-1, kappa = 3/5.
Then Pi/n^4 = M(D,k,theta) + sum_{j>=1} c * D^a k^b theta^c n^{-j}.  We print M exactly and bound the
rest by eps*D + delta using |k| <= sqrt(2D/3), 0 <= theta <= 1/2, 2 <= D <= 3n, n >= N0 (exact Fractions)."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import sys
from fractions import Fraction as Fr
from exact import MP
N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 1000
kap = Fr(3, 5)
NV = 4  # variables: n, e, D, k   (theta handled by e = theta/n  <=> exponent shift)
n, e, D, k = (MP.var(i, NV) for i in range(NV))
A = D - 2*k + 1; p = k - 1
Z = 1 + 2*p - A - kap
Pi = (432*e*n**5 + 36*(3*A + 8*e**2 - 12*e - 9*kap + 6*p + 3)*n**4
      - 4*(18*A*e - 54*A*p - 27*A + 40*e**3 - 48*e**2 - 36*e*p - 27*kap + 108*p**3 + 108*p**2 + 108*p + 27)*n**3
      + 6*Z*(-3*A + 4*e**2 - 4*e - 6*kap + 6*p + 6)*n**2 - 6*Z**2*n + Z**3)
# monomial n^a e^b D^c k^d  ->  theta^b D^c k^d n^{a-b-4}
main = {}; rest = []
for (a, b, c, d), coef in Pi.t.items():
    j = -(a - b - 4)           # power of 1/n
    assert j >= 0, ("growing power of n", a, b, c, d)
    if j == 0:
        main[(b, c, d)] = main.get((b, c, d), 0) + coef
    else:
        rest.append((coef, b, c, d, j))
print("main part M(theta,D,k) (theta^b D^c k^d : coef):", {kk: str(v) for kk, v in main.items() if v != 0})
assert {kk for kk, v in main.items() if v != 0} <= {(1, 0, 0), (0, 1, 0), (0, 0, 0)}, "main part has unexpected terms"
assert main[(1,0,0)] == 432 and main[(0,1,0)] == 108 and main[(0,0,0)] == -324*kap
print("main part = 432*theta + 108*D - 324*kappa   CONFIRMED (no k-dependence)")
# bound the rest
sq23_hi = Fr(8165, 10000)       # >= sqrt(2/3) = 0.81649658...
assert sq23_hi**2 >= Fr(2, 3)
sqrt3_hi = Fr(17321, 10000); assert sqrt3_hi**2 >= 3
sqrtN0_lo = Fr(int(N0**0.5) - 1);  assert sqrtN0_lo**2 <= N0
eps = Fr(0); delta = Fr(0)
for coef, b, c, d, j in rest:
    cc = abs(coef) * sq23_hi**d * Fr(1, 2)**b          # |k|^d <= (2/3)^{d/2} D^{d/2}, theta^b <= 2^-b
    s = 2*c + d                                          # D^c |k|^d <= ... D^{s/2}
    nj = Fr(1, N0**j)
    if s == 0:
        delta += cc * nj
    elif s == 1:                                         # sqrt(D) <= D/20 + 5
        eps += cc * nj / 20; delta += 5 * cc * nj
    else:                                                # D^{s/2} <= D * (3n)^{(s-2)/2}
        h = s - 2                                        # (3n)^{h/2} n^{-j} = 3^{h/2} n^{h/2 - j}
        assert h <= 2*j, ("unbounded monomial", coef, b, c, d, j)
        g = 2*j - h                                      # n^{-g/2}
        nf = Fr(1, N0**(g//2)) if g % 2 == 0 else Fr(1, N0**(g//2)) / sqrtN0_lo
        eps += cc * sqrt3_hi**h * nf
print(f"N0={N0}: error <= eps*D + delta with eps={float(eps):.6f}, delta={float(delta):.6f}")
th_lo = Fr(37, 100)
lower_slope = 108 - eps; lower_const = 432*th_lo - 324*kap - delta
print(f"Pi/n^4 >= {float(lower_slope):.4f}*D + {float(lower_const):.4f};  at D=2: {float(2*lower_slope+lower_const):.4f}")
assert lower_slope > 0 and 2*lower_slope + lower_const > 0
print("TAIL BOUND (independent) PASSED for n >=", N0, "given the domain facts theta in [0.37,0.5], D<=3n, 3k^2<=2D")
