#!/usr/bin/env python3
"""Additional independent exact check of ALL small paws (no edge-count filter).
Import runs the independent main finite enumeration first."""
import check_finite_paws as c
counts={}
for n in range(3,9):
    N=3*n; count=0
    for x in range(1,N-2):
        for y in range(x,N-2):
            for z in range(1,N-x-y):
                for w in range(1,N-x-y-z+1):
                    if (x,y,z,w)==(n,n,n-1,1): continue
                    c.cert(n,x,y,z,w); count+=1
    counts[n]=count
assert counts=={3:79,4:294,5:783,6:1715,7:3299,8:5785}
print('All small paw configurations certified (no density filter):',counts,'total',sum(counts.values()))
print('Minimum certified margin among this check and previous survivors:',c.minmargin,float(c.minmargin),c.who)
