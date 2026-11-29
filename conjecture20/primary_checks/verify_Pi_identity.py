#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact symbolic check (own polynomial code) of the manuscript identity  216 n^3 c3(L) = Pi
for the paw family with pendant 1, t = 0, and of the factorisation q = (lam - rho2) c3 ;
also the Hn spectrum relation (x+n)*cubic = paw quartic at (x,y,z)=(n-1,n,n)."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
from fractions import Fraction as Fr
from exact import MP
NV = 6; n, p, q, e, k, lam = (MP.var(i, NV) for i in range(NV))
r = -1 - p - q
x, y, z = n + p, n + q, n + r
m = x*y + x*z + y*z + x
T = x*y*z
rho2 = Fr(1, 2) - e
W = 6*n*n + 2*m - 2*n*rho2 - k                      # W = 6 n L
lhs = W**3 + 6*n*rho2*W**2 + 36*n*n*(rho2**2 - m)*W + 216*n**3*(rho2**3 - m*rho2 - 2*T)
A = p*p + q*q + r*r
Z = 1 + 2*p - A - k
Pi = (432*e*n**5 + 36*(3*A + 8*e**2 - 12*e - 9*k + 6*p + 3)*n**4
      - 4*(18*A*e - 54*A*p - 27*A + 40*e**3 - 48*e**2 - 36*e*p - 27*k + 108*p**3 + 108*p**2 + 108*p + 27)*n**3
      + 6*Z*(-3*A + 4*e**2 - 4*e - 6*k + 6*p + 6)*n**2 - 6*Z**2*n + Z**3)
diff = lhs - Pi
print("terms in 216n^3 c3(L):", len(lhs.t), " terms in Pi:", len(Pi.t), " terms in difference:", len(diff.t))
assert diff.is_zero(), "Pi IDENTITY FAILS"
print("PI IDENTITY VERIFIED SYMBOLICALLY (exact, all n,p,q,e,kappa)")
# factorisation identity: (lam - r2) c3(lam) = lam^4 - m lam^2 - 2T lam + T - qval(r2)   where qval(r2)=q evaluated at r2
c3 = lam**3 + rho2*lam**2 + (rho2**2 - m)*lam + rho2**3 - m*rho2 - 2*T
quart = lam**4 - m*lam**2 - 2*T*lam + T
q_at = rho2**4 - m*rho2**2 - 2*T*rho2 + T
assert ((lam - rho2)*c3 - (quart - q_at)).is_zero()
print("FACTORISATION VERIFIED: (lam-rho2)c3(lam) = q(lam) - q(rho2); so q=(lam-rho2)c3 exactly when q(rho2)=0")
# D and k identities
D = A + 2*p + 1
assert (D - 2*(q*q + q*r + r*r)).is_zero(); print("D = A+2p+1 = 2(q^2+qr+r^2) VERIFIED")
assert ((q - r)**2 - (2*D - 3*(p+1)**2)).is_zero(); print("(q-r)^2 = 2D - 3k^2 VERIFIED")
mform = 3*n*n - n + (1 - A)*Fr(1,2) + p
assert (m - mform).is_zero(); print("m = 3n^2 - n + (1-A)/2 + p VERIFIED")
Tform = n**3 - n**2 + n*(1 - A)*Fr(1,2) + p*(2*p*p + 2*p + 1 - A)*Fr(1,2)
print("T formula difference terms:", len((T - Tform).t))
# Hn: paw quartic at p=-1,q=r=0 equals (lam+n)*(lam^3 - n lam^2 - (2n^2-n-1) lam + n^2 - n)
sub = (None, Fr(-1), Fr(0), None, None, None)
quartH = quart.subs(sub)
cub = lam**3 - n*lam**2 - (2*n*n - n - 1)*lam + n*n - n
assert (quartH - (lam + n)*cub).is_zero()
print("Hn: paw quartic = (lam+n)(source cubic) VERIFIED")
