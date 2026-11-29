#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact certificates, paw family with pendant class 1 and no isolated vertices, n in [n_lo, n_hi].
(Hardened release version of the audit's paw_t0_exact.py: no `assert`, refuses python -O, per-n records + hashes.)

Members: x=n+p, y=n+q, z=n+r, p+q+r=-1, x,y,z>=1; q(l)=l^4-m l^2-2T l+T, m=xy+xz+yz+x, T=xyz.
Necessary condition for sigma<3/5:  m > (3/4)(2n-c)^2, c=7746/10000 >= sqrt(3/5)   (Lemma 4).
Box: (p-1)^2+q^2+r^2 = 2(3n^2-n-m)+2 < 2(3n^2-n-thr)+2 =: bound  (identity m = 3n^2-n+(1-A)/2+p).
Certificate for each member != H_n:  r_hi = 1/2 - eta1, eta1=(4m-1)/(16(2T+m));  0<r_hi<1/2, q(r_hi)<0  => rho2<r_hi;
L = (2m+6n^2-2n r_hi-3/5)/(6n) > r_hi and q(L) > 0  => rho1 < L;  hence sigma > 3/5 (strict).
Output: per-n CSV line  n, box_points, survivors_excl_Hn, certified, sha256(sorted (p,q) list of certified members)."""
import sys, math, hashlib
from fractions import Fraction as Fr
from ic_common import need
C_HI = Fr(7746, 10000); need(C_HI * C_HI >= Fr(3, 5), "c >= sqrt(3/5)")
KAP = Fr(3, 5)
def qv(m, T, l):
    l2 = l*l; return l2*l2 - m*l2 - 2*T*l + T
def certify(n, p, q):
    r = -1 - p - q; x, y, z = n+p, n+q, n+r
    m = x*y + x*z + y*z + x; T = x*y*z
    r_hi = Fr(1, 2) - Fr(4*m - 1, 16*(2*T + m))
    if not (0 < r_hi < Fr(1, 2) and qv(m, T, r_hi) < 0): return False
    L = (2*m + 6*n*n - 2*n*r_hi - KAP) / (6*n)
    return L > r_hi and qv(m, T, L) > 0
def run_n(n):
    thr = Fr(3, 4) * (2*n - C_HI)**2
    bound = 2*(3*n*n - n - thr) + 2
    R = math.isqrt(math.floor(bound)) + 2
    need(R*R > bound, "box radius")
    box = 0; members = []; seen_hn = False
    for p in range(1 - R, 2 + R):
        for q in range(-R, R + 1):
            r = -1 - p - q
            if min(n+p, n+q, n+r) < 1: continue
            box += 1
            x, y, z = n+p, n+q, n+r; m = x*y + x*z + y*z + x
            if not m > thr: continue
            need((p-1)**2 + q*q + r*r < bound, "survivor outside box identity")
            if (p, q, r) == (-1, 0, 0): seen_hn = True; continue
            members.append((p, q))
    need(seen_hn, f"H_n not found at n={n}")
    cert = sum(1 for (p, q) in members if certify(n, p, q))
    h = hashlib.sha256(";".join(f"{p},{q}" for p, q in sorted(members)).encode()).hexdigest()
    return box, len(members), cert, h
if __name__ == "__main__":
    lo, hi, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    tot = 0
    with open(out, "w") as f:
        f.write("n,box_points,survivors_excl_Hn,certified,sha256_members\n")
        for n in range(lo, hi + 1):
            box, s, c, h = run_n(n)
            need(c == s, f"n={n}: {s - c} members NOT certified")
            f.write(f"{n},{box},{s},{c},{h}\n"); tot += s
    print(f"PAW CERTIFICATES PASSED n={lo}..{hi}: {tot} members certified sigma > 3/5 (H_n excluded)")
