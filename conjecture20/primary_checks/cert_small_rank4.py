#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact certification of every survivor from enum_rank4_small (non-K4 rank-4 reduced graphs, 3<=n<=19):
sigma(G) >= 3/5 unless G = H_n.  Rigorous interval lower bound for
sigma = (l1-2n)^2 + sum_{i=2}^{N-2} l_i^2 + (l_{N-1}+n)^2 + (l_N+n)^2  from exact Sturm isolation.
Also an exact spot-check of the K4 lemma (no eigenvalue in (-1,0)) on a sample of K4 survivors."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import sys, random
from fractions import Fraction as Fr
import networkx as nx
from exact import blowup_spectrum, sq_lb, charpoly_int, sturm_seq, count_roots, squarefree, eigen_intervals
G6 = {"paw": "C{", "bull": "Dko", "house": "Dk[", "6v1tri": "EKLW", "prism": "Ek]o", "K4": "C~"}
BM = {}
for nm, g6 in G6.items():
    G = nx.from_graph6_bytes(g6.encode()); nodes = sorted(G.nodes())
    BM[nm] = [[int(G.has_edge(u, v)) for v in nodes] for u in nodes]

def shifted_sq_lb(iv, c):          # lower bound of (t + c)^2 for t in [a,b]
    a, b = iv; a += c; b += c
    return sq_lb((a, b))

def sigma_lb(B, w, n):
    pos, nz, neg = blowup_spectrum(B, w, Fr(1, 10**15))
    N = 3*n
    # full ordered list as intervals: positives (desc), zeros, negatives (desc)
    zeros_total = nz + (N - sum(w))       # isolated vertices add zeros
    ev = pos + [(Fr(0), Fr(0))]*zeros_total + neg
    assert len(ev) == N
    s = shifted_sq_lb(ev[0], -2*n)
    s += sum(sq_lb(iv) for iv in ev[1:N-2])
    s += shifted_sq_lb(ev[N-2], n) + shifted_sq_lb(ev[N-1], n)
    return s

def is_Hn(nm, w, n):
    return nm == "paw" and sum(w) == 3*n and w[3] == 1 and w[0] == n-1 and w[1] == n and w[2] == n

fails = []; certified = 0; hn_seen = set(); minlb = {}
K4 = []
for line in open("rank4_small_survivors.txt"):
    t = line.split(); nm = t[0]; n = int(t[1]); w = [int(x) for x in t[2:]]
    if nm == "K4":
        K4.append((n, w)); continue
    lb = sigma_lb(BM[nm], w, n)
    if is_Hn(nm, w, n):
        hn_seen.add(n); continue
    if lb >= Fr(3, 5):
        certified += 1
        if nm not in minlb or lb < minlb[nm][0]: minlb[nm] = (lb, n, w)
    else:
        fails.append((nm, n, w, float(lb)))
print(f"non-K4 survivors certified sigma>=3/5: {certified}; H_n encountered for n in {sorted(hn_seen)}; failures: {len(fails)}")
for nm, (lb, n, w) in sorted(minlb.items()):
    print(f"   {nm:7s} smallest certified lower bound {float(lb):.6f} at n={n}, w={w}")
if fails:
    print("FAILURES:", fails[:30]); sys.exit(1)
assert sorted(hn_seen) == list(range(3, 20)), "H_n not found among survivors for some n (enumeration bug?)"
# K4 lemma spot check: no eigenvalue of DB in (-1, 0)  => largest negative eigenvalue <= -1 => sigma >= 1
random.seed(20261123)
sample = random.sample(K4, 3000)
for n, w in sample:
    DB = [[w[i]*BM["K4"][i][j] for j in range(4)] for i in range(4)]
    cp = charpoly_int(DB); sf = squarefree(cp); seq = sturm_seq(sf)
    # roots in (-1, 0): count in (-1, 0] minus root at 0 (none: det != 0)
    assert cp[0] != 0
    assert count_roots(seq, Fr(-1), Fr(0)) == 0, (n, w)
    lb = sigma_lb(BM["K4"], w, n); assert lb >= 1, (n, w, float(lb))
print(f"K4 lemma spot-check: {len(sample)} random K4 survivors (of {len(K4)}): no eigenvalue in (-1,0), sigma >= 1 certified")
print("SMALL-n RANK-4 EXACT CERTIFICATE PASSED (3 <= n <= 19)")
