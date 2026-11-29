# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
# FLOATING-POINT EXPLORATION ONLY (not part of the proof).
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
import numpy as np, sys, itertools
def sig_from_ev(ev, n):
    # ev: array (...,k) nonzero eigenvalues of quotient; rest zeros. sorted desc
    ev = np.sort(ev, axis=-1)[..., ::-1]
    pos = np.where(ev > 1e-12, ev, 0); neg = np.where(ev < -1e-12, ev, 0)
    # tripartite/paw: at most 2 pos, 2 neg
    l1 = pos[...,0]; l2 = pos[...,1] if ev.shape[-1]>3 else 0*l1
    negs = np.sort(neg, axis=-1)            # ascending: most negative first
    nu2 = negs[...,0]; nu1 = negs[...,1]
    return np.abs(l1-2*n) + np.abs(l2) + np.abs(nu1+n) + np.abs(nu2+n)
def quot(Aadj, sizes):
    s = np.sqrt(sizes)
    return Aadj[None]*s[:,:,None]*s[:,None,:]
P = np.array([[0,1,1,0],[1,0,1,0],[1,1,0,1],[0,0,1,0]],float)  # X,Y,Z,W ; W adj Z
T = np.array([[0,1,1],[1,0,1],[1,1,0]],float)
def hn(n):
    s=np.array([[n,n,n-1,1]],float); return sig_from_ev(np.linalg.eigvalsh(quot(P,s)),n)[0]
