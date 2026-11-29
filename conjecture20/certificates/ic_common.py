# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Shared helpers for the second-method checkers. Correctness checks use need(), never `assert`,
and every script refuses to run under `python -O`."""
import sys
from fractions import Fraction as Fr
if sys.flags.optimize:
    raise SystemExit("refusing to run under python -O")
def need(cond, msg):
    if not cond:
        print("CHECK FAILED:", msg); raise SystemExit(1)
