# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
# FLOATING-POINT EXPLORATION ONLY (not part of the proof).
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import numpy as np, sys
from lib import sig_from_ev, quot, P, T, hn
for n in [int(v) for v in sys.argv[1:]]:
    N=3*n; sH=hn(n)
    a,b,c=np.meshgrid(*[np.arange(1,N+1)]*3,indexing='ij'); m=(a<=b)&(b<=c)&(a+b+c<=N)
    S=np.stack([a[m],b[m],c[m]],1).astype(float)
    isK=(S==n).all(1); st=sig_from_ev(np.linalg.eigvalsh(quot(T,S)),n); st[isK]=9
    best=(1e9,None)
    for w in range(1,N):
        x,y,z=np.meshgrid(*[np.arange(1,N+1)]*3,indexing='ij'); m=(x<=y)&(x+y+z+w<=N)
        S2=np.stack([x[m],y[m],z[m],np.full(m.sum(),w)],1).astype(float)
        sp=sig_from_ev(np.linalg.eigvalsh(quot(P,S2)),n)
        isH=(S2==[n,n,n-1,1]).all(1); sp[isH]=9
        if sp.size==0: continue
        i=np.argmin(sp)
        if sp[i]<best[0]: best=(sp[i],tuple(S2[i].astype(int)))
    i=np.argmin(st)
    print(n, "sH=%.6f"%sH, "TRI min margin %.5f at %s"%(st[i]-sH,tuple(S[i].astype(int))), "PAW min margin %.5f at %s"%(best[0]-sH,best[1]), flush=True)
