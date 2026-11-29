#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent exact re-certification of the local-obstruction table (Section 6.1).
For each capped weight pattern w of a rank-4 reduced graph R, F=R(w) satisfies
L(F) = sum_{j=2..k}(theta_j)_+^2 + sum_{j=2..k-2}(theta_j)_-^2 >= 3/5, certified by exact Sturm isolation."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import itertools
from fractions import Fraction as Fr
import networkx as nx
from exact import blowup_spectrum, pos_sq_lb, neg_sq_lb

def L_lower(B, w):
    pos, nz, neg = blowup_spectrum(B, w)
    # theta_1 = largest positive; positives at positions >= 2 count; negatives except two smallest count
    lb = sum(pos_sq_lb(iv) for iv in pos[1:])
    lb += sum(neg_sq_lb(iv) for iv in neg[:-2]) if len(neg) > 2 else 0
    return lb

graphs = {}
for g6 in ["C~", "EKLW", "Ek]o", "Dko", "Dk[", "C{"]:
    G = nx.from_graph6_bytes(g6.encode()); graphs[g6] = G
names = {"C~": "K4", "EKLW": "6v-1tri", "Ek]o": "prism", "Dko": "bull", "Dk[": "house", "C{": "paw"}
kappa = Fr(3, 5)
summary = []
for g6, G in graphs.items():
    nodes = sorted(G.nodes()); B = [[int(G.has_edge(u, v)) for v in nodes] for u in nodes]
    tri = set(v for c in nx.enumerate_all_cliques(G) if len(c) == 3 for v in c)
    pats = []
    if names[g6] in ("K4", "6v-1tri", "prism"):
        pats = list(itertools.product((1, 2, 3), repeat=len(nodes)))
    elif names[g6] in ("bull", "house"):
        others = [v for v in nodes if v not in tri]
        for ws in itertools.product((1, 2, 3), repeat=len(others)):
            w = [3 if v in tri else None for v in nodes]
            for v, x in zip(others, ws): w[v] = x
            pats.append(tuple(w))
    elif names[g6] == "paw":
        pend = [v for v in nodes if v not in tri]; assert len(pend) == 1
        for x in (2, 3, 4, 5):
            pats.append(tuple(5 if v in tri else x for v in nodes))
    mn = None; maxF = 0
    for w in pats:
        lb = L_lower(B, list(w))
        maxF = max(maxF, sum(w))
        if mn is None or lb < mn[0]: mn = (lb, w)
    ok = mn[0] >= kappa
    summary.append((names[g6], len(pats), float(mn[0]), mn[1], maxF, ok))
    print(f"{names[g6]:8s} patterns={len(pats):4d} min L(F) >= {float(mn[0]):.6f} at w={mn[1]}  max|F|={maxF} (needs N>={2*maxF-1})  {'OK' if ok else 'FAIL'}")
assert all(s[-1] for s in summary)
print("LOCAL OBSTRUCTION CERTIFICATES PASSED (independent, exact)")
