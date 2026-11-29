#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""QA for the Manhattan checks (rev7). Not a proof.
(A) DIAGNOSTIC (floating point, not proof): plug computed eigenvalues of real graphs into the identities J=0, G=0
    (paw) and (I),(II) (tripartite); relative residuals must be < 1e-6 (enforced; referee finding V4).
(B) MUTATION / NEGATIVE CONTROLS: every mutant runs in a temporary copy of this folder and must exit nonzero AT THE
    TARGETED CHECK (or be refused), including the two rev6 fail-open defects found by the referee (V1, V2)."""
import sys, os, random, shutil, subprocess, tempfile
if not __debug__: sys.exit("refusing to run under python -O")
if len(sys.argv) > 1: sys.exit("REFUSED: no arguments")
import numpy as np
from exact import MP
HERE = os.path.dirname(os.path.abspath(__file__))
random.seed(1); allok = True
def report(name, good):
    global allok; allok &= good; print(("PASS " if good else "FAIL ") + name, flush=True)
# ---- (A) diagnostics ----
NV=6; n_,s_,Q_,P_,c_,D_=[MP.var(i,NV) for i in range(NV)]
M=3*n_*n_-n_-Q_+2*c_-1; R=n_**3-n_*n_-n_*Q_+n_*c_+P_-c_*c_+Q_; S=2*n_-s_
phi=S*S*(S*S-M)**2-4*R*S*S-4*R*R; J=S*D_*D_-S*(2*M-S*S)+4*R; G=phi-6*n_**3*J
def ev(P,v): return float(sum(float(c)*np.prod([float(x)**e for x,e in zip(v,k)]) for k,c in P.t.items()))
def sc(P,v): return float(sum(abs(float(c))*np.prod([abs(float(x))**e for x,e in zip(v,k)]) for k,c in P.t.items()))
w1=0
for _ in range(300):
    n=random.randint(3,400); a=random.randint(-3,3); b=random.randint(-3,3); c=-a-b
    x,y,z=n+a,n+b,n-1+c
    if min(x,y,z)<1: continue
    e=np.sort(np.linalg.eigvals(np.array([[0,y,z,0],[x,0,z,0],[x,y,0,1],[0,0,z,0]],float)).real)[::-1]
    v=(n,2*n-(e[0]+e[1]),(a*a+b*b+c*c)/2,a*b*c,c,e[2]-e[3])
    w1=max(w1,abs(ev(J,v))/sc(J,v),abs(ev(G,v))/sc(G,v))
report(f"DIAGNOSTIC (float, not proof): paw identities J, G on 300 random real spectra, max relative residual {w1:.1e} < 1e-6", w1 < 1e-6)
w2=0
for _ in range(300):
    n=random.randint(3,400); d1=random.randint(-4,4); d2=random.randint(-4,4); d3=-d1-d2
    a,b,c=n+d1,n+d2,n+d3
    if min(a,b,c)<1: continue
    m=a*b+b*c+c*a; r=np.sort(np.roots([1,0,-m,-2*a*b*c]).real)[::-1]
    u=2*n-r[0]; D=r[1]-r[2]; Q=(d1*d1+d2*d2+d3*d3)/2; P=d1*d2*d3
    w2=max(w2,abs(4*Q-(12*n*u-3*u*u-D*D))/(12*n*abs(u)+4*Q+1),abs(4*Q-(3*D*D-3*u*u+(8*P-D*D*u+u**3)/n))/(3*D*D+4*Q+abs(8*P)/n+1))
report(f"DIAGNOSTIC (float, not proof): tripartite identities (I),(II), max relative residual {w2:.1e} < 1e-6", w2 < 1e-6)
# ---- (B) mutants and negative controls ----
def run_mutant(script, edits, expect, env_extra=None, args=()):
    with tempfile.TemporaryDirectory() as d:
        for f in os.listdir(HERE):
            if f.endswith(".py"): shutil.copyfile(os.path.join(HERE,f), os.path.join(d,f))
        for fname, old, new in edits:
            p=os.path.join(d,fname); s=open(p).read()
            if s.count(old)!=1: return False, f"mutation anchor not unique in {fname}: {old[:40]}"
            open(p,"w").write(s.replace(old,new))
        env=dict(os.environ); env.update(env_extra or {})
        out=subprocess.run([sys.executable,script,*args],cwd=d,capture_output=True,text=True,timeout=3000,env=env)
        txt=out.stdout+out.stderr
        hit = out.returncode!=0 and expect in txt and "Traceback" not in txt and "ALL PAW CHECKS PASS" not in txt and "N=2 CHECK PASS" not in txt
        return hit, f"rc={out.returncode}"
P="step3_paw.py"; N2="step3_n2.py"
tests=[
 ("V1 control: coverage override env STEP3_ENUM_NMAX=12 is refused", P, [], "REFUSED: coverage overrides", {"STEP3_ENUM_NMAX":"12"}, ()),
 ("V1 control: arguments '200 3' are refused", P, [], "REFUSED: step3_paw.py takes no arguments", None, ("200","3")),
 ("V1 control: enumeration silently shortened to n<12 in the source -> coverage assertion fails", P, [(P,"for n in range(3, N0):","for n in range(3, 12):")], "FAIL coverage w=1,t=0", None, ()),
 ("V1 control: full enumeration shortened to n<=3 -> coverage assertion fails", P, [(P,"for n in range(3, NF+1):","for n in range(3, 4):")], "FAIL full enumeration", None, ()),
 ("KC below sqrt(4/3)", P, [("paw_core.py","KC = Fr(11548, 10000)","KC = Fr(11540, 10000)")], "FAIL KC^2", None, ()),
 ("RHO below 2/sqrt(27)", P, [("paw_core.py","RHO = Fr(3850, 10000)","RHO = Fr(3840, 10000)")], "FAIL KC^2", None, ()),
 ("alpha too small", P, [("paw_core.py","ALPHA = Fr(7, 10)","ALPHA = Fr(1, 2)")], "FAIL engine:", None, ()),
 ("engine target 14 instead of 16", P, [(P,"tot < 16)","tot < 14)")], "FAIL w=1,t=0, n>=", None, ()),
 ("engine logic changed (12D^2 term dropped) -> total no longer the audited rational", P, [("paw_core.py",'terms.append(("12D^2", None, 12*t0*t0, 0, 0))',"pass")], "FAIL engine:", None, ()),
 ("wrong n^4 coefficient", P, [(P,"16*Q_-12*D_*D_-12*s_+69*s_*s_","15*Q_-12*D_*D_-12*s_+69*s_*s_")], "FAIL n^4 coefficient", None, ()),
 ("w>=2 bound evaluated at n=3", P, [(P,"Tn = T(4); val = Tn*(2*4-Tn)/(2*4-3*Tn)","Tn = T(3); val = Tn*(2*3-Tn)/(2*3-3*Tn)")], "FAIL w>=2", None, ()),
 ("certified bounds lowered by 9/10 (true min margin 0.8247)", "step3_paw.py", [("paw_core.py","return sum(dist(iv, t) for iv, t in zip(ivs, [2*n, 0, -n, -n]))","return sum(dist(iv, t) for iv, t in zip(ivs, [2*n, 0, -n, -n])) - Fr(9, 10)")], "FAIL certified sigma >= T(n)", None, ()),
 ("V2 control: n=2 with H2 replaced by K_{2,2,2} (referee mutant)", N2, [(N2,'need("H_2 = K1 v','H2 = K\nneed("H_2 = K1 v')], "FAIL", None, ()),
 ("V2 control: n=2 with truncated atlas", N2, [(N2,"if G.number_of_nodes() == 6]","if G.number_of_nodes() == 6][:-1]")], "FAIL atlas", None, ()),
 ("V2 control: n=2 with non-positive certified gap", N2, [(N2,"gap = min(r[0] for r in others) - h[1]","gap = min(r[0] for r in others) - h[1] - 1")], "FAIL H_2 strictly nearest", None, ()),
 ("V2 control: n=2 with arguments is refused", N2, [], "REFUSED", None, ("x",)),
]
for name, script, edits, expect, env, args in tests:
    hit, info = run_mutant(script, edits, expect, env, args)
    report(f"mutation/control [{name}]: {'rejected at the targeted check' if hit else 'NOT REJECTED AS EXPECTED'} ({info})", hit)
print("CROSS-CHECKS OK" if allok else "CROSS-CHECK PROBLEM"); sys.exit(0 if allok else 1)
