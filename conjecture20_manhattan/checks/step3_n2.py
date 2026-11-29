#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""n = 2 (OPTIONAL: outside Conjecture 20, which is stated for n >= 3): exact Manhattan distance to K_{2,2,2}
for all graphs on 6 vertices from the networkx graph atlas. rev7 (referee finding V2): FAIL-CLOSED.
Requires 156 atlas representatives, exactly one K_{2,2,2} (distance 0), exactly one H_2, and a strictly
positive certified gap: upper bound for H_2 < lower bound of every other graph. Atlas completeness is imported."""
import sys, networkx as nx
if not __debug__: sys.exit("refusing to run under python -O")
if len(sys.argv) > 1: sys.exit("REFUSED: no arguments")
from fractions import Fraction as Fr
from exact import charpoly_int, eigen_intervals
def need(name, c):
    print(("PASS " if c else "FAIL ") + name, flush=True)
    if not c: sys.exit(1)
W = Fr(1, 10**12); mu = [4, 0, 0, 0, -2, -2]
K = nx.complete_multipartite_graph(2, 2, 2)
H2 = nx.complement(nx.disjoint_union(nx.complement(nx.empty_graph(1)),
                   nx.complement(nx.disjoint_union(nx.empty_graph(1), nx.complete_bipartite_graph(2, 2)))))
need("H_2 = K1 v (K1 u K_{2,2}) has 6 vertices and 9 edges", H2.number_of_nodes() == 6 and H2.number_of_edges() == 9)
graphs = [G for G in nx.graph_atlas_g() if G.number_of_nodes() == 6]
need(f"atlas: {len(graphs)} graphs on 6 vertices (expected 156)", len(graphs) == 156)
rows = []
for G in graphs:
    ivs = eigen_intervals(charpoly_int(nx.to_numpy_array(G, dtype=int).tolist()), W)
    lo = sum(max(Fr(0), iv[0]-t, t-iv[1]) for iv, t in zip(ivs, mu))
    hi = sum(max(abs(iv[0]-t), abs(iv[1]-t)) for iv, t in zip(ivs, mu))
    rows.append((lo, hi, nx.is_isomorphic(G, K), nx.is_isomorphic(G, H2)))
kr = [r for r in rows if r[2]]
need(f"exactly one K_{{2,2,2}} in the atlas; its certified distance lies in [{float(kr[0][0])}, {float(kr[0][1]):.2e}] (enclosure width only)", len(kr) == 1 and kr[0][0] == 0 and kr[0][1] < Fr(1, 10**9))
need("exactly one H_2 in the atlas", sum(r[3] for r in rows) == 1)
h = [r for r in rows if r[3]][0]; others = [r for r in rows if not r[2] and not r[3]]
gap = min(r[0] for r in others) - h[1]
need(f"H_2 strictly nearest: upper bound {float(h[1]):.10f} < every other lower bound (min {float(min(r[0] for r in others)):.10f}); certified gap {float(gap):.6f} > 0",
     len(others) == 154 and gap > 0)
print("N=2 CHECK PASS (optional result; n = 2 lies outside Conjecture 20)"); sys.exit(0)
