#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""(1) Per-n comparison of the paw certificate table with the DIRECT (x,y,z) coverage counts of ic3 (C++):
    every n in 20..1500 present exactly once, counts equal, all certified, schema valid.
(2) Second certificate METHOD (Sylvester inertia, ic2's checker) on: every member for n = 20..23, the
    members at the edge of the necessary-condition region for every 50th n, and 1500 random members."""
import sys, csv, random, math
from fractions import Fraction as Fr
from ic_common import need
import numpy as np
sys.argv = sys.argv[:1]
tab = list(csv.DictReader(open(sys.argv[0].rsplit('/',1)[0] + '/../certificates/paw_certificates_n20_1500.csv' if '/' in sys.argv[0] else '../certificates/paw_certificates_n20_1500.csv')))
ns = [int(r["n"]) for r in tab]
need(ns == list(range(20, 1501)), "rows must be n = 20..1500 exactly once, in order")
for r in tab:
    need(len(r["sha256_members"]) == 64 and r["survivors_excl_Hn"] == r["certified"], f"row {r['n']}")
ref = {int(a): int(b) for a, b in (l.split() for l in open((sys.argv[0].rsplit('/',1)[0] + '/' if '/' in sys.argv[0] else '') + 'ic3_counts_n20_1500.txt'))}
need(all(ref[int(r["n"])] == int(r["survivors_excl_Hn"]) for r in tab), "per-n counts differ from direct enumeration")
print("per-n survivor counts identical to direct enumeration for all 1481 values of n; total", sum(ref.values()))
# ---- second method (inertia) ----
import importlib.util
spec = importlib.util.spec_from_file_location("ic2", (sys.argv[0].rsplit('/',1)[0] + '/' if '/' in sys.argv[0] else '') + "ic2_small_n_domain_and_inertia.py")
full = open(spec.origin).read()
head = full.split("# ---------- (a) domain size ----------")[0]
inert = full.split("# ---------- (c) inertia certificates ----------")[1].split("rows_out = []")[0]
G = {}; exec(head + inert, G)          # import the inertia helpers only (no enumeration side effects)
Bpaw = np.array([[0,1,0,0],[1,0,1,1],[0,1,0,1],[0,1,1,0]], dtype=np.int64)   # F, X, Y, Z
C_HI = Fr(7746, 10000)
def members(n):
    thr = Fr(3,4)*(2*n - C_HI)**2; S = 3*n - 1; out = []
    for x in range(1, S-1):
        for y in range(1, S-x):
            z = S - x - y
            if z < 1: continue
            if x*y + x*z + y*z + x > thr and (x, y, z) != (n-1, n, n): out.append((x, y, z))
    return out
random.seed(11); checked = 0
sel = []
for n in range(20, 24): sel += [(n, w) for w in members(n)]
for n in range(50, 1501, 50):
    mm = members(n); mvals = sorted(mm, key=lambda w: w[0]*w[1]+w[0]*w[2]+w[1]*w[2]+w[0])
    sel += [(n, w) for w in mvals[:5]]                       # closest to the necessary-condition boundary
pool = []
for n in random.sample(range(24, 1501), 60): pool += [(n, w) for w in random.sample(members(n), 25)]
sel += pool
for n, (x, y, z) in sel:
    lb = G["sigma_lb"](Bpaw, [1, x, y, z], n)
    need(lb >= Fr(3, 5), f"inertia certificate failed n={n} w={(x,y,z)}")
    checked += 1
print(f"second-method (inertia) certificates: {checked} paw members re-certified sigma >= 3/5")
print("IC6 PASSED")
