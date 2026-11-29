#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""rev7 tests for exact.eigen_intervals (referee finding V3): repeated roots, exact rational roots, and roots of
DIFFERENT square-free factors closer together than the requested width. Fail-closed."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import eigen_intervals, pmul
ok=True
def need(name,c):
    global ok; ok&=bool(c); print(("PASS " if c else "FAIL ")+name)
    if not c: sys.exit(1)
def poly(roots):
    p=[Fr(1)]
    for r in roots: p=pmul(p,[-Fr(r),Fr(1)])
    return p
def check(roots, width, name):
    ivs=eigen_intervals(poly(roots), width)
    rs=sorted(roots, reverse=True)
    inside=all((a==b==r) or (a<r<b) for (a,b),r in zip(ivs,rs))
    order=all(ivs[i][0]>=ivs[i+1][1] or ivs[i]==ivs[i+1] for i in range(len(ivs)-1))
    need(f"{name}: {len(roots)} roots, each enclosure contains the right order statistic and order is consistent", inside and order)
a=Fr(1,3); eps=Fr(1,10**20)
check([a,a,a+eps,-2], Fr(1,10**9), "double root 1/3 and simple root 1/3+1e-20 (different Yun factors, gap << width)")
check([a+eps,a,a,a,Fr(-7,5),Fr(-7,5)+eps], Fr(1,10**9), "triple root next to near-coincident simple roots on both factors")
check([Fr(1,2),Fr(1,2),Fr(1,2)+Fr(1,10**30),Fr(1,2)-Fr(1,10**30)], Fr(1,10**6), "exact rational double root flanked at distance 1e-30")
check([0,0,Fr(1,10**25),-Fr(1,10**25),5], Fr(1,10**3), "double root at 0 with symmetric near roots")
check([2,-1,-1,Fr(3,7)], Fr(1,10**12), "paw-like spectrum with repeated -1")
print("ALL ORDERING TESTS PASS"); sys.exit(0)
