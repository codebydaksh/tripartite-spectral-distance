#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""SECOND, INDEPENDENT PROOF of the rank-4 reduced-graph classification (no F^{-1} parametrisation).

Lemma (proved in the manuscript; restated): let R be reduced (distinct, nonzero rows) of rank r and C an index
set with A[C,C] nonsingular of size r.  Every row of A is determined by its restriction to the columns C
(A = A[:,C] A[C,C]^{-1} A[C,:]), so the restrictions a_i = A[i,C] are pairwise distinct and nonzero.  Hence for
ANY vertex set U containing C, the induced subgraph R[U] has rank r and its rows (which contain a_i) are distinct
and nonzero: R[U] is reduced of rank r.  Consequently, if some reduced rank-r graph had order >= r+3, taking U = C
plus 3 further vertices would give a reduced rank-r graph of order exactly r+3.

For r = 4 this means: (no reduced rank-4 graph on 7 vertices)  =>  every reduced rank-4 graph has <= 6 vertices,
and the complete list is read off from ALL graphs on <= 7 vertices (networkx graph atlas, 1253 graphs).
Ranks are computed by exact fraction-free elimination.  We also re-derive the twin-quotient of every atlas graph
of rank <= 4 and check it is in the list (covers isolated vertices and arbitrary positive class sizes up to order 7)."""
from ic_common import need
from fractions import Fraction as Fr
import networkx as nx
from networkx.generators.atlas import graph_atlas_g

def rank(G):
    nodes = list(G.nodes()); n = len(nodes)
    M = [[Fr(int(G.has_edge(u, v))) for v in nodes] for u in nodes]
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, n) if M[i][c] != 0), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        for i in range(n):
            if i != r and M[i][c] != 0:
                f = M[i][c] / M[r][c]; M[i] = [a - f*b for a, b in zip(M[i], M[r])]
        r += 1
    return r

def rows(G):
    nodes = sorted(G.nodes()); return {u: tuple(int(G.has_edge(u, v)) for v in nodes) for u in nodes}

def is_reduced(G):
    rw = rows(G); vals = list(rw.values())
    return G.number_of_nodes() > 0 and all(any(x) for x in vals) and len(set(vals)) == len(vals)

def quotient(G):
    """delete isolated vertices, merge vertices with identical rows (necessarily non-adjacent)"""
    H = G.copy(); H.remove_nodes_from([v for v in G if G.degree(v) == 0])
    rw = rows(H); rep = {}
    for v in sorted(H.nodes()):
        rep.setdefault(rw[v], v)
    keep = set(rep.values())
    return H.subgraph(keep).copy()

atlas = graph_atlas_g()
red4 = [G for G in atlas if G.number_of_nodes() >= 1 and is_reduced(G) and rank(G) == 4]
by_order = {}
for G in red4: by_order.setdefault(G.number_of_nodes(), []).append(G)
print("reduced rank-4 graphs in the atlas by order:", {k: len(v) for k, v in sorted(by_order.items())})
need(7 not in by_order, "a reduced rank-4 graph on 7 vertices exists -> classification would be incomplete")
need(len(red4) == 9, f"expected 9 reduced rank-4 graphs, found {len(red4)}")
EXPECTED = {"CK", "Ck", "C{", "C~", "DKK", "Dko", "Dk[", "EKLW", "Ek]o"}   # list from reduced_graphs_exact.py
found = []
for G in red4:
    match = [g6 for g6 in EXPECTED if nx.is_isomorphic(G, nx.from_graph6_bytes(g6.encode()))]
    need(len(match) == 1, "atlas graph not matching exactly one listed graph")
    found.append(match[0])
need(set(found) == EXPECTED, "lists differ")
print("ATLAS LIST == EXACT-ENUMERATION LIST (9 graphs, orders <= 6, none of order 7)")
# quotient check over all atlas graphs of rank <= 4
cnt = 0
for G in atlas:
    if G.number_of_nodes() == 0: continue
    r = rank(G)
    if r == 4:
        Q = quotient(G); cnt += 1
        need(rank(Q) == 4 and is_reduced(Q), "quotient not reduced of rank 4")
        need(any(nx.is_isomorphic(Q, nx.from_graph6_bytes(g.encode())) for g in EXPECTED), "quotient not in list")
print(f"all {cnt} atlas graphs (order <= 7) of rank 4 have twin-quotient in the list")
# rank of blow-ups equals rank of R (random exact tests, arbitrary weights incl. isolated vertices)
import random; random.seed(7)
for g6 in EXPECTED:
    R = nx.from_graph6_bytes(g6.encode())
    for _ in range(4):
        w = [random.randint(1, 3) for _ in R]; t = random.randint(0, 2)
        G = nx.Graph(); idx = {}
        c = 0
        for v in R:
            idx[v] = list(range(c, c + w[v])); c += w[v]
        G.add_nodes_from(range(c + t))
        for u, v in R.edges():
            for a in idx[u]:
                for b in idx[v]: G.add_edge(a, b)
        need(rank(G) == 4, "blow-up changed rank")
        Q = quotient(G); need(nx.is_isomorphic(Q, R), "quotient of blow-up is not R")
print("blow-up rank / quotient round-trip verified on random weights with isolated vertices")
print("IC1 PASSED")
