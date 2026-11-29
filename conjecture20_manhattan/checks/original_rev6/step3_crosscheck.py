#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Convention cross-check (floating point, not proof): plug actual eigenvalues of real paw blow-ups and
tripartite graphs into the identities J=0, G=0 (paw) and (I),(II) (tripartite). Residuals must be ~0
relative to the size of the terms. Also mutation tests: weakened constants must make the exact checks FAIL."""
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import numpy as np, random, subprocess, sys
from fractions import Fraction as Fr
from exact import MP
random.seed(1)
NV=6; n_,s_,Q_,P_,c_,D_=[MP.var(i,NV) for i in range(NV)]
M=3*n_*n_-n_-Q_+2*c_-1; R=n_**3-n_*n_-n_*Q_+n_*c_+P_-c_*c_+Q_; S=2*n_-s_
phi=S*S*(S*S-M)**2-4*R*S*S-4*R*R; J=S*D_*D_-S*(2*M-S*S)+4*R; G=phi-6*n_**3*J
def ev(P_,vals): return float(sum(float(v)*np.prod([float(x)**e for x,e in zip(vals,k)]) for k,v in P_.t.items()))
def scale(P_,vals): return float(sum(abs(float(v))*np.prod([abs(float(x))**e for x,e in zip(vals,k)]) for k,v in P_.t.items()))
worst=0
for _ in range(300):
    n=random.randint(3,400); a=random.randint(-3,3); b=random.randint(-3,3); c=-a-b
    x,y,z=n+a,n+b,n-1+c
    if min(x,y,z)<1: continue
    B=np.array([[0,y,z,0],[x,0,z,0],[x,y,0,1],[0,0,z,0]],float); e=np.sort(np.linalg.eigvals(B).real)[::-1]
    s=2*n-(e[0]+e[1]); D=e[2]-e[3]; Q=(a*a+b*b+c*c)/2; P=a*b*c
    vals=(n,s,Q,P,c,D)
    for nm,PP in (("J",J),("G",G)):
        r=abs(ev(PP,vals))/scale(PP,vals); worst=max(worst,r)
print("paw: max relative residual of J, G over 300 random configs = %.2e"%worst)
# tripartite (I),(II)
worst=0
for _ in range(300):
    n=random.randint(3,400); d1=random.randint(-4,4); d2=random.randint(-4,4); d3=-d1-d2
    a,b,c=n+d1,n+d2,n+d3
    if min(a,b,c)<1: continue
    m=a*b+b*c+c*a; r=np.sort(np.roots([1,0,-m,-2*a*b*c]).real)[::-1]
    u=2*n-r[0]; D=r[1]-r[2]; Q=(d1*d1+d2*d2+d3*d3)/2; P=d1*d2*d3
    I=4*Q-(12*n*u-3*u*u-D*D); II=4*Q-(3*D*D-3*u*u+(8*P-D*D*u+u**3)/n)
    worst=max(worst,abs(I)/(12*n*abs(u)+4*Q+1),abs(II)/(3*D*D+4*Q+abs(8*P)/n+1))
print("tripartite: max relative residual of (I),(II) = %.2e"%worst)
# mutation tests: each mutant must FAIL on the specific check it targets (run beside exact.py)
import os
src=open('step3_paw.py').read()
muts=[("KC below sqrt(4/3)","KC=Fr(11548,10000)","KC=Fr(11540,10000)","FAIL KC^2"),
      ("RHO below 2/sqrt(27)","RHO=Fr(3850,10000)","RHO=Fr(3840,10000)","FAIL KC^2"),
      ("alpha too small","alpha = Fr(7,10)","alpha = Fr(1,2)","FAIL w=1,t=0, n>="),
      ("engine target 14 instead of 16","tot is not None and tot < 16","tot is not None and tot < 14","FAIL w=1,t=0, n>="),
      ("wrong n^4 coefficient","16*Q_-12*D_*D_-12*s_+69*s_*s_","15*Q_-12*D_*D_-12*s_+69*s_*s_","FAIL n^4 coefficient"),
      ("w>=2 bound at n=3 instead of 4","n=4; Tn=T(n); val=","n=3; Tn=T(n); val=","FAIL w>=2"),
      ("bounds lowered by 9/10 in enumeration (min true margin 0.82)","lb=sigma_lb(X,Y,Z,1,n)","lb=sigma_lb(X,Y,Z,1,n)-Fr(9,10)","FAIL enumeration w=1,t=0")]
allok=True
for name,o,nw,expect in muts:
    assert src.count(o)==1, name
    open('_mutant.py','w').write(src.replace(o,nw))
    env=dict(os.environ, STEP3_ENUM_NMAX='12')
    out=subprocess.run([sys.executable,'_mutant.py','200','3'],capture_output=True,text=True,timeout=3000,env=env)
    hit = any(l.startswith(expect) for l in out.stdout.splitlines()) and out.returncode!=0 and "Traceback" not in out.stderr
    allok &= hit
    print(f"mutation [{name}]: {'REJECTED at the targeted check (good)' if hit else 'NOT REJECTED AS EXPECTED'}")
os.remove('_mutant.py')
# baseline with the same harness settings must pass
out=subprocess.run([sys.executable,'step3_paw.py','200','3'],capture_output=True,text=True,timeout=3000,env=dict(os.environ,STEP3_ENUM_NMAX='12'))
base = out.returncode==0 and "ALL PAW CHECKS PASS" in out.stdout
print("baseline (same harness settings) passes:", base); allok&=base
print("CROSS-CHECKS OK" if allok else "CROSS-CHECK PROBLEM"); sys.exit(0 if allok else 1)
