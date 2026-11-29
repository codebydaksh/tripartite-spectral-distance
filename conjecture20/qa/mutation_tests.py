#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Mutation / false-acceptance tests for the release candidate. Every mutation MUST be rejected.
Run from this directory: python3 mutation_tests.py"""
import sys, os, csv, subprocess, shutil, tempfile, hashlib, re
if sys.flags.optimize: raise SystemExit("refusing to run under -O")
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
OLD = os.path.join(os.path.dirname(os.path.dirname(ROOT)), "02_audit_code")   # earlier audit code (unchanged)
results = []
def record(name, rejected):
    results.append((name, rejected)); print(("REJECTED (good) " if rejected else "ACCEPTED (BAD)  ") + name)
def run(cmd, cwd):
    p = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True); return p.returncode, p.stdout + p.stderr
tmp = tempfile.mkdtemp()
# 1. demonstrate the -O defect of the earlier audit script, and that the hardened copy refuses -O
if os.path.isdir(OLD):
    d = os.path.join(tmp, "old"); shutil.copytree(OLD, d)
    s = open(os.path.join(d, "verify_Pi_identity.py")).read().replace("Pi = (432*e*n**5", "Pi = (433*e*n**5")
    open(os.path.join(d, "verify_Pi_identity.py"), "w").write(s)
    rc, out = run([sys.executable, "-O", "verify_Pi_identity.py"], d)
    falsely = rc == 0 and "VERIFIED" in out
    print(f"   [finding] earlier audit script with a FALSE Pi under python -O: exit={rc}, printed VERIFIED={'VERIFIED' in out}")
    record("earlier audit script under -O detects mutated Pi (expected to FAIL: this is the defect)", not falsely)
d = os.path.join(tmp, "new"); shutil.copytree(os.path.join(ROOT, "primary_checks"), d)
s = open(os.path.join(d, "verify_Pi_identity.py")).read().replace("Pi = (432*e*n**5", "Pi = (433*e*n**5")
open(os.path.join(d, "verify_Pi_identity.py"), "w").write(s)
rc, _ = run([sys.executable, "-O", "verify_Pi_identity.py"], d); record("hardened script under -O (mutated Pi)", rc != 0)
rc, _ = run([sys.executable, "verify_Pi_identity.py"], d); record("hardened script normal run (mutated Pi)", rc != 0)
# 2. paw certificate table mutations
tab_path = os.path.join(ROOT, "certificates", "paw_certificates_n20_1500.csv")
ref = {int(a): int(b) for a, b in (l.split() for l in open(os.path.join(ROOT, "independent_checks", "ic3_counts_n20_1500.txt")))}
def check_table(rows):
    try:
        ns = [int(r["n"]) for r in rows]
        if ns != list(range(20, 1501)): return False
        for r in rows:
            if r["survivors_excl_Hn"] != r["certified"] or len(r["sha256_members"]) != 64: return False
            if ref[int(r["n"])] != int(r["survivors_excl_Hn"]): return False
        return True
    except Exception: return False
rows = list(csv.DictReader(open(tab_path)))
if not check_table(rows): raise SystemExit("CONTROL FAILED: genuine paw table rejected")
print("ACCEPTED (control) genuine paw table")
m = rows[:500] + rows[501:]; record("paw table: one n omitted", not check_table(m))
m = rows[:500] + [rows[500]] + rows[500:]; record("paw table: one n duplicated", not check_table(m))
m = [dict(r) for r in rows]; m[700]["certified"] = str(int(m[700]["certified"]) - 1); record("paw table: one uncertified member", not check_table(m))
m = [dict(r) for r in rows]; m[3]["survivors_excl_Hn"] = m[3]["certified"] = str(int(m[3]["certified"]) - 1); record("paw table: one member silently dropped", not check_table(m))
# 3. certifier logic mutations (run on n = 20 only)
src = open(os.path.join(ROOT, "certificates", "paw_t0_certify.py")).read()
for name, a, b in [("kappa raised to 19/10", "KAP = Fr(3, 5)", "KAP = Fr(19, 10)"),
                   ("box radius shrunk by 4", "R = math.isqrt(math.floor(bound)) + 2", "R = math.isqrt(math.floor(bound)) - 2")]:
    d = os.path.join(tmp, "cert_" + str(abs(hash(name)))); os.makedirs(d)
    shutil.copy(os.path.join(ROOT, "certificates", "ic_common.py"), d)
    open(os.path.join(d, "p.py"), "w").write(src.replace(a, b))
    rc, out = run([sys.executable, "p.py", "20", "20", "o.csv"], d)
    ok_count = False
    if rc == 0:
        r = list(csv.DictReader(open(os.path.join(d, "o.csv"))))[0]; ok_count = int(r["survivors_excl_Hn"]) == ref[20]
    record(f"certifier mutation: {name}", not (rc == 0 and ok_count))
# 4. small-n certificate CSV mutations
sm = list(csv.DictReader(open(os.path.join(ROOT, "independent_checks", "small_n_certificates_inertia.csv"))))
from fractions import Fraction as Fr
def check_small(rs):
    keys = [(r["graph"], r["n"], r["weights"]) for r in rs]
    if len(keys) != len(set(keys)) or len(keys) != 1670: return False
    hn = 0
    for r in rs:
        lb = Fr(r["sigma_lower_bound_exact"])
        if r["status"] == "H_n": hn += 1
        elif not (r["status"] == "sigma>=3/5" and lb >= Fr(3, 5)): return False
    return hn == 17
if not check_small(sm): raise SystemExit("CONTROL FAILED: genuine small-n table rejected")
print("ACCEPTED (control) genuine small-n table")
record("small-n: record omitted", not check_small(sm[1:]))
record("small-n: record duplicated", not check_small(sm + [sm[5]]))
m = [dict(r) for r in sm]; i = next(i for i, r in enumerate(m) if r["status"] != "H_n"); m[i]["sigma_lower_bound_exact"] = "1/2"
record("small-n: bound below 3/5", not check_small(m))
m = [dict(r) for r in sm]; m[i]["status"] = "H_n"; record("small-n: extra H_n label", not check_small(m))
# 5. tail falsifier must catch an over-claimed bound (slope 110 > true slope)
s = open(os.path.join(ROOT, "independent_checks", "ic4_tail_falsification.py")).read().replace("Fr(837, 10)*D", "Fr(110, 1)*D")
d = os.path.join(tmp, "tail"); os.makedirs(d); shutil.copy(os.path.join(ROOT, "independent_checks", "ic_common.py"), d)
open(os.path.join(d, "t.py"), "w").write(s); rc, out = run([sys.executable, "t.py"], d)
record("tail falsifier detects an over-claimed slope (110 D)", rc != 0)
# 6. deliberately false scalar inequalities / failing controls must give a NONZERO exit status
for fname, a, b, label in [
    ("scalar_inequalities.py", "for c, n0 in ((2, 12), (4, 20)):", "for c, n0 in ((2, 11), (4, 20)):", "false Lemma 5 threshold (n >= 11)"),
    ("hn_and_rank3.py", "rep(f\"for n>=20: sigma(H_n) < (1/2+1/n)^2 + 1/4 + (2/n)^2 <= {float(bound)} < 0.59\", bound < Fr(59,100))", "rep(\"false H_n bound\", bound < Fr(50,100))", "false H_n upper bound (< 0.50)"),
    ("negative_controls.py", "P.KAP = Fr(19, 10)", "P.KAP = Fr(3, 5)", "negative control disabled (kappa not raised)")]:
    d = os.path.join(tmp, "sc_" + fname); shutil.copytree(os.path.join(ROOT, "primary_checks"), d)
    src = open(os.path.join(d, fname)).read()
    if src.count(a) != 1: print("   mutation anchor missing for", fname); record(f"{fname}: {label}", False); continue
    open(os.path.join(d, fname), "w").write(src.replace(a, b))
    rc, out = run([sys.executable, fname], d)
    record(f"{fname}: {label} -> nonzero exit", rc != 0)
shutil.rmtree(tmp)
bad = [n for n, ok in results if not ok and not n.startswith("earlier audit")]
print(f"\n{sum(ok for _, ok in results)}/{len(results)} rejected-as-expected; unexpected acceptances: {bad}")
if bad: raise SystemExit(1)
print("MUTATION TESTS PASSED (the earlier-audit -O defect is reported above as a finding)")
