#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Negative controls / mutation tests: the certificates must FAIL when they should."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import random
from fractions import Fraction as Fr
import networkx as nx
import paw_t0_exact as P
from exact import charpoly_int, MP
ok = True
def rep(name, c):
    global ok; ok &= c; print(("PASS " if c else "FAIL ") + name)
# 1. H_n itself must not be certified (sigma(H_n) < 3/5)
rep("paw certificate rejects H_n (n=20,100,1000)", all(not P.certify(n, -1, 0)[0] for n in (20, 100, 1000)))
# 2. raising kappa above the true competitor values must produce failures (limit 1/2 + 2D/3 = 7/6 at D=1? D>=2 -> 11/6)
P.KAP = Fr(19, 10)
fails = sum(1 for (p, q) in [(0, -1), (-2, 1), (0, 0), (-1, 1)] if not P.certify(40, p, q)[0])
rep(f"paw certificate fails for kappa=1.9 on near-H_n members (failed {fails}/4)", fails >= 1)
P.KAP = Fr(3, 5)
# 3. paw quartic matches the exact characteristic polynomial of an explicit blow-up graph
random.seed(1)
for _ in range(5):
    x, y, z = (random.randint(1, 4) for _ in range(3))
    G = nx.Graph(); F = [0]; X = list(range(1, 1+x)); Y = list(range(1+x, 1+x+y)); Z = list(range(1+x+y, 1+x+y+z))
    G.add_nodes_from(range(1+x+y+z))
    for a in X:
        G.add_edge(0, a)
        for b in Y + Z: G.add_edge(a, b)
    for b in Y:
        for c in Z: G.add_edge(b, c)
    nodes = sorted(G.nodes()); A = [[int(G.has_edge(u, v)) for v in nodes] for u in nodes]
    cp = charpoly_int(A); N = len(nodes)
    m = x*y + x*z + y*z + x; T = x*y*z
    expect = [0]*(N-4) + [T, -2*T, -m, 0, 1]
    if cp != [Fr(c) for c in expect]:
        rep(f"paw quartic for (x,y,z)=({x},{y},{z})", False); break
else:
    rep("paw quartic = exact charpoly of explicit blow-ups (5 random cases)", True)
# 4. mutated Pi coefficient is detected
NV = 6; n, p, q, e, k, lam = (MP.var(i, NV) for i in range(NV))
r = -1 - p - q; x, y, z = n + p, n + q, n + r; m = x*y + x*z + y*z + x; T = x*y*z
rho2 = Fr(1, 2) - e; W = 6*n*n + 2*m - 2*n*rho2 - k
lhs = W**3 + 6*n*rho2*W**2 + 36*n*n*(rho2**2 - m)*W + 216*n**3*(rho2**3 - m*rho2 - 2*T)
A = p*p + q*q + r*r; Z = 1 + 2*p - A - k
Pi_mut = (433*e*n**5 + 36*(3*A + 8*e**2 - 12*e - 9*k + 6*p + 3)*n**4
      - 4*(18*A*e - 54*A*p - 27*A + 40*e**3 - 48*e**2 - 36*e*p - 27*k + 108*p**3 + 108*p**2 + 108*p + 27)*n**3
      + 6*Z*(-3*A + 4*e**2 - 4*e - 6*k + 6*p + 6)*n**2 - 6*Z**2*n + Z**3)
rep("mutated Pi (432->433) is rejected by the identity check", not (lhs - Pi_mut).is_zero())
# 5. Lemma 2 index condition: N >= 2k-1 is needed (example where disjointness fails at N = 2k-2)
k_, N_ = 5, 8
rep("Lemma 2: ranges [2,k] and [N-k+2,N-2] overlap when N=2k-2 (so the hypothesis is not vacuous)", N_ - k_ + 2 <= k_)
print("ALL NEGATIVE CONTROLS PASSED" if ok else "A NEGATIVE CONTROL FAILED")
if not ok:
    raise SystemExit(1)
