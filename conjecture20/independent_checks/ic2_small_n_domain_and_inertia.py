#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Second-method verification of the small-n rank-4 range (3 <= n <= 19).

(a) DOMAIN SIZE FROM MATHEMATICS: positive integer k-tuples with sum <= 3n number C(3n, k) (stars and bars).
(b) INDEPENDENT ENUMERATION of the survivors of the necessary condition (numpy, different loop structure),
    compared as SETS (no duplicates, no omissions) with a survivor file produced by any other enumerator.
(c) INDEPENDENT CERTIFICATE METHOD: Sylvester inertia instead of Sturm sequences.  For the blow-up
    R(w) the nonzero eigenvalues are those of M = D^{1/2} B D^{1/2}; for every real t,
    M - tI = D^{1/2}(B - t D^{-1})D^{1/2}, so #{eig(M) > t} = pos(B - t D^{-1})  (exact rational LDL^T).
    Each eigenvalue is bracketed in [a,b] with rational a,b certified by inertia counts; sigma is then
    bounded below exactly.  Writes a certificate CSV (one record per case) and its SHA-256."""
import sys, math, hashlib, itertools, csv
from fractions import Fraction as Fr
from ic_common import need
import numpy as np, networkx as nx

G6 = {"K4": "C~", "paw": "C{", "bull": "Dko", "house": "Dk[", "6v1tri": "EKLW", "prism": "Ek]o"}
OMEGA = {"K4": 4, "paw": 3, "bull": 3, "house": 3, "6v1tri": 3, "prism": 3}
C_HI = Fr(7746, 10000); need(C_HI * C_HI >= Fr(3, 5), "c >= sqrt(3/5)")
B = {}
for nm, g in G6.items():
    G = nx.from_graph6_bytes(g.encode()); nodes = sorted(G.nodes())
    B[nm] = np.array([[int(G.has_edge(u, v)) for v in nodes] for u in nodes], dtype=np.int64)

def survivors_numpy(nm, n):
    Bm = B[nm]; k = len(Bm); S = 3*n
    E = [(i, j) for i in range(k) for j in range(i+1, k) if Bm[i, j]]
    # necessary condition, integer form: omega=3: 4e8 m > 3 (2e4 n - 7746)^2 ; omega=4: 3e8 m > 2 (...)^2
    t = 20000*n - 7746
    lhs_mul, rhs = (400000000, 3*t*t) if OMEGA[nm] == 3 else (300000000, 2*t*t)
    out = []
    # enumerate first k-2 coordinates by python loops, last two vectorised
    for head in itertools.product(range(1, S+1), repeat=k-2):
        rem = S - sum(head)
        if rem < 2: continue
        a = np.arange(1, rem); a = a[:, None]; b = np.arange(1, rem)[None, :]
        mask = (a + b) <= rem
        w = list(head) + [a, b]
        m = 0
        for i, j in E:
            m = m + w[i] * w[j]                      # int64: m <= 3*57^2, products < 2^63
        m = np.broadcast_to(m, mask.shape)
        ok = mask & (m * lhs_mul > rhs)
        for x, y in zip(*np.nonzero(ok)):
            out.append(tuple(head) + (int(x) + 1, int(y) + 1))
    return out

# ---------- (a) domain size ----------
k_of = {nm: len(B[nm]) for nm in B}
total = sum(math.comb(3*n, k_of[nm]) for nm in B for n in range(3, 20))
print("domain size from stars-and-bars:", total)
need(total == 259691728, "domain size differs from the enumerator's count 259,691,728")
for nm in B:
    print(f"   {nm:7s} k={k_of[nm]}  sum_n C(3n,k) = {sum(math.comb(3*n, k_of[nm]) for n in range(3,20))}")

# ---------- (b) independent survivor set ----------
ref = {}
for line in open(sys.argv[1]):
    t = line.split(); key = (t[0], int(t[1]), tuple(int(x) for x in t[2:]))
    need(key not in ref, f"duplicate record {key}"); ref[key] = 1
mine = set()
for nm in ["paw", "bull", "house", "6v1tri", "prism"]:
    for n in range(3, 20):
        for w in survivors_numpy(nm, n): mine.add((nm, n, w))
ref_nonK4 = {k for k in ref if k[0] != "K4"}
print("non-K4 survivors: independent =", len(mine), " reference =", len(ref_nonK4))
need(mine == ref_nonK4, "survivor sets differ")
print("SURVIVOR SETS IDENTICAL (no omissions, no extras, no duplicates)")

# ---------- (c) inertia certificates ----------
def inertia(Msym):
    """exact (pos, neg, zero) of a rational symmetric matrix by symmetric elimination with 1x1/2x2 pivots"""
    A = [row[:] for row in Msym]; n = len(A); pos = neg = 0; idx = list(range(n))
    while idx:
        i = next((i for i in idx if A[i][i] != 0), None)
        if i is not None:
            p = A[i][i]; pos += p > 0; neg += p < 0
            rest = [j for j in idx if j != i]
            for r in rest:
                f = A[r][i] / p
                if f:
                    for c in rest: A[r][c] -= f * A[i][c]
            idx = rest; continue
        pair = next(((i, j) for i in idx for j in idx if i < j and A[i][j] != 0), None)
        if pair is None: break           # remaining block is zero
        i, j = pair; pos += 1; neg += 1  # 2x2 block [[0,b],[b,0]] has inertia (1,1)
        b = A[i][j]; rest = [r for r in idx if r not in (i, j)]
        for r in rest:
            ci, cj = A[r][i], A[r][j]     # eliminate via inverse of [[0,b],[b,0]] = [[0,1/b],[1/b,0]]
            for c in rest:
                A[r][c] -= (ci * A[j][c] + cj * A[i][c]) / b
        idx = rest
    return pos, neg, n - pos - neg

def count_gt(Bm, w, t):
    k = len(Bm); Mt = [[Fr(int(Bm[i][j])) - (t / w[i] if i == j else 0) for j in range(k)] for i in range(k)]
    return inertia(Mt)[0]

def eig_brackets(Bm, w):
    k = len(Bm); d = np.sqrt(np.array(w, float))
    mu = np.sort(np.linalg.eigvalsh(d[:, None] * Bm * d[None, :]))[::-1]
    # group (near-)multiple eigenvalues
    groups = []
    for x in mu:
        if groups and abs(groups[-1][0] - x) < 1e-7: groups[-1][1] += 1
        else: groups.append([x, 1])
    out = []; above = 0
    for x, mult in groups:
        delta = Fr(1, 10**6)
        a = Fr(x).limit_denominator(10**9) - delta; b = Fr(x).limit_denominator(10**9) + delta
        if abs(x) < 1e-7: a, b = Fr(-1, 10**6), Fr(1, 10**6)
        need(count_gt(Bm, w, b) == above and count_gt(Bm, w, a) == above + mult, f"bracket failed {w}")
        out += [(a, b, abs(x) < 1e-7)] * mult; above += mult
    need(above == k, "eigenvalue count")
    return out

def sq_lb(a, b):
    return a*a if a >= 0 else (b*b if b <= 0 else Fr(0))

def sigma_lb(Bm, w, n):
    N = 3*n; br = eig_brackets(Bm, w)
    nonzero = [(a, b) for a, b, z in br if not z]
    k = len(Bm); nullity = k - 4                     # rank B = 4 for every rank-4 reduced graph
    need(len(br) - len(nonzero) == nullity, "near-zero eigenvalues are not exactly the nullity of B")
    zeros = N - len(nonzero)
    pos = [iv for iv in nonzero if iv[0] > 0]; neg = [iv for iv in nonzero if iv[1] < 0]
    need(len(pos) + len(neg) == len(nonzero), "sign of a nonzero eigenvalue not certified")
    ev = pos + [(Fr(0), Fr(0))]*zeros + neg   # descending
    need(len(ev) == N, "length")
    s = sq_lb(ev[0][0] - 2*n, ev[0][1] - 2*n) + sum(sq_lb(a, b) for a, b in ev[1:N-2])
    s += sq_lb(ev[N-2][0] + n, ev[N-2][1] + n) + sq_lb(ev[N-1][0] + n, ev[N-1][1] + n)
    return s
# zero eigenvalue claim must itself be certified: #eig > 1e-6 and #eig > -1e-6 differ by #zeros (done in bracket)

rows_out = []; hn = 0
for (nm, n, w) in sorted(mine):
    is_hn = nm == "paw" and sum(w) == 3*n and w == (n-1, n, n, 1)
    lb = sigma_lb(B[nm], list(w), n)
    if is_hn:
        hn += 1; need(lb < Fr(3, 5), "H_n should be below 3/5"); status = "H_n"
    else:
        need(lb >= Fr(3, 5), f"certificate failed for {(nm, n, w)}: {float(lb)}"); status = "sigma>=3/5"
    rows_out.append((nm, n, " ".join(map(str, w)), f"{lb.numerator}/{lb.denominator}", f"{float(lb):.9f}", status))
need(hn == 17, "H_n must occur exactly once for each n = 3..19")
OUT = sys.argv[2] if len(sys.argv) > 2 else "small_n_certificates_inertia.csv"
# note: exact bounds depend on float-proposed thresholds, so digits may differ across platforms; validity does not
with open(OUT, "w", newline="") as f:
    wr = csv.writer(f); wr.writerow(["graph", "n", "weights", "sigma_lower_bound_exact", "sigma_lower_bound_float", "status"])
    wr.writerows(rows_out)
h = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
print(f"inertia certificates: {len(rows_out)} records ({len(rows_out)-hn} certified >= 3/5, {hn} are H_n); sha256 {h}")
print("IC2 PASSED")
