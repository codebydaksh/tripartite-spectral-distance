#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""STEP 2 exploration (floating-point inertia for SCOUTING only; anything used later is re-checked exactly).
Enumerate all cographs up to N vertices (cotree recursion), keep REDUCED ones (distinct nonzero rows),
report those with at most 2 negative eigenvalues, with their inertia."""
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import sys, itertools, numpy as np, networkx as nx
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 9
def canon(G): return nx.weisfeiler_lehman_graph_hash(G)
cog = {1: [nx.empty_graph(1)]}
def add(lst, buckets, G):
    h = canon(G)
    for H in buckets.setdefault(h, []):
        if nx.is_isomorphic(G, H): return
    buckets[h].append(G); lst.append(G)
for N in range(2, NMAX + 1):
    lst, buckets = [], {}
    for a in range(1, N // 2 + 1):
        for G1 in cog[a]:
            for G2 in cog[N - a]:
                U = nx.disjoint_union(G1, G2); add(lst, buckets, U)
                J = nx.complement(nx.disjoint_union(nx.complement(G1), nx.complement(G2))); add(lst, buckets, J)
    cog[N] = lst
def reduced(G):
    A = nx.to_numpy_array(G, nodelist=sorted(G)).astype(int); rows = [tuple(r) for r in A]
    return all(any(r) for r in rows) and len(set(rows)) == len(rows)
for N in range(1, NMAX + 1):
    red = [G for G in cog[N] if reduced(G)]
    few = []
    for G in red:
        ev = np.linalg.eigvalsh(nx.to_numpy_array(G))
        neg = int((ev < -1e-9).sum()); pos = int((ev > 1e-9).sum()); z = N - neg - pos
        if neg <= 2: few.append((nx.to_graph6_bytes(G, header=False).decode().strip(), pos, z, neg, G.number_of_edges()))
    print(f"N={N}: cographs={len(cog[N])}, reduced={len(red)}, reduced with <=2 negative eigenvalues={len(few)}")
    for f in few: print("    g6=%-8s inertia(+,0,-)=(%d,%d,%d) edges=%d" % f)
