#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Small exact negative tests for the redundant Sturm/root-isolation backend.

These are software checks, not independent mathematical evidence.
"""
import csv
import sys
from fractions import Fraction as Q
from pathlib import Path
from verify_certificate_sturm import squarefree_layers, root_count, lb_from_intervals

if sys.flags.optimize:
    raise SystemExit('Optimized Python not permitted')
root = Path(__file__).resolve().parent
with (root/'rational_certificates.csv').open(newline='') as fp:
    row = next(r for r in csv.DictReader(fp) if int(r['example_mask']) == 703)
co = [Q(int(row[f'c{i}'])) for i in range(6,0,-1)] + [Q(1)]
layers = squarefree_layers(co)
intervals = [(Q(row[f'lambda{i}_lower']), Q(row[f'lambda{i}_upper'])) for i in range(1,7)]

def valid(v):
    if not all(lo<=hi for lo,hi in v):
        return False
    if not all(a==b or a[0]>b[1] for a,b in zip(v,v[1:])):
        return False
    return all(root_count(layers,lo,hi)==1 for lo,hi in v)

def need(flag,why):
    if not flag:
        raise RuntimeError(why)

need(valid(intervals),'Genuine six ordered intervals failed verification')
shifted = list(intervals)
shifted[1]=(Q(1),Q(1))
need(not valid(shifted),'Shifted interval was incorrectly accepted')
wide = list(intervals)
wide[1]=(Q(0),Q(1))
need(not valid(wide),'Badly widened interval was incorrectly accepted')
swapped = list(intervals)
swapped[1],swapped[2]=swapped[2],swapped[1]
need(not valid(swapped),'Swapped eigenvalue intervals were incorrectly accepted')
claimed = Q(row['rational_lower_bound'])
need(lb_from_intervals(intervals)==claimed,'Original bound mismatch')
need(lb_from_intervals(intervals)!=claimed+1,'Inflated bound was incorrectly accepted')
print('STURM INTERVAL NEGATIVE TESTS PASSED (shifted, widened, swapped, inflated)')
