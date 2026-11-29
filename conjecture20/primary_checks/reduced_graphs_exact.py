#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Exact, provably complete classification of reduced graphs of adjacency rank r <= 5.

A graph is *reduced* if it has no isolated vertex and no two NON-adjacent vertices with the same
neighbourhood (equivalently: all rows of A are distinct and nonzero).  Every graph of rank r is
R(w) u tK1 for a unique reduced R of rank r.

Completeness argument (proved in the audit, not assumed):
  rank A = r  =>  some r x r principal submatrix F = A[C,C] is nonsingular (symmetric matrices),
  and then A = A[:,C] F^{-1} A[C,:].  So every vertex i is determined by a_i = A[i,C] in {0,1}^r,
  with A_ij = a_i^T F^{-1} a_j.  Distinct rows <=> distinct a_i.  Hence a reduced graph of rank r is
  F plus a set S of extra vectors a (a != 0, a not a column of F) with a^T F^{-1} a = 0 and
  a^T F^{-1} b in {0,1} for a != b in S.  Conversely every such S gives a reduced graph of rank r.
We enumerate ALL nonsingular labelled F on r vertices and ALL compatible S (exact Fractions),
then remove isomorphic duplicates (networkx used only for isomorphism testing of finished graphs).
"""
import sys as _sys
if _sys.flags.optimize:
    raise SystemExit('refusing to run under python -O: correctness checks use assert')
import sys, itertools
from fractions import Fraction as Fr
import networkx as nx

def inv(M):
    n = len(M); A = [[Fr(M[i][j]) for j in range(n)] + [Fr(int(i == j)) for j in range(n)] for i in range(n)]
    for c in range(n):
        p = next((r for r in range(c, n) if A[r][c] != 0), None)
        if p is None:
            return None
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]; A[c] = [v / pv for v in A[c]]
        for r in range(n):
            if r != c and A[r][c] != 0:
                f = A[r][c]; A[r] = [x - f * y for x, y in zip(A[r], A[c])]
    return [row[n:] for row in A]

def graphs_on(r):
    pairs = list(itertools.combinations(range(r), 2))
    for mask in range(1 << len(pairs)):
        M = [[0] * r for _ in range(r)]
        for b, (i, j) in enumerate(pairs):
            if mask >> b & 1:
                M[i][j] = M[j][i] = 1
        yield M

def bil(a, Fi, b):
    r = len(a)
    return sum(a[i] * Fi[i][j] * b[j] for i in range(r) for j in range(r))

def reduced_graphs(r):
    found = []           # list of nx graphs, pairwise non-isomorphic
    seenF = []
    for F in graphs_on(r):
        Fi = inv(F)
        if Fi is None:
            continue
        GF = nx.from_numpy_array(__import__('numpy').array(F))
        if any(nx.is_isomorphic(GF, H) for H in seenF):
            continue              # isomorphic F give isomorphic families
        seenF.append(GF)
        cols = {tuple(F[i][j] for i in range(r)) for j in range(r)}
        cand = []
        for a in itertools.product((0, 1), repeat=r):
            if not any(a) or a in cols:
                continue
            if bil(a, Fi, a) == 0:
                cand.append(a)
        comp = {(x, y): bil(x, Fi, y) for x in cand for y in cand if x < y}
        ok = lambda x, y: comp[(min(x, y), max(x, y))] in (0, 1)
        # enumerate all compatible subsets (cliques of the compatibility graph), including empty
        def rec(start, chosen):
            yield list(chosen)
            for i in range(start, len(cand)):
                if all(ok(cand[i], c) for c in chosen):
                    chosen.append(cand[i])
                    yield from rec(i + 1, chosen)
                    chosen.pop()
        for S in rec(0, []):
            vecs = [tuple(F[i][j] for j in range(r)) for i in range(r)] + S   # a_i for F-vertex i = row i
            N = len(vecs)
            G = nx.Graph(); G.add_nodes_from(range(N))
            for i in range(N):
                for j in range(i + 1, N):
                    v = bil(vecs[i], Fi, vecs[j])
                    assert v in (0, 1), (F, S, v)
                    if v == 1:
                        G.add_edge(i, j)
            for i in range(N):
                assert bil(vecs[i], Fi, vecs[i]) == 0
            if not any(nx.is_isomorphic(G, H) for H in found if H.number_of_nodes() == N and H.number_of_edges() == G.number_of_edges()):
                found.append(G)
    return found

def rank_exact(G):
    nodes = list(G.nodes()); n = len(nodes)
    M = [[Fr(int(G.has_edge(u, v))) for v in nodes] for u in nodes]
    rk = 0; rows = M
    for c in range(n):
        p = next((i for i in range(rk, n) if rows[i][c] != 0), None)
        if p is None:
            continue
        rows[rk], rows[p] = rows[p], rows[rk]
        for i in range(n):
            if i != rk and rows[i][c] != 0:
                f = rows[i][c] / rows[rk][c]
                rows[i] = [x - f * y for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk

if __name__ == "__main__":
    maxr = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    for r in range(2, maxr + 1):
        Gs = reduced_graphs(r)
        Gs.sort(key=lambda G: (G.number_of_nodes(), G.number_of_edges()))
        conn = [G for G in Gs if nx.is_connected(G)]
        print(f"rank {r}: {len(Gs)} reduced graphs ({len(conn)} connected, {len(Gs)-len(conn)} disconnected); max order {max(G.number_of_nodes() for G in Gs)}")
        for G in Gs:
            assert rank_exact(G) == r
            # reduced check: distinct nonzero rows
            rows = [tuple(int(G.has_edge(u, v)) for v in G.nodes()) for u in G.nodes()]
            assert len(set(rows)) == len(rows) and all(any(x) for x in rows)
            om = max(len(c) for c in nx.find_cliques(G))
            g6 = nx.to_graph6_bytes(G, header=False).decode().strip()
            if r <= 4:
                print(f"   {g6:8s} |V|={G.number_of_nodes()} |E|={G.number_of_edges()} omega={om} connected={nx.is_connected(G)} triangles={sum(nx.triangles(G).values())//3}")
    print("CLASSIFICATION COMPLETE (exact)")
