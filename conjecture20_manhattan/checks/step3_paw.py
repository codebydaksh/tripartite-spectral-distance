#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""PRODUCTION verifier, Manhattan case, family B: G = paw(x,y,z,w) u tK1 on 3n vertices.
rev7 (fixes referee finding V1): no arguments and no overrides are accepted; the coverage is fixed
(N0 = 200, enumeration 3 <= n < 200, full enumeration 3 <= n <= 8); every coverage count is asserted
against an independent closed form; the first failing check aborts with exit 1.
Mutation tests (step3_crosscheck.py) patch TEMPORARY COPIES only; production has no test mode."""
import sys, os
if not __debug__: sys.exit("refusing to run under python -O")
if len(sys.argv) > 1: sys.exit("REFUSED: step3_paw.py takes no arguments (coverage is fixed)")
_bad = [k for k in os.environ if k.startswith("STEP3_")]
if _bad: sys.exit(f"REFUSED: coverage overrides are not accepted in production: {_bad}")
from fractions import Fraction as Fr
import numpy as np
from exact import MP, charpoly_int
from paw_core import T, KC, RHO, ALPHA, symbolic, engine, sigma_lb, turan_keep, w1_count

N0 = 200          # analytic engine covers n >= N0
NF = 8            # full (all w, all t) enumeration covers 3 <= n <= NF
# expected coverage (asserted; each also re-derived from the closed form w1_count)
EXP_W1_TOTAL, EXP_HN, EXP_SURV, EXP_FULL = 5895545, 197, 19000, 11955
EXP_ENGINE_TERMS = 76
EXP_ENGINE_TOTAL = Fr(106406091487627554731389841529385828363919, 7119140625000000000000000000000000000000)
MARGIN_LB = Fr(8247, 10000)

def need(name, cond):
    print(("PASS " if cond else "FAIL ") + name, flush=True)
    if not cond: sys.exit(1)

# ---------- (i) identities ----------
sy = symbolic(); n_, s_, Q_, P_, c_, D_ = sy["vars"]; A = sy["A"]; Jrest = sy["Jrest"]
a_, b_ = MP.var(0, 4), MP.var(1, 4); nn = MP.var(2, 4); cc = -1*(a_+b_)
x = nn+a_; y = nn+b_; z = nn-1+cc
Qab = (a_*a_+b_*b_+cc*cc)*Fr(1, 2); Pab = a_*b_*cc
need("m = 3n^2 - n - Q + 2c - 1  (w=1, x=n+a, y=n+b, z=n-1+c, a+b+c=0)", ((x*y+z*(x+y+1))-(3*nn*nn-nn-Qab+2*cc-1)).is_zero())
need("R = xyz = n^3 - n^2 - nQ + nc + P - c^2 + Q", (x*y*z-(nn**3-nn*nn-nn*Qab+nn*cc+Pab-cc*cc+Qab)).is_zero())
need("Q = c^2 - ab", (Qab-(cc*cc-a_*b_)).is_zero())
need("G = phi - 6n^3 J has degree 4 in n", max(A) == 4)
A4 = MP({(0,)+k: v for k, v in A[4].items()}, 6)
need("n^4 coefficient of G = 16Q - 12D^2 - 12s + 69s^2", (A4-(16*Q_-12*D_*D_-12*s_+69*s_*s_)).is_zero())
need("J = -6n^2 s + Jrest with no n^2 s term in Jrest", all(not (k[0] == 2 and k[1] == 1 and sum(k[2:]) == 0) for k in Jrest.t))
l1, l2, v1 = [MP.var(i, 3) for i in range(3)]; v2 = -1*(l1+l2+v1); th = [l1, l2, v1, v2]
e3 = sum((th[i]*th[j]*th[k] for i in range(4) for j in range(i+1, 4) for k in range(j+1, 4)), MP.const(0, 3))
SS = l1+l2; DD = v1-v2
need("8R = S((l1-l2)^2 - D^2) with 2R = e3", (4*e3-SS*((l1-l2)**2-DD*DD)).is_zero())
need("4 e4 = l1 l2 (S^2 - D^2)", (4*l1*l2*v1*v2-l1*l2*(SS*SS-DD*DD)).is_zero())
for (xx, yy, zz, ww) in [(3, 4, 2, 1), (5, 5, 4, 1), (2, 7, 3, 3), (6, 4, 5, 2)]:
    cp = charpoly_int([[0, yy, zz, 0], [xx, 0, zz, 0], [xx, yy, 0, ww], [0, 0, zz, 0]])[::-1]
    need(f"paw quotient charpoly {(xx,yy,zz,ww)} = t^4 - m t^2 - 2xyz t + xyzw",
         [Fr(c) for c in cp] == [1, 0, -(xx*yy+zz*(xx+yy+ww)), -2*xx*yy*zz, xx*yy*zz*ww])

# ---------- (ii) analytic inequalities ----------
need("t>=1 (any K4-free G): sigma >= 4/3 > 11/9 >= T(n)", Fr(4, 3) > Fr(11, 9) == T(3))
Tn = T(4); val = Tn*(2*4-Tn)/(2*4-3*Tn)
need(f"w>=2 impossible for n>=4: T(2n-T)/(2n-3T) = {val} < 2 at n=4 (decreasing in n)", val < 2 and val == Fr(287, 162))
need("KC^2 >= 4/3 and RHO^2 >= 4/27", KC*KC >= Fr(4, 3) and RHO*RHO >= Fr(4, 27))
tot, ledger, why = engine(N0, A, Jrest)
need(f"engine: {len(ledger)} bounded terms (expected {EXP_ENGINE_TERMS})", why is None and len(ledger) == EXP_ENGINE_TERMS)
need("engine: every term has non-positive n-exponent after maximisation over 1 <= Q <= 0.7n", all(r[3] <= 0 for r in ledger))
need(f"engine total equals the audited exact rational ({float(EXP_ENGINE_TOTAL):.12f})", tot == EXP_ENGINE_TOTAL)
need(f"w=1,t=0, n>={N0}: RHS/Q <= {float(tot):.6f} < 16  => Q < 1 => Q = 0 => G = H_n", tot < 16)

# ---------- (iii) exact enumeration, w = 1, t = 0, 3 <= n < N0 ----------
need("int64 safety: 48*m*n^2 and (12n^2-3n-2)^2 < 2^63 for n < 200 (m <= 3n^2)", 144*199**4 < 2**63 and (12*199**2)**2 < 2**63)
tot_cnt = hn_cnt = surv = dens = 0; worst = None
for n in range(3, N0):
    Tn = T(n); N = 3*n
    X, Y = np.meshgrid(np.arange(1, N, dtype=np.int64), np.arange(1, N, dtype=np.int64), indexing='ij')
    Z = N-1-X-Y; msk = (X <= Y) & (Z >= 1); X, Y, Z = X[msk], Y[msk], Z[msk]
    if len(X) != w1_count(n): need(f"coverage n={n}: {len(X)} triples = floor((3n-2)^2/4) = {w1_count(n)}", False)
    tot_cnt += len(X)
    isH = (X == n) & (Y == n) & (Z == n-1)
    if int(isH.sum()) != 1: need(f"exactly one H_n triple at n={n}", False)
    hn_cnt += 1
    M = X*Y + Z*(X+Y+1)
    keep = (48*M*n*n >= (12*n*n-3*n-2)**2) & ~isH
    dens += int((~keep & ~isH).sum())
    for xx, yy, zz in zip(X[keep].tolist(), Y[keep].tolist(), Z[keep].tolist()):
        surv += 1
        lb = sigma_lb(xx, yy, zz, 1, n)
        if worst is None or lb-Tn < worst[0]: worst = (lb-Tn, n, (xx, yy, zz))
        if lb < Tn: need(f"certified sigma >= T(n) for paw({xx},{yy},{zz},1), n={n}: lower bound {float(lb)}", False)
need(f"coverage w=1,t=0: n = 3..{N0-1}, {tot_cnt} triples (expected {EXP_W1_TOTAL}; = sum floor((3n-2)^2/4))",
     tot_cnt == EXP_W1_TOTAL == sum(w1_count(k) for k in range(3, N0)))
need(f"coverage: {hn_cnt} H_n triples (one per n), {tot_cnt-hn_cnt} non-H_n competitors (expected {EXP_W1_TOTAL-EXP_HN})",
     hn_cnt == EXP_HN and tot_cnt-hn_cnt == EXP_W1_TOTAL-EXP_HN)
need(f"coverage: {dens} rejected by the exact density test (sigma > T), {surv} root-certified (expected {EXP_SURV}); sum = non-H_n total",
     surv == EXP_SURV and dens+surv == tot_cnt-hn_cnt)
need(f"all {surv} root-certified competitors have sigma >= T(n); smallest certified lower-bound margin {float(worst[0]):.6f} > 0.8247 "
     f"(at n={worst[1]}, paw{worst[2]+(1,)}; a certified lower bound among root-certified cases, not an exact value)", worst[0] > MARGIN_LB)

# ---------- (iv) full enumeration (all w >= 1, t >= 0), 3 <= n <= NF; covers the n = 3, w >= 2 case ----------
full = fsurv = 0; fworst = None
for n in range(3, NF+1):
    Tn = T(n); N = 3*n
    for xx in range(1, N):
        for yy in range(xx, N):
            for zz in range(1, N):
                for ww in range(1, N):
                    if xx+yy+zz+ww > N: break
                    if (xx, yy, zz, ww) == (n, n, n-1, 1): continue
                    full += 1
                    if not turan_keep(xx*yy+zz*(xx+yy+ww), n): continue
                    fsurv += 1
                    lb = sigma_lb(xx, yy, zz, ww, n)
                    if fworst is None or lb-Tn < fworst[0]: fworst = (lb-Tn, n, (xx, yy, zz, ww, N-xx-yy-zz-ww))
                    if lb < Tn: need(f"certified sigma >= T(n) for paw{(xx,yy,zz,ww)} u tK1, n={n}", False)
need(f"full enumeration n=3..{NF}: {full} non-H_n paw blow-ups (expected {EXP_FULL}), {fsurv} root-certified, all sigma >= T(n); "
     f"smallest certified margin {float(fworst[0]):.6f}", full == EXP_FULL and fworst[0] > MARGIN_LB)
print(f"COVERAGE COMPLETE: paw family; analytic n>=200; enumerated w=1,t=0 n=3..199 ({EXP_W1_TOTAL} triples incl. {EXP_HN} H_n; "
      f"{EXP_SURV} root-certified); all w,t n=3..8 ({EXP_FULL} non-H_n)")
print("ALL PAW CHECKS PASS"); sys.exit(0)
