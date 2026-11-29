#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent exact checks (own code, Sturm root isolation, no floating point):
 (a) rank-5 lemma: every nonsingular 5-vertex graph F has theta_2^2 + theta_3^2 >= 0.59596 (exact rational comparison);
 (b) Problem 21 six-vertex lemma: every nonsingular 6-vertex graph has B(F)=(t2)+^2+(t3)+^2+(-t4)+^2 >= 0.79046."""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import itertools
from fractions import Fraction as Fr
from exact import charpoly_int, eigen_intervals, sq_lb, pos_sq_lb, neg_sq_lb

def all_graphs(r):
    pairs = list(itertools.combinations(range(r), 2))
    for mask in range(1 << len(pairs)):
        M = [[0]*r for _ in range(r)]
        for b,(i,j) in enumerate(pairs):
            if mask >> b & 1: M[i][j] = M[j][i] = 1
        yield mask, M

W = Fr(1, 10**14)
for r in (5, 6):
    cache = {}; nonsing = 0; best = None
    for mask, M in all_graphs(r):
        cp = tuple(charpoly_int(M))
        if cp[0] == 0: continue
        nonsing += 1
        if cp not in cache:
            ev = eigen_intervals(list(cp), W)
            if r == 5:
                lb = sq_lb(ev[1]) + sq_lb(ev[2])
            else:
                lb = pos_sq_lb(ev[1]) + pos_sq_lb(ev[2]) + neg_sq_lb(ev[3])
            cache[cp] = (lb, mask)
        lb = cache[cp][0]
        if best is None or lb < best[0]: best = (lb, mask)
    print(f"r={r}: labelled nonsingular graphs={nonsing}, distinct charpolys={len(cache)}")
    print(f"   min certified lower bound = {float(best[0]):.12f}  (mask {best[1]})")
    if r == 5:
        if not best[0] >= Fr(59596,100000): raise SystemExit("RANK-5 THRESHOLD 0.59596 NOT CERTIFIED")
        print("   RANK-5 LOCAL LEMMA PASSED: theta2^2+theta3^2 >= 59596/100000 = 0.59596 for all nonsingular F (exact rational comparison)")
    else:
        if not best[0] > Fr(79046,100000): raise SystemExit('SIX-VERTEX BOUND NOT CERTIFIED')
        print("   SIX-VERTEX LEMMA PASSED: B(F) > 0.79046 for all nonsingular F (exact)")
