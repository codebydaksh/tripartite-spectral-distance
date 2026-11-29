#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Primary finite certificate for the rank-six spectral theorem.

Uses only rational congruence/inertia (no floating point, no characteristic
root isolation) for 56 six-vertex characteristic-polynomial classes.
The independent complete census in hardened_recheck.py establishes that the
56 masks cover *all* nonsingular graph spectra; run both via run_all.sh.
Also certifies the unique extremal spectrum using narrow two-sided inertia
bounds for its three central eigenvalues.
"""
import csv
import hashlib
import sys
from fractions import Fraction as Q
from pathlib import Path
from inertia_and_seven_vertex_check import adj_from_mask, inertia, count_ge, count_le

HERE = Path(__file__).resolve().parent
ZERO = Q(0)


def check(ok, msg):
    if not ok:
        raise ValueError(msg)


def read(name):
    with (HERE / name).open(newline='') as f:
        return list(csv.DictReader(f))


def main():
    if sys.flags.optimize:
        raise SystemExit('Python -O not supported for exact verification')
    rows = read('inertia_certificates.csv')
    full = read('rational_certificates.csv')
    polys = read('polynomials.csv')
    check(len(rows) == len(full) == 56, 'Expected 56 nonsingular spectra')
    check(len(polys) == 151, 'Expected 151 polynomial classes')
    check(len({int(r['mask']) for r in rows}) == 56, 'Duplicate compact mask')
    pm = {int(r['example_mask']):r for r in polys if int(r['c6']) != 0}
    fm = {int(r['example_mask']):r for r in full}
    check(set(pm) == set(fm) == {int(r['mask']) for r in rows}, 'Compact certificate fails census-coverage check')
    bounds = {}
    for row in rows:
        mask = int(row['mask'])
        A = adj_from_mask(mask)
        # All arithmetic here is exact rational.
        a, b, c = (Q(row[k]) for k in ('a','b','c'))
        check(a >= 0 and b >= 0 and c >= 0, 'Negative cutoff')
        counts = (
            count_ge(A,a) if a>0 else 6,
            count_ge(A,b) if b>0 else 6,
            count_le(A,-c) if c>0 else 6,
        )
        check(counts[0] >= 2 and counts[1] >= 3 and counts[2] >= 3,
              f'Inertia threshold failure at mask {mask}: {counts}')
        check(counts == tuple(int(row[k]) for k in ('ge_a','ge_b','le_minus_c')),
              f'Mismatched inertia counts at mask {mask}')
        lb = a*a + b*b + c*c
        check(lb == Q(row['lower_bound']), f'Incorrect squared lower bound for {mask}')
        check(lb == Q(fm[mask]['rational_lower_bound']), f'Disagrees with independent Sturm table at {mask}')
        check(lb > Q(3,4), f'Mask {mask} falls at/below three-quarters')
        check((a,b,c) == (
            max(Q(fm[mask]['lambda2_lower']),ZERO),
            max(Q(fm[mask]['lambda3_lower']),ZERO),
            max(-Q(fm[mask]['lambda4_upper']),ZERO)
        ),f'Compact thresholds changed at {mask}')
        bounds[mask] = lb
    check(min(bounds, key=bounds.get) == 703, 'Expected extremal class is not mask 703')

    # Positive/negative inertia establishes the exact 3+3 signature of F*.
    star = adj_from_mask(703)
    check(inertia(star) == (3,3,0), 'Extremal inertia/signature is not 3+,3-')
    check(tuple(int(pm[703][f'c{i}']) for i in range(1,7)) == (0,-8,-6,6,2,-1),
          'Extremal polynomial differs from factored formula')

    # Bound the ACTUAL B(F*) from both sides using exact inertia and rational intervals.
    root_intervals = read('sharp_beta_roots.csv')
    check(len(root_intervals) == 6, 'Exactly six roots required')
    iv = {}
    for row in root_intervals:
        i = int(row['index'])
        check(i not in iv and 1 <= i <= 6, 'Root-index duplication / out of range')
        lo,hi = Q(row['lower']),Q(row['upper'])
        check(lo <= hi, f'Reversed interval at eigenvalue {i}')
        check(count_ge(star,lo) >= i, f'Lower interval fails for eigenvalue {i}')
        check(count_le(star,hi) >= 7-i, f'Upper interval fails for eigenvalue {i}')
        iv[i] = lo,hi
    check(set(iv) == set(range(1,7)), 'Missing spectral interval')
    check(all(iv[i][0]>iv[i+1][1] for i in range(1,6)), 'Spectral intervals not in strict order')
    check(iv[2][0]>0 and iv[3][0]>0 and iv[4][1]<0, 'Extremal central eigenvalue signs wrong')
    lo = iv[2][0]**2 + iv[3][0]**2 + iv[4][1]**2
    hi = iv[2][1]**2 + iv[3][1]**2 + iv[4][0]**2
    check(Q(79046320319,10**11) < lo <= hi < Q(79046320320,10**11),
          'Exact extremal bracket failed')
    next_best = min(v for k,v in bounds.items() if k!=703)
    check(hi < next_best, 'Extremum not separated from other 55 classes')
    for name in ('polynomials.csv','inertia_certificates.csv','sharp_beta_roots.csv'):
        digest = hashlib.sha256((HERE / name).read_bytes()).hexdigest()
        print(f'SHA256 {name}: {digest}')
    print('PRIMARY INERTIA CERTIFICATE PASSED: 56 spectra; F* inertia=(3,3,0)')
    print(f'Exactly certified: {lo} <= beta <= {hi} < second-best lower {next_best}')
    print('All graph-to-table completeness checks are independently run by hardened_recheck.py')


if __name__ == '__main__':
    main()
