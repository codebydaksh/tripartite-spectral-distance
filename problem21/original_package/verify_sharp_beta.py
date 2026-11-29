#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Re-check the extremal graph's six narrow intervals using exact Sturm arithmetic."""
import csv
import sys
from fractions import Fraction as Q
from pathlib import Path
if sys.flags.optimize:
    raise SystemExit('Optimization mode not permitted for the original Sturm backend')
from verify_certificate_sturm import squarefree_layers, root_count
P=Path(__file__).resolve().parent
poly=[Q(-1),Q(2),Q(6),Q(-6),Q(-8),Q(0),Q(1)]
# Cross-check the polynomial and graph mask against the exhaustive census.
with (P / 'polynomials.csv').open(newline='') as fp:
    polyrows=list(csv.DictReader(fp))
selected=[r for r in polyrows if int(r['example_mask']) == 703]
if len(selected) != 1:
    raise ValueError('Missing or non-unique mask-703 polynomial')
if tuple(int(selected[0][f'c{i}']) for i in range(1,7)) != (0,-8,-6,6,2,-1):
    raise ValueError('Extremal polynomial not tied to source table')
layers=squarefree_layers(poly)
with (P/'sharp_beta_roots.csv').open(newline='') as f:
    rows=list(csv.DictReader(f))
if len(rows)!=6:
    raise ValueError('Wrong number of roots')
intervals=[]
for i,r in enumerate(rows,1):
    if int(r['index'])!=i:
        raise ValueError('Unsorted index')
    lo,hi=Q(r['lower']),Q(r['upper'])
    if lo>hi or root_count(layers,lo,hi)!=1:
        raise ValueError(f'Root not certified at {i}')
    intervals.append((lo,hi))
for left,right in zip(intervals,intervals[1:]):
    if left[0]<=right[1]:
        raise ValueError('Intervals not strictly ordered')
if not (intervals[1][0] > 0 and intervals[2][0] > 0 and intervals[3][1] < 0):
    raise ValueError('Extremal sign assumptions are not certified')
lo=intervals[1][0]**2+intervals[2][0]**2+intervals[3][1]**2
hi=intervals[1][1]**2+intervals[2][1]**2+intervals[3][0]**2
if not Q(79046320319,10**11)<lo<=hi<Q(79046320320,10**11):
    raise ValueError('Refined rational bracket does not hold')
print('SHARP CONSTANT REFINEMENT PASSED (exact rational root counts)')
print(f'{Q(79046320319,10**11)} < beta < {Q(79046320320,10**11)}')

with (P / 'rational_certificates.csv').open(newline='') as f:
    others=[Q(r['rational_lower_bound']) for r in csv.DictReader(f) if int(r['example_mask']) != 703]
if len(others) != 55 or not hi < min(others):
    raise ValueError('Unique extremal spectrum not certified against all other classes')
print('Unique minimizing six-vertex spectrum: CERTIFIED')
