#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact checks of the paw-family closed form, and expansion of the sextic around S = 2n (w = 1)."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import MP
ok=True
def chk(name,expr):
    global ok; z=expr.is_zero(); ok&=z; print(("PASS " if z else "FAIL ")+name)
# --- generic symmetric-function check: roots l1,l2,v1,v2 with l1+l2+v1+v2=0 ---
NV=4; l1,l2,v1=[MP.var(i,NV) for i in range(3)]; v2=-1*(l1+l2+v1)
th=[l1,l2,v1,v2]
e2=sum((th[i]*th[j] for i in range(4) for j in range(i+1,4)),MP.const(0,NV))
e3=sum((th[i]*th[j]*th[k] for i in range(4) for j in range(i+1,4) for k in range(j+1,4)),MP.const(0,NV))
e4=l1*l2*v1*v2
M=-1*e2; R=e3*MP.const(Fr(1,2),NV); Rw=e4          # q(t)=t^4 - M t^2 - 2R t + Rw
S=l1+l2
chk("S*(l1-l2)^2 = S(2M - S^2) + 4R", S*(l1-l2)**2 - (S*(2*M-S*S)+4*R))
chk("S*(v1-v2)^2 = S(2M - S^2) - 4R", S*(v1-v2)**2 - (S*(2*M-S*S)-4*R))
chk("phi(S) = S^2(S^2-M)^2 - 4 Rw S^2 - 4R^2 = 0 at S=l1+l2", S*S*(S*S-M)**2 - 4*Rw*S*S - 4*R*R)
print("ALL PASS" if ok else "FAILURE")
# --- paw(x,y,z,w) quartic coefficients from the quotient matrix: check M,R,Rw ---
from exact import charpoly_int
for (x,y,z,w) in [(3,4,2,1),(5,5,4,1),(2,7,3,3),(6,4,5,2)]:
    B=[[0,y,z,0],[x,0,z,0],[x,y,0,w],[0,0,z,0]]   # quotient (row i: neighbours counted with class sizes)
    cp=charpoly_int(B)
    exp=[1,0,-(x*y+z*(x+y+w)),-2*x*y*z, x*y*z*w]
    good=[Fr(c) for c in cp][::-1]==[Fr(c) for c in exp]; ok&=good
    print(("PASS " if good else "FAIL ")+f"paw quotient charpoly {(x,y,z,w)}: t^4 - m t^2 - 2xyz t + xyzw")
sys.exit(0 if ok else 1)
