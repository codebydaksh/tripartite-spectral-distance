#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Sanity (floating point, scouting only): Manhattan distance to K_{n,n,n} for ALL cographs on 3n vertices,
n = 3 and 4 (by Lemma M1 these contain every graph at least as close as H_n). Reports the closest ones."""
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import numpy as np, networkx as nx, sys
cog = {1: [nx.empty_graph(1)]}
def add(lst, b, G):
    h = nx.weisfeiler_lehman_graph_hash(G)
    for H in b.setdefault(h, []):
        if nx.is_isomorphic(G, H): return
    b[h].append(G); lst.append(G)
for N in range(2, 13):
    lst, b = [], {}
    for a in range(1, N // 2 + 1):
        for G1 in cog[a]:
            for G2 in cog[N - a]:
                add(lst, b, nx.disjoint_union(G1, G2)); add(lst, b, nx.complement(nx.disjoint_union(nx.complement(G1), nx.complement(G2))))
    cog[N] = lst
for n in (3, 4):
    N = 3*n; mu = np.array([2*n] + [0]*(N-3) + [-n, -n], float)
    K = nx.complete_multipartite_graph(n, n, n)
    res = []
    for G in cog[N]:
        if nx.is_isomorphic(G, K): continue
        ev = np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1]
        res.append((float(np.abs(ev - mu).sum()), nx.to_graph6_bytes(G, header=False).decode().strip(), G.number_of_edges()))
    res.sort()
    print(f"n={n}: {len(cog[N])} cographs on {N} vertices; 5 closest (sigma1, graph6, edges):")
    for r in res[:5]: print("   %.6f  %-12s %d" % r)
