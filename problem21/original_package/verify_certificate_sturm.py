#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Second, independent rational verifier: pure Python Fraction polynomial/Sturm arithmetic.
Does NOT use SymPy or floating point. Reads full exact root-isolation certificates.
Only depends on Python stdlib. Verify all roots, repeated-root multiplicities,
coefficient rows, sum of graph counts and the claimed rational lower bound.
"""
import csv
import sys
from fractions import Fraction as Q
from pathlib import Path

ROOT=Path(__file__).resolve().parent
if sys.flags.optimize:
    raise SystemExit('Optimized Python disables the verifier assertions; use normal mode')
zero=Q(0)

def trim(p):
    p=list(p)
    while len(p)>1 and p[-1]==0: p.pop()
    return p

def derivative(p):
    return trim([Q(i)*p[i] for i in range(1,len(p))] or [zero])

def evaluate(p, x):
    acc=zero
    for c in p[::-1]: acc=acc*x+c
    return acc

def divide(a,b):
    a=trim(a); b=trim(b)
    assert b != [zero]
    q=[zero]*max(1,len(a)-len(b)+1)
    while a != [zero] and len(a)>=len(b):
        d=len(a)-len(b)
        v=a[-1]/b[-1]
        q[d]=v
        for i,bi in enumerate(b):a[i+d]-=v*bi
        a=trim(a)
    return trim(q),a

def monic(p):
    return [v/p[-1] for v in p]

def gcd(a,b):
    a=trim(a);b=trim(b)
    while b != [zero]:
        _,r=divide(a,b);a,b=b,r
    return monic(a)

def squarefree_layers(p):
    """p roots appear in 1 layer for each unit of algebraic multiplicity."""
    layers=[]
    while len(p)>1:
        d=derivative(p)
        g=gcd(p,d)
        s,r=divide(p,g)
        assert r==[zero]
        assert len(s)>1 and gcd(s,derivative(s))==[Q(1)]
        layers.append(monic(s))
        p=g
    return layers

def sturm_seq(squarefree):
    a=trim(squarefree);b=derivative(a)
    seq=[a,b]
    while b != [zero]:
        _,rem=divide(a,b)
        if rem==[zero]:break
        c=[-v for v in rem]
        # Positive normalization only, preserves sign of Sturm polynomials.
        scale=abs(c[-1])
        c=[v/scale for v in c]
        seq.append(c)
        a,b=b,c
    return seq

def variation(seq,x):
    signs=[]
    for p in seq:
        y=evaluate(p,x)
        if y: signs.append(1 if y>0 else -1)
    return sum(x!=y for x,y in zip(signs,signs[1:]))

def root_count(layers,lo,hi):
    num=0
    if lo==hi:
        for poly in layers:
            if evaluate(poly,lo)==0:num+=1
    else:
        for poly in layers:
            assert evaluate(poly,lo)!=0 and evaluate(poly,hi)!=0
            sturm=sturm_seq(poly)
            num+=variation(sturm,lo)-variation(sturm,hi)
    return num

def lb_from_intervals(intervals):
    max0=lambda x: max(x,zero)
    return max0(intervals[1][0])**2 + max0(intervals[2][0])**2 + max0(-intervals[3][1])**2

def main():
    rows=list(csv.DictReader((ROOT/'polynomials.csv').open()))
    cert=list(csv.DictReader((ROOT/'rational_certificates.csv').open()))
    assert len(rows)==151 and sum(int(r['labelled_count']) for r in rows)==32768
    by_co={tuple(int(r['c'+str(j)]) for j in range(1,7)):r for r in rows}
    assert len(by_co)==151
    assert len(cert)==56
    assert {tuple(int(r['c'+str(j)]) for j in range(1,7)) for r in cert}=={co for co in by_co if co[-1]!=0}
    lowest=None; lowest_mask=None
    for row in cert:
        co=tuple(int(row['c'+str(j)]) for j in range(1,7))
        assert int(row['labelled_count'])==int(by_co[co]['labelled_count'])
        assert int(row['example_mask'])==int(by_co[co]['example_mask'])
        polynomial=trim([Q(z) for z in tuple(co[::-1])+(1,)])
        assert len(polynomial)==7
        layers=squarefree_layers(polynomial)
        assert sum(len(layer)-1 for layer in layers)==6
        intervals=[(Q(row[f'lambda{j}_lower']),Q(row[f'lambda{j}_upper'])) for j in range(1,7)]
        assert all(lo<=hi for lo,hi in intervals)
        for left,right in zip(intervals,intervals[1:]):
            assert left==right or left[0]>right[1],(co,left,right)
        groups={}
        for interval in intervals:groups[interval]=groups.get(interval,0)+1
        for (lo,hi),n in groups.items():
            assert root_count(layers,lo,hi)==n,(co,lo,hi,n)
        bound=lb_from_intervals(intervals)
        assert bound==Q(row['rational_lower_bound'])
        assert bound>Q(3,4)
        if lowest is None or bound<lowest:
            lowest=bound;lowest_mask=int(row['example_mask'])
    assert lowest==Q(2707236820127609,3424916949384100)
    assert lowest_mask==703
    print('INDEPENDENT STURM VERIFICATION PASSED')
    print('exact rational polynomials=151; nonsingular=56; real roots certified per polynomial=6')
    print('minimum exact certified rational bound=',lowest,'=',float(lowest))
    print('No floating point, external packages, or unproven polynomial roots used for verification.')

if __name__ == "__main__":
    main()
