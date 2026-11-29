#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""STEP 2 (exact). Lemma M2: if H on 3n vertices (n>=3), H != K_{n,n,n}, sigma1(H) <= sigma1(H_n), then
H = R(w) u tK1 with R in {K3, paw}  (complete tripartite + isolated, or paw blow-up + isolated).

Proof outline (checked here where computational):
 (i)  H is a cograph (Lemma M1).
 (ii) n_-(H) <= 2: sum(lambda-mu)=0 gives sigma1/2 = sum (mu_i - lambda_i)_+ >= (-lambda_{N-2})_+ ; a cograph has
      no eigenvalue in (-1,0) (Mohammadian-Trevisan), so 3 negative eigenvalues would give lambda_{N-2} <= -1 and
      sigma1 >= 2 > 11/9 > sigma1(H_n).
 (iii) H = R(w) u tK1 with R reduced (= canonical), R a cograph, n_-(R) = n_-(H) (congruence D^1/2 B D^1/2 ~ B).
 (iv) Reduced cographs with n_- <= 2 are exactly K2, K3, paw, 2K2 (structural proof in STEP2 note; uses only
      n_-(K4) = n_-(bowtie) = 3 and n_-(K3) = 2, checked below) -- cross-checked by exhaustive enumeration of all
      cographs up to 10 vertices with EXACT inertia (Descartes' rule on the real-rooted characteristic polynomial).
 (v)  K2 and 2K2 blow-ups are bipartite: sigma1 >= |l1-2n| + |-l1+n| >= n >= 3. Empty graph: sigma1 = 4n."""
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import sys, itertools
from fractions import Fraction as Fr
if sys.flags.optimize: raise SystemExit("refusing -O")
import networkx as nx
from exact import charpoly_int
def need(c, m):
    if not c: print("FAILED:", m); raise SystemExit(1)
def inertia(G):
    """exact (n+, n0, n-) via Descartes' rule; valid because a symmetric matrix's charpoly is real-rooted."""
    nodes = sorted(G); A = [[int(G.has_edge(u, v)) for v in nodes] for u in nodes]
    cp = charpoly_int(A); z = 0
    while cp and cp[0] == 0: cp = cp[1:]; z += 1
    def changes(c):
        s = [x for x in c if x != 0]; return sum(1 for i in range(len(s)-1) if (s[i] > 0) != (s[i+1] > 0))
    pos = changes(cp); neg = changes([c * (-1)**i for i, c in enumerate(cp)])
    need(pos + neg + z == len(nodes), "real-rootedness bookkeeping")
    return pos, z, neg
K4 = nx.complete_graph(4); bowtie = nx.Graph([(0,1),(0,2),(1,2),(0,3),(0,4),(3,4)])
K3 = nx.complete_graph(3); paw = nx.Graph([(0,1),(0,2),(1,2),(2,3)]); twoK2 = nx.Graph([(0,1),(2,3)]); K2 = nx.complete_graph(2)
need(inertia(K4)[2] == 3, "n-(K4)=3"); need(inertia(bowtie)[2] == 3, "n-(bowtie)=3")
need(inertia(K3)[2] == 2 and inertia(paw)[2] == 2 and inertia(twoK2)[2] == 2 and inertia(K2)[2] == 1, "list inertias")
print("(iv-a) exact inertias: K4 (.,.,3), bowtie (.,.,3), K3/paw/2K2 (.,.,2), K2 (.,.,1): OK")
# exhaustive cross-check over all cographs up to NMAX vertices
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 10
cog = {1: [nx.empty_graph(1)]}
def add(lst, buckets, G):
    h = nx.weisfeiler_lehman_graph_hash(G)
    for H in buckets.setdefault(h, []):
        if nx.is_isomorphic(G, H): return
    buckets[h].append(G); lst.append(G)
counts = []
for N in range(2, NMAX + 1):
    lst, buckets = [], {}
    for a in range(1, N // 2 + 1):
        for G1 in cog[a]:
            for G2 in cog[N - a]:
                add(lst, buckets, nx.disjoint_union(G1, G2))
                add(lst, buckets, nx.complement(nx.disjoint_union(nx.complement(G1), nx.complement(G2))))
    cog[N] = lst; counts.append(len(lst))
need(counts[:9] == [2, 4, 10, 24, 66, 180, 522, 1532, 4624][:len(counts[:9])], "cograph counts = OEIS A000084")
expected = {K2, K3, paw, twoK2}
found = []
for N in range(2, NMAX + 1):
    for G in cog[N]:
        nodes = sorted(G); rows = [tuple(int(G.has_edge(u, v)) for v in nodes) for u in nodes]
        if not (all(any(r) for r in rows) and len(set(rows)) == len(rows)): continue
        if inertia(G)[2] <= 2: found.append(G)
need(len(found) == 4 and all(any(nx.is_isomorphic(G, E) for E in expected) for G in found), "list differs")
print(f"(iv-b) all cographs up to {NMAX} vertices enumerated (counts {counts}); reduced ones with n_- <= 2: exactly K2, K3, paw, 2K2")
print("STEP 2 REDUCTION PASSED: Manhattan competitors are K_{a,b,c} u tK1 or paw blow-ups u tK1")
