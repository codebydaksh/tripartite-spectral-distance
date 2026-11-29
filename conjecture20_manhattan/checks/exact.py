# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Small exact-arithmetic toolkit (stdlib only), written for this audit.

Univariate polynomials: lists of Fractions/ints, index = degree.
Multivariate polynomials: dict {exponent tuple: Fraction}.
Sturm sequences give exact real-root counts on half-open intervals (a, b].
No floating point is used in any decision made by these functions.
"""
import sys as _sys
if not __debug__: _sys.exit("refusing to run under python -O")
from fractions import Fraction as Fr
from itertools import product

# ---------------- univariate ----------------
def trim(p):
    p = list(p)
    while p and p[-1] == 0:
        p.pop()
    return p

def padd(a, b):
    n = max(len(a), len(b))
    return trim([(a[i] if i < len(a) else 0) + (b[i] if i < len(b) else 0) for i in range(n)])

def pneg(a):
    return [-c for c in a]

def psub(a, b):
    return padd(a, pneg(b))

def pmul(a, b):
    if not a or not b:
        return []
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == 0:
            continue
        for j, y in enumerate(b):
            r[i + j] += x * y
    return trim(r)

def pdivmod(a, b):
    a = [Fr(c) for c in trim(a)]
    b = [Fr(c) for c in trim(b)]
    if not b:
        raise ZeroDivisionError
    q = [Fr(0)] * max(len(a) - len(b) + 1, 1)
    while len(a) >= len(b) and a:
        c = a[-1] / b[-1]
        d = len(a) - len(b)
        q[d] = c
        for i, y in enumerate(b):
            a[i + d] -= c * y
        a = trim(a)
    return trim(q), a

def peval(p, x):
    r = 0
    for c in reversed(p):
        r = r * x + c
    return r

def pderiv(p):
    return trim([i * p[i] for i in range(1, len(p))])

def sign(x):
    return (x > 0) - (x < 0)

def sturm_seq(p):
    p = trim(p)
    seq = [p, pderiv(p)]
    while seq[-1] and len(seq[-1]) > 1:
        _, r = pdivmod(seq[-2], seq[-1])
        if not r:
            break
        seq.append(pneg(r))
    return seq

def sign_changes(seq, x):
    s = [sign(peval(q, x)) for q in seq]
    s = [v for v in s if v != 0]
    return sum(1 for i in range(len(s) - 1) if s[i] != s[i + 1])

def squarefree(p):
    """p / gcd(p, p')  (exact)."""
    a, b = trim(p), pderiv(p)
    while b:
        _, r = pdivmod(a, b)
        a, b = b, r
    g = a
    if len(g) <= 1:
        return [Fr(c) for c in p]
    q, r = pdivmod(p, g)
    assert not r
    return q

def count_roots(seq, a, b):
    """Number of distinct real roots in (a, b] (requires p(a) != 0 for exactness of convention)."""
    return sign_changes(seq, a) - sign_changes(seq, b)

def cauchy_bound(p):
    p = trim(p)
    lc = abs(Fr(p[-1]))
    return 1 + max(abs(Fr(c)) / lc for c in p[:-1]) if len(p) > 1 else Fr(1)

def isolate_roots(p, width=Fr(1, 10**12)):
    """Return sorted list of disjoint intervals (a,b] each containing exactly one distinct real root,
    with b-a <= width (or degenerate exact rational roots returned as (r,r)). Exact."""
    sf = squarefree([Fr(c) for c in p])
    seq = sturm_seq(sf)
    B = cauchy_bound(sf)
    out = []
    stack = [(-B, B)]
    while stack:
        a, b = stack.pop()
        c = count_roots(seq, a, b)
        if c == 0:
            continue
        if c == 1 and b - a <= width:
            out.append((a, b))
            continue
        m = (a + b) / 2
        if peval(sf, m) == 0:
            out.append((m, m))
            # split around exact root
            eps = (b - a) / 1024
            while count_roots(seq, m - eps, m + eps) != 1 or peval(sf, m - eps) == 0 or peval(sf, m + eps) == 0:
                eps /= 2
            stack.append((a, m - eps))
            stack.append((m + eps, b))
            continue
        stack.append((a, m))
        stack.append((m, b))
    out.sort()
    return out, sf

def charpoly_int(M):
    """Characteristic polynomial det(xI - M) of an integer/rational matrix (Faddeev-LeVerrier, exact)."""
    n = len(M)
    M = [[Fr(v) for v in row] for row in M]
    I = [[Fr(int(i == j)) for j in range(n)] for i in range(n)]
    coeffs = [Fr(1)]
    Mk = [row[:] for row in I]
    ck = Fr(1)
    cs = [Fr(1)]
    AM = [[Fr(0)] * n for _ in range(n)]
    for k in range(1, n + 1):
        # AM = M * Mk
        AM = [[sum(M[i][t] * Mk[t][j] for t in range(n)) for j in range(n)] for i in range(n)]
        ck = -sum(AM[i][i] for i in range(n)) / k
        cs.append(ck)
        Mk = [[AM[i][j] + (ck if i == j else 0) for j in range(n)] for i in range(n)]
    # cs[k] is coefficient of x^{n-k}
    return [cs[n - d] for d in range(n + 1)]

# ---------------- multivariate ----------------
class MP:
    """Multivariate polynomial over Fractions, variables given by index."""
    __slots__ = ("t", "nv")
    def __init__(self, terms, nv):
        self.t = {k: Fr(v) for k, v in terms.items() if v != 0}
        self.nv = nv
    @staticmethod
    def const(c, nv):
        return MP({(0,) * nv: c}, nv)
    @staticmethod
    def var(i, nv):
        e = [0] * nv; e[i] = 1
        return MP({tuple(e): 1}, nv)
    def _coerce(self, o):
        return o if isinstance(o, MP) else MP.const(o, self.nv)
    def __add__(self, o):
        o = self._coerce(o); r = dict(self.t)
        for k, v in o.t.items():
            r[k] = r.get(k, 0) + v
        return MP(r, self.nv)
    __radd__ = __add__
    def __neg__(self):
        return MP({k: -v for k, v in self.t.items()}, self.nv)
    def __sub__(self, o):
        return self + (-self._coerce(o))
    def __rsub__(self, o):
        return self._coerce(o) - self
    def __mul__(self, o):
        o = self._coerce(o); r = {}
        for k1, v1 in self.t.items():
            for k2, v2 in o.t.items():
                k = tuple(a + b for a, b in zip(k1, k2))
                r[k] = r.get(k, 0) + v1 * v2
        return MP(r, self.nv)
    __rmul__ = __mul__
    def __pow__(self, e):
        r = MP.const(1, self.nv)
        for _ in range(e):
            r = r * self
        return r
    def is_zero(self):
        return not self.t
    def subs(self, vals):
        """Evaluate at a tuple of exact values (None keeps the variable)."""
        r = {}
        for k, v in self.t.items():
            c = v; ne = []
            for i, (e, x) in enumerate(zip(k, vals)):
                if x is None:
                    ne.append(e)
                else:
                    c *= Fr(x) ** e; ne.append(0)
            ne = tuple(ne)
            r[ne] = r.get(ne, 0) + c
        return MP(r, self.nv)
    def value(self, vals):
        s = Fr(0)
        for k, v in self.t.items():
            c = v
            for e, x in zip(k, vals):
                if e:
                    c *= x ** e
            s += c
        return s

def pgcd(a, b):
    a, b = trim([Fr(c) for c in a]), trim([Fr(c) for c in b])
    while b:
        _, r = pdivmod(a, b)
        a, b = b, r
    return [c / a[-1] for c in a] if a else a

def yun(p):
    """Squarefree factorisation p = c * prod f_k^k ; returns list of (f_k, k) with deg f_k >= 1."""
    p = [Fr(c) for c in trim(p)]
    out = []
    a0 = pgcd(p, pderiv(p))
    b1, _ = pdivmod(p, a0)
    c1, _ = pdivmod(pderiv(p), a0)
    d1 = psub(c1, pderiv(b1))
    k = 1
    b, d = b1, d1
    while len(b) > 1:
        a = pgcd(b, d)
        if len(a) > 1:
            out.append((a, k))
        b, _ = pdivmod(b, a)
        c, _ = pdivmod(d, a)
        d = psub(c, pderiv(b))
        k += 1
    return out

def eigen_intervals(p, width=Fr(1, 10**12)):
    """All real roots of p with multiplicity, as a list of intervals sorted DESCENDING by value.
    A nondegenerate interval (a,b) contains its root in the OPEN interval (isolate_roots checks every
    bisection midpoint exactly, so endpoints are never roots); a degenerate (r,r) is an exact root.
    rev7 hardening (referee finding V3): roots of different square-free factors are isolated separately,
    so their enclosures could overlap if two roots are closer than `width`. We now VERIFY that all
    enclosures are pairwise disjoint (hi_i <= lo_{i+1} after sorting) and refine the width until they
    are; distinct Yun factors are coprime, so their roots are distinct and refinement terminates."""
    facs = yun(p)
    deg = len(trim(p)) - 1
    w = Fr(width)
    for _ in range(200):
        items = []
        for idx, (f, k) in enumerate(facs):
            ivs, _ = isolate_roots(f, w)
            assert len(ivs) == len(f) - 1, "non-real roots present"
            items += [(iv, idx, k) for iv in ivs]
        items.sort(key=lambda t: (t[0][0], t[0][1]))
        if all(items[i][0][1] <= items[i + 1][0][0] for i in range(len(items) - 1)):
            break
        w = w / 1024
    else:
        raise AssertionError("could not separate root enclosures")
    res = []
    for iv, idx, k in reversed(items):
        res += [iv] * k
    assert len(res) == deg
    return res

def sq_lb(iv):
    a, b = iv
    if a >= 0: return a * a
    if b <= 0: return b * b
    return Fr(0)

def pos_sq_lb(iv):
    a, b = iv
    return a * a if a > 0 else Fr(0)

def neg_sq_lb(iv):
    a, b = iv
    return b * b if b < 0 else Fr(0)

def blowup_spectrum(B, w, width=Fr(1, 10**12)):
    """Eigenvalue intervals (descending, with multiplicity) of the blow-up R(w) of a graph with
    adjacency B (list of lists) and class sizes w: nonzero eigenvalues = those of DB, plus zeros.
    Returns (pos, nzero, neg): pos/neg lists of intervals (descending), nzero = exact count of zeros."""
    k = len(B)
    DB = [[w[i] * B[i][j] for j in range(k)] for i in range(k)]
    cp = charpoly_int(DB)
    z = 0
    while cp and cp[0] == 0:
        cp = cp[1:]; z += 1
    ivs = eigen_intervals(cp, width) if len(cp) > 1 else []
    pos = [iv for iv in ivs if iv[0] >= 0]
    neg = [iv for iv in ivs if iv[1] <= 0]
    assert len(pos) + len(neg) == len(ivs), "interval straddles 0"
    assert all(iv[0] > 0 or iv[1] > 0 for iv in pos)
    nz = z + (sum(w) - k)
    return pos, nz, neg
