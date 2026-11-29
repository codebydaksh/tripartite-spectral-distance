#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Prints the complete exact term ledger of the paw bounding engine (Proposition 9) as CSV on stdout.
VERIFY.sh compares this output byte-for-byte with the frozen file engine_term_ledger.csv (referee finding M6)."""
import sys
if not __debug__: sys.exit("refusing to run under python -O")
if len(sys.argv) > 1: sys.exit("REFUSED: no arguments")
from paw_core import symbolic, engine
sy = symbolic(); tot, ledger, why = engine(200, sy["A"], sy["Jrest"])
if why is not None: sys.exit("engine failed: " + why)
names = ("s", "Q", "P", "c", "D")
print("row,source,monomial,coefficient_bound,n_exponent_after_max,Q_exponent_after_division,exact_bound_at_n200,decimal")
for i, (src, mono, coef, n2, e, val) in enumerate(ledger, 1):
    if mono is None: m = "D^2"
    elif src == "Jrest": m = "n^%d*" % mono[0] + "*".join(f"{a}^{k}" for a, k in zip(names, mono[1:]) if k) if any(mono[1:]) else "n^%d" % mono[0]
    else: m = "*".join(f"{a}^{k}" for a, k in zip(names, mono) if k) or "1"
    print(f"{i},{src},{m},{coef},{n2}/2,{e}/2,{val},{float(val):.15g}")
print(f"TOTAL,,,,,,{tot},{float(tot):.15g}")
