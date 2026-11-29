# Independent referee reconstruction from the supplied manuscript, not the author's engine().
# SymPy exact symbolic algebra, fractions.Fraction exact arithmetic.
import sys
if sys.flags.optimize:
    raise SystemExit('Do not run with python -O')
import sympy as v
n,s,Q,c,P,D,u=v.symbols('n s Q c P D u'); x=v.symbols('x'); T=1+v.Rational(2,3)/n
f=x**3-(3*n*n-Q)*x-2*(n**3-n*Q+P)
# modulo I
I=12*n*u-3*u*u-D**2-4*Q
II=n*(3*D**2-3*u*u-4*Q)+8*P-D**2*u+u**3
print('II identity modulo I',v.factor(II+4*f.subs(x,2*n-u)))
cc=x**3-n*x*x-(2*n*n-n-1)*x+n*n-n
print('c values', [v.factor(cc.subs(x,t)) for t in [-n,0,v.Rational(1,2),2*n-v.Rational(1,2)-1/(3*n)]])
S=2*n-s;m=3*n*n-n-Q+2*c-1;R=n**3-n*n-n*Q+n*c+P-c*c+Q
J=S*D**2-S*(2*m-S*S)+4*R;phi=S*S*(S*S-m)**2-4*R*S*S-4*R*R
expected_j = (2*n-s)*D**2+6*n*s**2-2*n*s+4*n-4*n*c-2*Q*s-2*s+4*c*s-s**3+4*P-4*c**2+4*Q-6*n**2*s
assert v.expand(J-expected_j)==0
print('J',v.expand(J))
G=v.Poly(phi-6*n**3*J,n)
expected = [
 s**6-4*s**4*c+2*s**4*Q-4*c**4+8*s**2*c**2-4*s**2*Q*c+s**2*Q**2+2*s**4+8*P*c**2+8*Q*c**2-4*s**2*c-4*s**2*P-2*s**2*Q-4*P**2-8*Q*P-4*Q**2+s**2,
 -12*s**5+32*s**3*c-16*s**3*Q+2*s**4+8*c**3-8*Q*c**2-32*s*c**2+16*s*Q*c-4*s*Q**2-8*s**2*c+6*s**2*Q-16*s**3-8*P*c-8*Q*c+8*Q*P+8*Q**2+16*s*c+16*s*P+8*s*Q+2*s**2-4*s,
 54*s**4-84*s**2*c+42*s**2*Q-16*s**3+20*c**2-8*Q*c+32*s*c-24*s*Q+47*s**2-16*c-8*P-8*s+4,
 6*s*D**2-106*s**3+32*c**2+56*s*c-28*s*Q+38*s**2-24*c-32*P-16*Q-48*s+8,
 16*Q-12*D**2-12*s+69*s**2]
assert G.degree()==4
for i,e in enumerate(expected):assert v.expand(G.nth(i)-e)==0, i
print('J and all Appendix coefficients verified exactly.')
for (p,),co in G.terms():print('G n^',p,co)
print('prop5 n3 bound',v.N((T*T+16/v.sqrt(27)*v.sqrt(3*T/(2*n))+T**3/(24*n)).subs(n,3),16))
# exact bound with sqrt Q <= rational, max over Q range via Q^k. sqrt(140) <12, use exact bound 12 (conservative) if fractional.
from fractions import Fraction as F
b=F(301,300); C=F(5774,5000); E=F(77,200)
# term bound for polynomial divided Q n^den. s crude b. use Q^power at Q=1 if exponent <=0, or (.7n)^power.
# for positive half integral powers, use Q <= .7n and sqrt(.7n) <= sqrt(.7*200) * sqrt(n/200), with sqrt(140)<12
# evaluate max at 200, monotonic in n when exponent <= 0.
def bound(expr,den,verbose=False):
    total=F(0)
    for (a,h,j,k,l),coef in v.Poly(expr,s,D,c,P,Q).terms():
        for (i,),num in v.Poly(coef,n).terms():
            power2=j+3*k+2*l-2
            exp=F(max(0,power2),2)+i-den
            assert exp<=0,(a,h,j,k,l,i,den,exp)
            qfac=F(1) if power2<=0 else F(140)**(power2//2)*(F(11833,1000) if power2%2 else 1)
            val=abs(F(num))*b**(a+h)*C**j*E**k*qfac*F(200)**(i-den)
            total+=val
            if verbose:print((a,h,j,k,l,i),exp,float(val))
    return total
# J eq right side = J + 6n²s, s itself bounded crude on RHS
jrhs=v.expand(J+6*n*n*s)
parts=[12*b*b,2*bound(jrhs,2)] + [bound(G.nth(i),4-i) for i in [3,2,1,0]]
print('bounds',[(str(x),float(x)) for x in parts]);assert F(11833,1000)**2 > 140
assert C*C > F(4,3) and 27*E*E > 4
assert sum(parts) < F(1495,100) < 16
print('TOTAL',sum(parts),float(sum(parts)))
print('INDEPENDENT TAIL BOUND PASSED (conditional on manuscript domain).')
