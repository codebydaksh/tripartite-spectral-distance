#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Two exact checks that complement the Sturm verifier. Run normally (not python -O).

Part A (inertia certificates, no polynomial roots, no floats):
  For each of the 56 nonsingular six-vertex graphs (taken from rational_certificates.csv
  by example_mask), take rational thresholds a=max(lambda2_lower,0), b=max(lambda3_lower,0),
  c=max(-lambda4_upper,0) and verify by exact congruence diagonalisation (Sylvester inertia):
      #{theta >= a} >= 2 (if a>0),  #{theta >= b} >= 3 (if b>0),  #{theta <= -c} >= 3 (if c>0).
  Then lambda_2(G) >= a, lambda_3(G) >= b, lambda_{N-2}(G) <= -c for any G containing F as an
  induced subgraph (interlacing), so the middle sum is >= a^2+b^2+c^2.

Part B (reduction step, exact integer determinants):
  Every nonsingular graph on 7 vertices (NetworkX atlas, all 1044 types) has a nonsingular
  induced 6-vertex subgraph. Together with the Jacobi argument
  (nonsingular m x m symmetric B, m>=3: some (m-1)- or (m-2)-order principal minor is nonzero),
  this gives: rank >= 6  =>  a nonsingular induced 6-vertex subgraph.
"""
import csv
import itertools
import sys
from fractions import Fraction as Q
from pathlib import Path

if sys.flags.optimize:
    raise SystemExit("Optimization mode not permitted")

ROOT = Path(__file__).resolve().parent
PAIRS6 = list(itertools.combinations(range(6), 2))


def need(cond, msg):
    if not cond:
        raise ValueError(msg)


def adj_from_mask(mask):
    A = [[Q(0)] * 6 for _ in range(6)]
    for k, (i, j) in enumerate(PAIRS6):
        if (mask >> k) & 1:
            A[i][j] = A[j][i] = Q(1)
    return A


def inertia(M):
    """(positive, negative, zero) counts of a symmetric rational matrix via congruence diagonalisation."""
    M = [row[:] for row in M]
    pos = neg = zero = 0
    while M:
        m = len(M)
        p = next((i for i in range(m) if M[i][i] != 0), None)
        if p is None:
            pair = next(((i, j) for i in range(m) for j in range(i + 1, m) if M[i][j] != 0), None)
            if pair is None:
                zero += m
                break
            i, j = pair
            for k in range(m):
                M[i][k] += M[j][k]
            for k in range(m):
                M[k][i] += M[k][j]
            p = i
        d = M[p][p]
        need(d != 0, "pivot vanished")
        if d > 0:
            pos += 1
        else:
            neg += 1
        rest = [k for k in range(m) if k != p]
        M = [[M[a][b] - M[a][p] * M[p][b] / d for b in rest] for a in rest]
    return pos, neg, zero


def shifted(A, t):
    return [[A[i][j] - (t if i == j else 0) for j in range(6)] for i in range(6)]


def count_ge(A, t):  # number of eigenvalues >= t
    _, neg, _ = inertia(shifted(A, t))
    return 6 - neg


def count_le(A, t):  # number of eigenvalues <= t
    pos, _, _ = inertia(shifted(A, t))
    return 6 - pos


def part_a():
    with (ROOT / "rational_certificates.csv").open(newline="") as f:
        rows = list(csv.DictReader(f))
    need(len(rows) == 56, "expected 56 certificate rows")
    lowest = None
    for r in rows:
        A = adj_from_mask(int(r["example_mask"]))
        a = max(Q(r["lambda2_lower"]), Q(0))
        b = max(Q(r["lambda3_lower"]), Q(0))
        c = max(-Q(r["lambda4_upper"]), Q(0))
        if a > 0:
            need(count_ge(A, a) >= 2, f"count(theta>=a) fails, mask {r['example_mask']}")
        if b > 0:
            need(count_ge(A, b) >= 3, f"count(theta>=b) fails, mask {r['example_mask']}")
        if c > 0:
            need(count_le(A, -c) >= 3, f"count(theta<=-c) fails, mask {r['example_mask']}")
        bound = a * a + b * b + c * c
        need(bound == Q(r["rational_lower_bound"]), f"bound mismatch, mask {r['example_mask']}")
        need(bound > Q(3, 4), f"bound <= 3/4, mask {r['example_mask']}")
        if lowest is None or bound < lowest[0]:
            lowest = (bound, int(r["example_mask"]))
    print("PART A PASSED: inertia certificates verified for all 56 nonsingular six-vertex graphs")
    print("  minimum certified bound:", lowest[0], "=", float(lowest[0]), "at mask", lowest[1])


def det_exact(M):
    n = len(M)
    M = [[Q(x) for x in row] for row in M]
    d = Q(1)
    for c in range(n):
        piv = next((r for r in range(c, n) if M[r][c] != 0), None)
        if piv is None:
            return Q(0)
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            d = -d
        d *= M[c][c]
        for r in range(c + 1, n):
            f = M[r][c] / M[c][c]
            for k in range(c, n):
                M[r][k] -= f * M[c][k]
    return d


def part_b():
    import networkx as nx
    graphs7 = [g for g in nx.graph_atlas_g() if g.number_of_nodes() == 7]
    need(len(graphs7) == 1044, "atlas should hold 1044 graphs on 7 vertices")
    nonsingular = 0
    for g in graphs7:
        A = [[1 if g.has_edge(i, j) else 0 for j in range(7)] for i in range(7)]
        if det_exact(A) == 0:
            continue
        nonsingular += 1
        ok = False
        for drop in range(7):
            keep = [k for k in range(7) if k != drop]
            if det_exact([[A[i][j] for j in keep] for i in keep]) != 0:
                ok = True
                break
        need(ok, "found nonsingular 7-vertex graph with all 6-vertex principal minors zero")
    print(f"PART B PASSED: {nonsingular} nonsingular 7-vertex graph types, each has a nonsingular induced 6-vertex subgraph")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        part_a()
        part_b()
    elif sys.argv[1:] == ["--part-a-only"]:
        part_a()
    else:
        raise SystemExit("Usage: python3 inertia_and_seven_vertex_check.py [--part-a-only]")
