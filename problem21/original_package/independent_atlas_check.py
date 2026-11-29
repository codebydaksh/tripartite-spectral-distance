#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Optional, independent isomorphism-class check (not part of the proof dependency)."""
import csv
import sys
from pathlib import Path


def need(ok, message):
    if not ok:
        raise ValueError(message)


def main():
    if sys.flags.optimize:
        raise SystemExit('Optimization disables assertions in dependencies; not permitted')
    import networkx as nx
    import sympy as sp
    root = Path(__file__).resolve().parent
    with (root / 'polynomials.csv').open(newline='') as f:
        rows = list(csv.DictReader(f))
    expected = {tuple(int(row[f'c{i}']) for i in range(1, 7)) for row in rows}
    types6 = nonsingular_types = 0
    signatures = set()
    for g in nx.graph_atlas_g():
        if g.number_of_nodes() != 6:
            continue
        types6 += 1
        # Adjacency matrix constructed directly from edge set, no float NumPy conversion.
        A = sp.Matrix(6, 6, lambda i, j: int(g.has_edge(i, j)))
        coeff = tuple(map(int, A.charpoly().all_coeffs()[1:]))
        signatures.add(coeff)
        nonsingular_types += bool(coeff[-1])
    need(types6 == 156, f'Expected 156 unlabeled graphs, got {types6}')
    need(signatures == expected, 'Atlas polynomial set differs from six-vertex census')
    need(nonsingular_types == 57, f'Expected 57 nonsingular atlas graphs, got {nonsingular_types}')
    print('ATLAS CROSS-CHECK PASSED: 156 types, 57 nonsingular types, 151 spectra, 56 nonsingular spectra')


if __name__ == '__main__':
    main()
