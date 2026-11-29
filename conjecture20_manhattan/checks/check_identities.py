#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact symbolic checks (multivariate polynomials over Q) of the tripartite identities used in Step 3."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from exact import MP
NV=5; n,d1,d2,u,lam=[MP.var(i,NV) for i in range(NV)]
d3=-1*d1-d2; a,b,c=n+d1,n+d2,n+d3
m=a*b+b*c+c*a; abc=a*b*c
Q=(d1*d1+d2*d2+d3*d3)*MP.const(__import__('fractions').Fraction(1,2),NV); P=d1*d2*d3
ok=True
def chk(name,expr):
    global ok; z=expr.is_zero(); ok&=z; print(("PASS " if z else "FAIL ")+name)
chk("m = 3n^2 - Q", m-(3*n*n-Q))
chk("abc = n^3 - nQ + P", abc-(n**3-n*Q+P))
t=MP.var(4,NV)  # reuse slot as t
chk("(t-d1)(t-d2)(t-d3) = t^3 - Q t - P", (t-d1)*(t-d2)*(t-d3)-(t**3-Q*t-P))
L=2*n-u
f_u=L**3-m*L-2*abc
chk("f(2n-u) = -9n^2u+6nu^2-u^3+4nQ-Qu-2P", f_u-(-9*n*n*u+6*n*u*u-u**3+4*n*Q-Q*u-2*P))
# D^2 = lam^2 - 8abc/lam and 2abc = lam^3 - m lam on the curve  =>  D^2 = 4m - 3 lam^2  (check lam*(D^2) identity)
lamv=MP.var(4,NV)
chk("lam*(lam^2 - 4(lam^2-m)) = lam*(4m-3lam^2)", lamv*(lamv*lamv-4*(lamv*lamv-m))-lamv*(4*m-3*lamv*lamv))
Dsq=4*m-3*L*L
chk("(I) 4Q = 12nu - 3u^2 - D^2", 4*Q-(12*n*u-3*u*u-Dsq))
II=n*(3*Dsq-3*u*u-4*Q)+8*P-Dsq*u+u**3
chk("(II) n(3D^2-3u^2-4Q)+8P-D^2u+u^3 = -4 f(2n-u)", II+4*f_u)
print("ALL IDENTITIES PASS" if ok else "IDENTITY FAILURE"); sys.exit(0 if ok else 1)
