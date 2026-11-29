# Independent finite-range enumeration. Floats propose brackets only; exact integer signs certify all simple roots.
# SymPy rational root isolation is used for repeated-root fallback. NumPy int64 filtering is safe for n <=199:
# m <=3*n*n, so both sides of the edge test are below 144*199**4 < 2**63.
import sys
if sys.flags.optimize:
    raise SystemExit('Do not run with python -O')
import numpy as np
from fractions import Fraction as F
from itertools import product
import time
start=time.time(); cnt=surv=0; minmargin=None; who=None; scale=10**8
# for any rational endpoint r/k, quartic sign using integer arithmetic
# root brackets proposed via float and certified by alternating signs

def cert(n,x,y,z,w):
    global minmargin,who
    m=x*y+z*(x+y+w);R=x*y*z
    # quotient symmetric 4x4
    a=np.zeros((4,4));v=[x,y,z,w]
    for i,j in [(0,1),(0,2),(1,2),(2,3)]: a[i,j]=a[j,i]=np.sqrt(v[i]*v[j])
    rr=np.linalg.eigvalsh(a)
    bounds=[(int(np.floor(r*scale))-1,int(np.ceil(r*scale))+1) for r in rr]
    def q(t):return t**4-m*t*t*scale**2-2*R*t*scale**3+R*w*scale**4
    # repeated roots? paw positive sizes gives four distinct except maybe negative equal? check
    if not all(q(l)*q(h)<0 for l,h in bounds) or not all(bounds[i][1]<bounds[i+1][0] for i in range(3)):
        # Exact repeated-root fallback; no floating point accepted as certificate.
        import sympy as sp
        t=sp.symbols('t'); pol=sp.Poly(t**4-m*t*t-2*R*t+R*w,t)
        iv=pol.intervals(eps=sp.Rational(1,scale)); bounds=[]
        for (lo,hi),mult in iv:
            bounds.extend([(int(sp.floor(lo*scale)),int(sp.ceiling(hi*scale)))]*mult)
        assert len(bounds)==4
    def dist(b,t):
        l,h=b; t*=scale; return max(l-t,t-h,0)
    lb=sum(dist(b,t) for b,t in zip(bounds,[-n,-n,0,2*n]))
    margin=F(lb,scale)-1-F(2,3*n)
    if margin<0:raise ValueError(('counterexample',n,x,y,z,w,rr,margin))
    if minmargin is None or margin<minmargin:minmargin=margin;who=(n,x,y,z,w)
for n in range(3,200):
    for z in range(1,3*n-2):
        s=3*n-1-z
        x=np.arange(1,s//2+1,dtype=np.int64);y=s-x
        m=x*y+z*(s+1)
        mask=(48*m*n*n >= (12*n*n-3*n-2)**2)
        cnt+=len(x)
        for xx,yy in zip(x[mask],y[mask]):
            if (int(xx),int(yy),z)==(n,n,n-1):continue
            surv+=1;cert(n,int(xx),int(yy),z,1)
print('finite counts incl Hn',cnt,'excluding Hn',cnt-197,'survivors excluding Hn',surv,'min',float(minmargin),who,'seconds',time.time()-start)
# n=3 all w,t, excluding Hn. repeat negative eigen roots may coincide? test
count3=0
for x in range(1,7):
 for y in range(x,7):
  for z in range(1,7):
   for w in range(1,7):
    if x+y+z+w>9 or (x,y,z,w)==(3,3,2,1):continue
    count3+=1;cert(3,x,y,z,w)
assert cnt==5895545 and surv==19000 and count3==79
assert minmargin>F(8247,10000)
print('n3 all',count3,'min',float(minmargin),who)
print('INDEPENDENT FINITE PAW CERTIFICATION PASSED')
