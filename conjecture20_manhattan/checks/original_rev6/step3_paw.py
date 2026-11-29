#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Manhattan Step 3, family B: G = paw(x,y,z,w) u tK1 on 3n vertices (X-Y-Z triangle classes, W joined to Z).
Exact: (i) identities; (ii) every numeric inequality of the analytic proof (t>=1 all n; w>=2 for n>=4;
w=1,t=0 for n>=N0 via the bounding engine); (iii) exact enumeration for 3<=n<N0 (w=1,t=0) and a full
enumeration (all w,t) for small n as a cross-check."""
import sys, math
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import MP, eigen_intervals
ok = True
def need(name, cond):
    global ok; ok &= bool(cond); print(("PASS " if cond else "FAIL ") + name, flush=True)
T = lambda n: 1 + Fr(2, 3*n)

# ---------- (i) identities ----------
NV=6; n_,s_,Q_,P_,c_,D_=[MP.var(i,NV) for i in range(NV)]
a_,b_=MP.var(0,4),MP.var(1,4); nn=MP.var(2,4); cc=-1*(a_+b_)
x=nn+a_; y=nn+b_; z=nn-1+cc
Qab=(a_*a_+b_*b_+cc*cc)*Fr(1,2); Pab=a_*b_*cc
Mx=x*y+z*(x+y+1); Rx=x*y*z
need("M = 3n^2 - n - Q + 2c - 1  (w=1, x=n+a, y=n+b, z=n-1+c, a+b+c=0)", (Mx-(3*nn*nn-nn-Qab+2*cc-1)).is_zero())
need("R = xyz = n^3 - n^2 - nQ + nc + P - c^2 + Q", (Rx-(nn**3-nn*nn-nn*Qab+nn*cc+Pab-cc*cc+Qab)).is_zero())
need("Q = c^2 - ab", (Qab-(cc*cc-a_*b_)).is_zero())
M=3*n_*n_-n_-Q_+2*c_-1; R=n_**3-n_*n_-n_*Q_+n_*c_+P_-c_*c_+Q_; S=2*n_-s_
phi=S*S*(S*S-M)**2-4*R*S*S-4*R*R          # w = 1
J=S*D_*D_-S*(2*M-S*S)+4*R                  # = 0  (S*D^2 = S(2M-S^2) - 4R, verified in paw_identities.py)
G=phi-6*n_**3*J
A={}
for k,v in G.t.items(): A.setdefault(k[0],{})[k[1:]]=v
need("G has degree 4 in n (n^5, n^6 terms cancel)", max(A)==4)
A4=MP({(0,)+k:v for k,v in A[4].items()},NV)
need("n^4 coefficient of G = 16Q - 12D^2 - 12s + 69s^2", (A4-(16*Q_-12*D_*D_-12*s_+69*s_*s_)).is_zero())
Jrest=J+6*n_*n_*s_                          # J = -6 n^2 s + Jrest
need("J = -6n^2 s + Jrest with no n^2 s term in Jrest", all(not(k[0]==2 and k[1]==1 and sum(k[2:])==0) for k in Jrest.t))
# w-identity:  8R = S((l1-l2)^2 - D^2),  4 R w = l1 l2 (S^2 - D^2)   (generic roots, sum zero)
l1,l2,v1=[MP.var(i,3) for i in range(3)]; v2=-1*(l1+l2+v1); th=[l1,l2,v1,v2]
e3=sum((th[i]*th[j]*th[k] for i in range(4) for j in range(i+1,4) for k in range(j+1,4)),MP.const(0,3))
SS=l1+l2; DD=v1-v2
need("8R = S((l1-l2)^2 - D^2) with 2R = e3", (4*e3-SS*((l1-l2)**2-DD*DD)).is_zero())
need("4 e4 = l1 l2 (S^2 - D^2)", (4*l1*l2*v1*v2-l1*l2*(SS*SS-DD*DD)).is_zero())

# ---------- (ii) analytic inequalities ----------
need("t>=1 (any K4-free G): sigma >= 4/3 > 11/9 >= T(n)", Fr(4,3) > Fr(11,9))
n=4; Tn=T(n); val=Tn*(2*n-Tn)/(2*n-3*Tn)
need(f"w>=2 impossible for n>=4: w = 2*lam2*F < T(2n-T)/(2n-3T) = {float(val):.4f} < 2 at n=4 (decreasing)", val < 2)

KC=Fr(11548,10000); RHO=Fr(3850,10000)       # |c| <= KC sqrt(Q), |P| <= RHO Q^{3/2}
need("KC^2 >= 4/3 and RHO^2 >= 4/27", KC*KC >= Fr(4,3) and RHO*RHO >= Fr(4,27))
def ub_pow(xv, h2):      # rational upper bound of xv^(h2/2), xv rational >= 0
    num = xv**h2 if h2 >= 0 else 1/(xv**(-h2))
    # sqrt upper bound of num
    p,q = num.numerator, num.denominator; S_ = 10**12
    r = math.isqrt(p*S_*S_//q) + 1
    return Fr(r, S_)
def engine(N0):
    """Returns an exact upper bound, valid for every n >= N0, of RHS/Q in
       16Q <= 12D^2 + 12|s| + |A3|/n + |A2|/n^2 + |A1|/n^3 + |A0|/n^4, over 1 <= Q <= alpha n."""
    t0 = T(N0)
    # a priori:  Q <= (KC + sqrt(KC^2 + n/2))^2 <= alpha*n   (decreasing ratio in n; check at N0)
    alpha = Fr(7,10)
    rhs = (KC + ub_pow(KC*KC + Fr(N0,2), 1))**2
    if rhs > alpha*N0: return None, "alpha"
    terms = []   # (coef, n_exp2, q_exp2): coef * n^(n_exp2/2) * Q^(q_exp2/2), all exps in halves
    def add_poly_bound(coeffs, ndiv):
        for k, v in coeffs.items():
            i_s, j_Q, k_P, l_c, m_D = k
            coef = abs(v) * t0**(i_s+m_D) * RHO**k_P * KC**l_c
            q2 = 2*j_Q + 3*k_P + l_c
            terms.append((coef, -2*ndiv, q2))
    for p in (3,2,1,0):
        add_poly_bound(A.get(p,{}), 4-p)
    terms.append((12*t0*t0, 0, 0))                       # 12 D^2
    # 12|s| with 6n^2|s| <= sum |monomials of Jrest| (|s|,D <= t0)
    for k, v in Jrest.t.items():
        e_n, i_s, j_Q, k_P, l_c, m_D = k
        coef = 2*abs(v) * t0**(i_s+m_D) * RHO**k_P * KC**l_c      # 12/6 = 2
        terms.append((coef, 2*(e_n-2), 2*j_Q + 3*k_P + l_c))
    total = Fr(0)
    for coef, n2, q2 in terms:
        e = q2 - 2                       # divide by Q
        if e <= 0:
            nexp2 = n2
            val = coef * (ub_pow(Fr(N0), nexp2) if nexp2 != 0 else 1)
        else:
            nexp2 = n2 + e
            val = coef * ub_pow(alpha, e) * (ub_pow(Fr(N0), nexp2) if nexp2 != 0 else 1)
        if nexp2 > 0: return None, f"term grows in n: {coef} n^{n2/2} Q^{q2/2}"
        total += val
    return total, None
N0 = int(sys.argv[1]) if len(sys.argv) > 1 else 200
tot, why = engine(N0)
need(f"w=1,t=0, n>={N0}: RHS/Q <= {float(tot) if tot else why} < 16  => Q < 1 => Q = 0 => G = H_n", tot is not None and tot < 16)

# ---------- (iii) exact enumeration, 3 <= n < N0, w = 1, t = 0 ----------
W = Fr(1, 10**9)
def dist(iv, t): return max(Fr(0), iv[0]-t, t-iv[1])
def sigma_lb(xx,yy,zz,ww,n):
    m=xx*yy+zz*(xx+yy+ww); R_=xx*yy*zz
    ivs = eigen_intervals([R_*ww, -2*R_, -m, 0, 1], W)        # descending: l1,l2,v1,v2
    mu = [2*n, 0, -n, -n]
    return sum(dist(iv, t) for iv, t in zip(ivs, mu))
import numpy as np
enum_ok=True
worst=None; cnt=surv=0
import os
ENUM_HI=int(os.environ.get('STEP3_ENUM_NMAX', N0))   # harness-only override; default = N0
for n in range(3, ENUM_HI):
    Tn=T(n); N=3*n
    xx,yy=np.meshgrid(np.arange(1,N,dtype=np.int64),np.arange(1,N,dtype=np.int64),indexing='ij')
    zz=N-1-xx-yy; msk=(xx<=yy)&(zz>=1); xx,yy,zz=xx[msk],yy[msk],zz[msk]; cnt+=len(xx)
    mm=xx*yy+zz*(xx+yy+1)
    keep=48*mm*n*n >= (12*n*n-3*n-2)**2          # exact integer form of 4m >= 3(2n-T/2)^2
    for X,Y,Z in zip(xx[keep].tolist(),yy[keep].tolist(),zz[keep].tolist()):
        if (X,Y,Z)==(n,n,n-1): continue
        surv+=1
        lb=sigma_lb(X,Y,Z,1,n)
        if worst is None or lb-Tn < worst[0]: worst=(lb-Tn,n,(X,Y,Z))
        if lb < Tn: print("   VIOLATION?", n,(X,Y,Z), float(lb)); enum_ok=False
need("integer Turan test equals rational test (spot check n=3..40)", all(
     (48*m*k*k >= (12*k*k-3*k-2)**2) == (4*m >= 3*(2*k-T(k)/2)**2) for k in range(3,41) for m in range(3*k*k-3*k, 3*k*k+1)))
need(f"enumeration w=1,t=0, 3<=n<{N0}: {cnt} graphs, {surv} survive the Turan filter, all have sigma > T(n); "
     f"smallest exact margin {float(worst[0]):.4f} at n={worst[1]}, (x,y,z)={worst[2]}", enum_ok)
# full cross-check (all w, all t) for small n, and the n=3 case of w>=2
NF = int(sys.argv[2]) if len(sys.argv) > 2 else 7
worst=None; cnt=0; bad=0
for n in range(3, NF+1):
    Tn=T(n); N=3*n
    for xx in range(1,N):
        for yy in range(xx,N):
            for zz in range(1,N):
                for ww in range(1,N):
                    if xx+yy+zz+ww > N: break
                    if (xx,yy,zz,ww)==(n,n,n-1,1): continue
                    cnt+=1
                    if 4*(xx*yy+zz*(xx+yy+ww)) < 3*(2*n-Tn/2)**2: continue
                    lb=sigma_lb(xx,yy,zz,ww,n)
                    if worst is None or lb-Tn < worst[0]: worst=(lb-Tn,n,(xx,yy,zz,ww,N-xx-yy-zz-ww))
                    if lb < Tn: bad+=1; print("   VIOLATION?", n,(xx,yy,zz,ww), float(lb))
need(f"full enumeration (all w>=1, t>=0), n=3..{NF}: {cnt} paw blow-ups other than H_n have sigma > T(n); "
     f"smallest margin {float(worst[0]):.4f} at n={worst[1]}, (x,y,z,w,t)={worst[2]}", bad==0)
print("ALL PAW CHECKS PASS" if ok and bad==0 else "PAW CHECK FAILURE"); sys.exit(0 if ok and bad==0 else 1)
