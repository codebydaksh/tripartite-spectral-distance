#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent exact-enumeration and dataset-integrity gate for Problem 21.

No third-party Python modules, no floating point, and no assert statements.
Recomputes the exact characteristic polynomial of all 2^15 six-vertex labeled
simple graphs using integer trace powers and Newton identities. Validates the
entire 151-row table and the 56 certificate rows against this independent census.
The separate verify_certificate_sturm.py checks the certified roots.
"""
from collections import Counter
from fractions import Fraction
from pathlib import Path
from copy import deepcopy
import csv
import sys

ROOT = Path(__file__).resolve().parent

def need(condition, description):
    if not condition:
        raise ValueError(description)

def charpoly(mask):
    """Return (c1,...,c6) in x^6 + c1*x^5 + ... + c6."""
    n = 6
    A = [[0]*n for _ in range(n)]
    bit = 0
    for i in range(n):
        for j in range(i+1,n):
            v = (mask >> bit) & 1
            A[i][j] = A[j][i] = v
            bit += 1
    P = [[int(i == j) for j in range(n)] for i in range(n)]
    traces = []
    for _ in range(n):
        P = [[sum(P[i][k]*A[k][j] for k in range(n)) for j in range(n)] for i in range(n)]
        traces.append(sum(P[i][i] for i in range(n)))
    co = [1]
    for k in range(1,n+1):
        s = sum(co[k-j]*traces[j-1] for j in range(1,k+1))
        need(s % k == 0, 'Newton coefficient not integral')
        co.append(-s//k)
    return tuple(co[1:])

def compute_census():
    counts = Counter()
    first = {}
    for mask in range(1<<15):
        co = charpoly(mask)
        counts[co] += 1
        if co not in first:
            first[co] = mask
    need(sum(counts.values()) == (1<<15), 'Incomplete enumeration')
    need(len(counts)==151, 'Unexpected number of distinct characteristic polynomials')
    return counts, first

def parse_key(row):
    return tuple(int(row[f'c{i}']) for i in range(1,7))

def audit_tables(poly_rows, cert_rows, counts, first):
    need(len(poly_rows)==151, 'Polynomial table has wrong row count')
    table={}
    for row in poly_rows:
        co = parse_key(row)
        need(co not in table, f'Duplicate polynomial row {co}')
        table[co] = row
    need(set(table)==set(counts),'Missing, substituted or fabricated characteristic polynomial')
    for co, row in table.items():
        need(int(row['labelled_count'])==counts[co],f'Wrong labeled count: {co}')
        need(int(row['example_mask'])==first[co],f'Wrong first mask: {co}')
        need(parse_key(row)==charpoly(int(row['example_mask'])),f'Mask inconsistent with polynomial: {co}')
    expected_nonzero={co for co in counts if co[-1]!=0}
    need(len(expected_nonzero)==56, 'Unexpected nonsingular polynomial count')
    ctable={}
    for row in cert_rows:
        co=parse_key(row)
        need(co not in ctable, f'Duplicate certificate row {co}')
        ctable[co]=row
    need(set(ctable)==expected_nonzero,'Missing, extra or fabricated certificate row')
    for co,row in ctable.items():
        need(int(row['labelled_count'])==counts[co],f'Cert count wrong: {co}')
        need(int(row['example_mask'])==first[co],f'Cert example mask wrong: {co}')
    need(sum(counts[co] for co in expected_nonzero)==15848, 'Nonsingular labeled census mismatch')
    return table,ctable

def certified_mass_bounds(cert_rows):
    vals=[]
    for row in cert_rows:
        interval=lambda i: (Fraction(row[f'lambda{i}_lower']),Fraction(row[f'lambda{i}_upper']))
        a,b,c=interval(2),interval(3),interval(4)
        need(a[0] <= a[1] and b[0] <= b[1] and c[0] <= c[1], 'Inverted interval')
        lower=sum([max(Fraction(0),a[0])**2,max(Fraction(0),b[0])**2,max(Fraction(0),-c[1])**2])
        upper=sum([max(Fraction(0),a[1])**2,max(Fraction(0),b[1])**2,max(Fraction(0),-c[0])**2])
        need(lower==Fraction(row['rational_lower_bound']),'Rational bound column is wrong')
        need(lower > Fraction(3,4),'A finite local certificate fails threshold 3/4')
        vals.append((lower,upper,int(row['example_mask'])))
    vals.sort()
    need(vals[0][2]==703,'Unexpected minimizing certificate')
    need(vals[0][1] < vals[1][0], 'Cannot isolate sharp extremal spectrum')
    need(vals[0][0] > Fraction(3,4), 'Universal bound not proved')
    return vals

def mutation_tests(poly_rows, cert_rows, counts, first):
    def rejects(polys, certs):
        try:
            audit_tables(polys,certs,counts,first)
        except ValueError:
            return True
        return False
    forged=deepcopy(poly_rows)
    forged[0]['labelled_count']=str(int(forged[0]['labelled_count'])+1)
    forged[1]['labelled_count']=str(int(forged[1]['labelled_count'])-1)
    need(rejects(forged,cert_rows), 'Mutation count was not rejected')
    forged=deepcopy(poly_rows)
    forged[0]['example_mask']='0'
    need(rejects(forged,cert_rows), 'Mutation mask was not rejected')
    forged=deepcopy(poly_rows)
    forged[0]['c6']='-500'
    need(rejects(forged,cert_rows), 'Mutation forged polynomial was not rejected')
    forged=deepcopy(poly_rows[:-1])
    need(rejects(forged,cert_rows), 'Mutation deleted row was not rejected')
    forged=deepcopy(cert_rows)
    forged[0]['labelled_count']=str(int(forged[0]['labelled_count'])+1)
    need(rejects(poly_rows,forged), 'Mutation cert count was not rejected')
    forged=deepcopy(cert_rows)
    forged[0]['c6']='-500'
    need(rejects(poly_rows,forged), 'Mutation cert polynomial was not rejected')

def main():
    if sys.flags.optimize:
        raise SystemExit('Optimization mode not permitted: run normally, not with python -O')
    with (ROOT/'polynomials.csv').open(newline='') as f: polys=list(csv.DictReader(f))
    with (ROOT/'rational_certificates.csv').open(newline='') as f: cert=list(csv.DictReader(f))
    counts,first=compute_census()
    audit_tables(polys,cert,counts,first)
    vals=certified_mass_bounds(cert)
    mutation_tests(polys,cert,counts,first)
    print('HARDENED SIX-VERTEX CENSUS PASSED')
    print('All 32768 masks re-enumerated exactly; 151 polynomials and 56 nonsingular verified')
    print('All 15848 nonsingular labeled graphs accounted for')
    print('Minimizer example mask:',vals[0][2])
    print('Sharp local B lies in:',vals[0][0],'< B <=',vals[0][1])
    print('Next-best lower bound:',vals[1][0])
    print('All tested table-forgery mutations rejected')
    print('CAUTION: this script checks graph-to-table completeness; run the separate Sturm verifier for root locations')

if __name__=='__main__':
    main()
