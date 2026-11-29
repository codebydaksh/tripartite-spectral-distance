#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Library for the paw family (Manhattan case). No checks run on import.
The bounding logic of engine() is unchanged from rev6 (checks/original_rev6/step3_paw.py, audited by the
independent referee: 76 terms, exact total 14.946479791952074...); rev7 only adds the per-term ledger."""
import sys, math
if not __debug__: sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from exact import MP, eigen_intervals

T = lambda n: 1 + Fr(2, 3*n)
KC = Fr(11548, 10000)          # |c| <= KC sqrt(Q)      (KC^2 >= 4/3)
RHO = Fr(3850, 10000)          # |P| <= RHO Q^{3/2}     (RHO^2 >= 4/27)
ALPHA = Fr(7, 10)              # Q <= ALPHA n for n >= N0

def symbolic():
    """Return the exact polynomials used by the paw argument (w = 1, t = 0)."""
    NV = 6; n_, s_, Q_, P_, c_, D_ = [MP.var(i, NV) for i in range(NV)]
    M = 3*n_*n_ - n_ - Q_ + 2*c_ - 1; R = n_**3 - n_*n_ - n_*Q_ + n_*c_ + P_ - c_*c_ + Q_; S = 2*n_ - s_
    phi = S*S*(S*S - M)**2 - 4*R*S*S - 4*R*R
    J = S*D_*D_ - S*(2*M - S*S) + 4*R
    G = phi - 6*n_**3*J
    A = {}
    for k, v in G.t.items(): A.setdefault(k[0], {})[k[1:]] = v
    Jrest = J + 6*n_*n_*s_
    return dict(vars=(n_, s_, Q_, P_, c_, D_), M=M, R=R, phi=phi, J=J, G=G, A=A, Jrest=Jrest)

def ub_pow(xv, h2):
    """Rational strict upper bound of xv^(h2/2) for rational xv > 0 (same as rev6)."""
    assert xv > 0
    num = xv**h2 if h2 >= 0 else 1/(xv**(-h2))
    p, q = num.numerator, num.denominator; S_ = 10**12
    r = math.isqrt(p*S_*S_//q) + 1
    return Fr(r, S_)

def engine(N0, A, Jrest):
    """Exact upper bound, valid for every n >= N0, of RHS/Q in
       16Q <= 12D^2 + 12|s| + |A3|/n + |A2|/n^2 + |A1|/n^3 + |A0|/n^4  over 1 <= Q <= ALPHA*n.
    Returns (total, ledger, error). ledger rows: (source, monomial, coef, n_exp2, q_exp2, value)."""
    t0 = T(N0)
    rhs = (KC + ub_pow(KC*KC + Fr(N0, 2), 1))**2
    if rhs > ALPHA*N0: return None, [], "alpha"
    terms = []
    for p in (3, 2, 1, 0):
        for k, v in A.get(p, {}).items():
            i_s, j_Q, k_P, l_c, m_D = k
            coef = abs(v) * t0**(i_s+m_D) * RHO**k_P * KC**l_c
            terms.append((f"A{p}", k, coef, -2*(4-p), 2*j_Q + 3*k_P + l_c))
    terms.append(("12D^2", None, 12*t0*t0, 0, 0))
    for k, v in Jrest.t.items():
        e_n, i_s, j_Q, k_P, l_c, m_D = k
        coef = 2*abs(v) * t0**(i_s+m_D) * RHO**k_P * KC**l_c     # 12/6 = 2
        terms.append(("Jrest", k, coef, 2*(e_n-2), 2*j_Q + 3*k_P + l_c))
    total = Fr(0); ledger = []
    for src, mono, coef, n2, q2 in terms:
        e = q2 - 2
        if e <= 0:
            nexp2 = n2
            val = coef * (ub_pow(Fr(N0), nexp2) if nexp2 != 0 else 1)
        else:
            nexp2 = n2 + e
            val = coef * ub_pow(ALPHA, e) * (ub_pow(Fr(N0), nexp2) if nexp2 != 0 else 1)
        if nexp2 > 0: return None, ledger, f"term grows in n: {src} {mono}"
        total += val
        ledger.append((src, mono, coef, nexp2, e, val))
    return total, ledger, None

def sigma_lb(x, y, z, w, n, width=Fr(1, 10**9)):
    """Exact lower bound of sigma_1(K_{n,n,n}, paw(x,y,z,w) u tK1) from root enclosures."""
    m = x*y + z*(x+y+w); R = x*y*z
    ivs = eigen_intervals([R*w, -2*R, -m, 0, 1], width)          # descending: l1, l2, v1, v2
    def dist(iv, t): return max(Fr(0), iv[0]-t, t-iv[1])
    return sum(dist(iv, t) for iv, t in zip(ivs, [2*n, 0, -n, -n]))

def turan_keep(m, n):
    """Exact integer form of 4m >= 3(2n - T/2)^2  (graphs failing it have lambda1 < 2n - T/2, sigma > T)."""
    return 48*m*n*n >= (12*n*n - 3*n - 2)**2

def w1_count(n):
    """Independent closed form: #{x<=y, z>=1 : x+y+z = 3n-1} = sum_{s=2}^{3n-2} floor(s/2) = floor((3n-2)^2/4)."""
    return (3*n - 2)**2 // 4
