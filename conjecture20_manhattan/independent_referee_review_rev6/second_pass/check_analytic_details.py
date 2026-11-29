#!/usr/bin/env python3
"""Exact supplementary algebra and scalar inequalities. No numerical decision."""
import sys
if sys.flags.optimize: raise SystemExit('no -O')
from fractions import Fraction as F
import sympy as sp
n,t=sp.symbols('n t'); c=t**3-n*t*t-(2*n*n-n-1)*t+n*n-n
assert sp.expand(c.subs(t,-n)+2*n)==0
assert sp.expand(c.subs(t,sp.Rational(1,2))-(sp.Rational(5,8)-3*n/4))==0
assert sp.expand(c.subs(t,2*n-sp.Rational(1,2))-(14*n-5)/8)==0
p=sp.cancel(n**3*c.subs(t,2*n-sp.Rational(1,2)-1/(3*n)))
assert sp.expand(p-(-n**4/4+17*n**3/24-n*n/36-n/6-sp.Rational(1,27)))==0
assert all(a<0 for a in sp.Poly(p.subs(n,n+3),n).all_coeffs())
# Prop5: Q mod 3 is a square, so Q != 2. Exact rational upper bound at n=3.
assert all((a*a+a*b+b*b-(a-b)**2)%3==0 for a in range(3) for b in range(3))
T=F(11,9); rho=F(385,1000); r=F(7818,10000)
assert rho*rho>=F(4,27) and r*r>=T/2
assert T*T+8*rho*r+T**3/72 <4
assert F(4,3)>(1+F(2,27))**2
# Inertias, quartic and resolvent pair-sum factorization.
B=sp.Matrix([[0,1,1,0],[1,0,1,0],[1,1,0,1],[0,0,1,0]])
assert B.det()==1 and sp.trace(B)==0
x,y,z,w=sp.symbols('x y z w'); M=sp.diag(x,y,z,w)*B
m=x*y+z*(x+y+w); R=x*y*z
assert sp.expand(M.charpoly(t).as_expr()-(t**4-m*t*t-2*R*t+R*w))==0
l1,l2,v1,X=sp.symbols('l1 l2 v1 X');v2=-l1-l2-v1
roots=[l1,l2,v1,v2];e2=sum(roots[i]*roots[j] for i in range(4) for j in range(i+1,4));e3=sum(roots[i]*roots[j]*roots[k] for i in range(4) for j in range(i+1,4) for k in range(j+1,4));e4=sp.prod(roots)
phi=X**2*(X**2+e2)**2-4*e4*X**2-e3**2
assert sp.expand(phi-sp.prod(X**2-(l1+a)**2 for a in (l2,v1,v2)))==0
# Prop8 endpoint value; monotonic from T*(1+2T/(2n-3T)).
T4=F(7,6);assert T4*(8-T4)/(8-3*T4)==F(287,162)<2
# Prop9 density rearrangement.
Q,c0=sp.symbols('Q c');Tn=1+sp.Rational(2,3)/n
assert sp.expand(sp.Rational(3,4)*(2*n-Tn/2)**2-(3*n*n-n-Q+2*c0-1)-(Q-2*c0-n/2+3*Tn*Tn/16))==0
assert F(11548,10000)**2>=F(4,3) and F(385,1000)**2>=F(4,27)
# conservative rational domain check at n=200, ratio decreases analytically.
K=F(11548,10000); assert F(101,10)**2>K*K+100
assert (K+F(101,10))**2<140
assert 144*199**4<2**63
print('PASS exact Lemma 2 signs, Proposition 5 endpoint inequalities and congruence, paw quotient/inertia and resolvent factorization, Proposition 8 endpoint, Proposition 9 density algebra/domain and int64 safety.')
