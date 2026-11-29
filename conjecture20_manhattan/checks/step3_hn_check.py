#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent exact check (no use of the source's Theorem 6): sigma_1(K_{n,n,n}, H_n) < 1 + 2/(3n), n = 3..199,
from exact root intervals of the paw quartic of H_n = paw(n,n,n-1,1) (upper bound of sigma)."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import eigen_intervals
W=Fr(1,10**15); ok=True; worst=None
for n in range(3,200):
    x=y=n; z=n-1; m=x*y+z*(x+y+1); R=x*y*z
    ivs=eigen_intervals([R,-2*R,-m,0,1],W)
    ub=sum(max(abs(iv[0]-t),abs(iv[1]-t)) for iv,t in zip(ivs,[2*n,0,-n,-n]))
    T=1+Fr(2,3*n); ok&= ub<T
    g=T-ub
    if worst is None or g<worst[0]: worst=(g,n)
print(("PASS" if ok else "FAIL")+f" sigma(H_n) < 1+2/(3n) for n=3..199 (exact upper bounds); smallest gap {float(worst[0]):.3e} at n={worst[1]}")
sys.exit(0 if ok else 1)
