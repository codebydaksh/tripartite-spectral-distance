#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""n = 2 (outside Lemma M1's range n>=3): exact Manhattan distance to K_{2,2,2} for all 156 graphs on 6 vertices."""
import sys, networkx as nx
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import charpoly_int, eigen_intervals
W=Fr(1,10**12); mu=[4,0,0,0,-2,-2]
K=nx.complete_multipartite_graph(2,2,2); res=[]
for G in nx.graph_atlas_g():
    if G.number_of_nodes()!=6: continue
    A=nx.to_numpy_array(G,dtype=int).tolist()
    ivs=eigen_intervals(charpoly_int(A),W)
    lo=sum(max(Fr(0),iv[0]-t,t-iv[1]) for iv,t in zip(ivs,mu)); hi=sum(max(abs(iv[0]-t),abs(iv[1]-t)) for iv,t in zip(ivs,mu))
    res.append((lo,hi,nx.is_isomorphic(G,K),G.number_of_edges(),nx.to_graph6_bytes(G,header=False).decode().strip()))
res.sort(); print(len(res),"graphs on 6 vertices")
for r in res[:4]: print("  sigma in [%.6f, %.6f]  K222=%s edges=%d g6=%s"%(float(r[0]),float(r[1]),r[2],r[3],r[4]))
H2=nx.complement(nx.disjoint_union(nx.complement(nx.empty_graph(1)), nx.complement(nx.disjoint_union(nx.empty_graph(1),nx.complete_bipartite_graph(2,2)))))
print("H_2 = K1 v (K1 u K_{2,2}) graph6:", nx.to_graph6_bytes(H2,header=False).decode().strip(), "edges", H2.number_of_edges())
second=[r for r in res if not r[2]]
print("closest non-K222 graph is H_2 (isomorphic):", nx.is_isomorphic(nx.from_graph6_bytes(second[0][4].encode()),H2), "; strict gap to 3rd:", float(second[1][0]-second[0][1]))
