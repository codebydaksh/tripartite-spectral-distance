#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact checks of formulas that appear in the text of Conjecture20_Manhattan.tex."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import MP
ok=True
def need(nm,c):
    global ok; ok&=bool(c); print(("PASS " if c else "FAIL ")+nm)
NV=6; n,s,Q,P,c,D=[MP.var(i,NV) for i in range(NV)]
M=3*n*n-n-Q+2*c-1; R=n**3-n*n-n*Q+n*c+P-c*c+Q; S=2*n-s
J=S*D*D-S*(2*M-S*S)+4*R
rhs=(2*n-s)*D*D+6*n*s*s-2*n*s+4*n-4*n*c-2*Q*s-2*s+4*c*s-s**3+4*P-4*c*c+4*Q
need("eq (J): J=0  <=>  6n^2 s = (2n-s)D^2+6ns^2-2ns+4n-4nc-2Qs-2s+4cs-s^3+4P-4c^2+4Q", (J-(rhs-6*n*n*s)).is_zero())
nn,t=MP.var(0,2),MP.var(1,2)
q=t**4-(3*nn*nn-nn-1)*t*t-2*nn*nn*(nn-1)*t+nn*nn*(nn-1)
cc=t**3-nn*t*t-(2*nn*nn-nn-1)*t+nn*nn-nn
need("q(t) = (t+n) c(t) for H_n", (q-(t+nn)*cc).is_zero())
val=lambda P_,nv,tv: P_.value((Fr(nv),Fr(tv)))
need("c(-n) = -2n and c(0) = n^2-n and c(1/2) = 5/8-3n/4 (n=3..50)", all(val(cc,k,-k)==-2*k and val(cc,k,0)==k*k-k and val(cc,k,Fr(1,2))==Fr(5,8)-Fr(3*k,4) for k in range(3,51)))
need("n^3 c(2n-1/2-1/(3n)) = -n^4/4+17n^3/24-n^2/36-n/6-1/27 (n=3..50, degree-4 identity => holds identically)",
     all(k**3*val(cc,k,2*k-Fr(1,2)-Fr(1,3*k)) == -Fr(k**4,4)+Fr(17*k**3,24)-Fr(k*k,36)-Fr(k,6)-Fr(1,27) for k in range(3,51)))
# negativity for n>=3: substitute n=3+j, all coefficients negative
from math import comb
co={4:Fr(-1,4),3:Fr(17,24),2:Fr(-1,36),1:Fr(-1,6),0:Fr(-1,27)}
sh=[sum(v*comb(p,j)*3**(p-j) for p,v in co.items() if p>=j) for j in range(5)]
need(f"-n^4/4+17n^3/24-n^2/36-n/6-1/27 at n=3+j has coefficients {[str(x) for x in sh]} all < 0", all(x<0 for x in sh))
# (Q <= 0.7n for n >= 200 is checked exactly inside step3_paw.py's engine.)

# ---- rev7 additions (Revision 2 of the manuscript) ----
need("c(2n-1/2) = (14n-5)/8 for n=3..60 (cubic in n, so identically) and > 0", all(val(cc,k,2*k-Fr(1,2))==Fr(14*k-5,8)>0 for k in range(3,61)))
NV5=5; n5,d1,d2,u5,D5=[MP.var(i,NV5) for i in range(NV5)]
d3=-1*(d1+d2); a5,b5,c5=n5+d1,n5+d2,n5+d3; m5=a5*b5+b5*c5+c5*a5; abc=a5*b5*c5
Q5=(d1*d1+d2*d2+d3*d3)*Fr(1,2); P5=d1*d2*d3; L5=2*n5-u5; f5=L5**3-m5*L5-2*abc
need("(II) factorisation: n(3D^2-3u^2-4Q)+8P-D^2u+u^3+4f(2n-u) = (3n-u)(D^2+4Q-12nu+3u^2), D independent",
     (n5*(3*D5*D5-3*u5*u5-4*Q5)+8*P5-D5*D5*u5+u5**3+4*f5-(3*n5-u5)*(D5*D5+4*Q5-12*n5*u5+3*u5*u5)).is_zero())
NV4=4; l1,l2,v1,X=[MP.var(i,NV4) for i in range(NV4)]; v2=-1*(l1+l2+v1); th=[l1,l2,v1,v2]
e2=sum((th[i]*th[j] for i in range(4) for j in range(i+1,4)),MP.const(0,NV4))
e3=sum((th[i]*th[j]*th[k] for i in range(4) for j in range(i+1,4) for k in range(j+1,4)),MP.const(0,NV4))
Mg=-1*e2; Rg=e3*Fr(1,2); Rwg=l1*l2*v1*v2
need("phi(X) = prod_{r=l2,v1,v2} (X^2-(l1+r)^2)  (Lemma 7(c))",
     (X*X*(X*X-Mg)**2-4*Rwg*X*X-4*Rg*Rg-(X*X-(l1+l2)**2)*(X*X-(l1+v1)**2)*(X*X-(l1+v2)**2)).is_zero())
from exact import charpoly_int, pmul
bow=[[0,1,1,1,1],[1,0,1,0,0],[1,1,0,0,0],[1,0,0,0,1],[1,0,0,1,0]]   # K1 v 2K2
need("charpoly(K1 v 2K2) = (x+1)^2 (x-1)(x^2-x-4)", [Fr(c) for c in charpoly_int(bow)]==[Fr(c) for c in pmul(pmul(pmul([1,1],[1,1]),[-1,1]),[-4,-1,1])])
pawA=[[0,1,1,0],[1,0,1,0],[1,1,0,1],[0,0,1,0]]
need("paw adjacency: det = +1 (constant term of charpoly) and trace 0", charpoly_int(pawA)[0]==1)
import math
K=Fr(11548,10000); n=200
bnd=(K+ Fr(math.isqrt(int((K*K+Fr(n,2))*10**24))+1,10**12))**2/n
need(f"Q/n <= (K+sqrt(K^2+n/2))^2/n = {float(bnd):.5f} < 0.63 at n=200", bnd < Fr(63,100))
T4=1+Fr(2,12); need("w-bound at n=4 equals 287/162 < 2", T4*(8-T4)/(8-3*T4)==Fr(287,162))
print("ALL PASS" if ok else "FAILURE"); sys.exit(0 if ok else 1)
