#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Independent exhaustive five-vertex certificate using only Python standard library.
No numeric eigensolver, graph atlas or floating point. All decisive comparisons exact.
For each nonsingular graph, find rational lower bounds on |theta2| and |theta3|
by counting the inertia of A - t I with fraction-free conceptual LDL congruence.
"""
from fractions import Fraction as Q
from collections import Counter

def need(ok, message):
    if not ok: raise RuntimeError(message)

def matrix(mask):
    A=[[Q(0) for _ in range(5)] for __ in range(5)]
    bit=0
    for i in range(5):
        for j in range(i+1,5):
            A[i][j]=A[j][i]=Q((mask>>bit)&1)
            bit+=1
    return A

def inertia(mat):
    M=[row[:] for row in mat]
    pos=neg=zero=0
    while M:
        n=len(M)
        p=next((i for i in range(n) if M[i][i]),None)
        if p is None:
            pair=next(((i,j) for i in range(n) for j in range(i+1,n) if M[i][j]),None)
            if pair is None:
                zero+=n
                break
            i,j=pair
            # Congruence: add row j to row i and column j to column i.
            for k in range(n): M[i][k]+=M[j][k]
            for k in range(n): M[k][i]+=M[k][j]
            p=i
        d=M[p][p]
        if d>0: pos+=1
        else: neg+=1
        rest=[k for k in range(n) if k!=p]
        M=[[M[a][b]-M[a][p]*M[p][b]/d for b in rest] for a in rest]
    return pos,neg,zero

def shifted(A,t):
    return [[A[i][j]-(t if i==j else 0) for j in range(5)] for i in range(5)]

def count_ge(A,t):
    p,n,z=inertia(shifted(A,t))
    return p+z

def count_le(A,t):
    p,n,z=inertia(shifted(A,t))
    return n+z

def floor_abs_eig(A,j,positive):
    # Graph max degree <= 4; all eigenvalues in [-4, 4]. Exact binary search.
    lo,hi=0,4001
    while lo+1<hi:
        k=(lo+hi)//2
        t=Q(k,1000)
        ok=(count_ge(A,t)>=j) if positive else (count_le(A,-t)>=6-j)
        if ok: lo=k
        else: hi=k
    return Q(lo,1000)

NONSINGULAR=0
BEST=None
bounds=Counter()
for mask in range(1<<10):
    A=matrix(mask)
    p,n,z=inertia(A)
    if z: continue
    NONSINGULAR+=1
    low=Q(0)
    for j in (2,3):
        positive=j<=p
        b=floor_abs_eig(A,j,positive)
        need(count_ge(A,b)>=j if positive else count_le(A,-b)>=6-j, 'Invalid bound')
        low+=b*b
    need(low>Q(59,100), f'Counterexample at {mask}: {low}')
    bounds[low]+=1
    if BEST is None or low<BEST[0]: BEST=(low,mask,(p,n,z))
need(NONSINGULAR>0,'Missing nonsingular graphs')
print('ALL LABELED FIVE-VERTEX GRAPHS CHECKED:',1<<10)
print('NONSINGULAR LABELLED FIVE-VERTEX GRAPHS:',NONSINGULAR)
print('SMALLEST CERTIFIED RATIONAL BOUND:',BEST)
print('UNIVERSAL CERTIFIED THRESHOLD: theta2^2+theta3^2 > 59/100 (EXACT)')
print('INDEPENDENT FIVE-VERTEX CERTIFICATE PASSED')
