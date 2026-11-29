#!/usr/bin/env python3
"""Negative controls for the original rev6, expected to demonstrate its two known defects.
This is a referee test, NOT a production verifier. Exits 0 only if both defects are reproduced.
Usage: python reproduce_rev6_fail_open.py /path/to/extracted/rev6-root
"""
import sys, os, subprocess, tempfile, shutil
from pathlib import Path
if sys.flags.optimize: raise SystemExit('no -O')
root=Path(sys.argv[1]).resolve(); checks=root/'conjecture20_manhattan/checks'
with tempfile.TemporaryDirectory() as d:
    d=Path(d)
    for name in ['step3_paw.py','step3_n2.py','exact.py']:shutil.copyfile(checks/name,d/name)
    run=subprocess.run([sys.executable,'step3_paw.py','200','3'],cwd=d,env=dict(os.environ,STEP3_ENUM_NMAX='12'),capture_output=True,text=True,timeout=120)
    print('=== coverage bypass ===');print(run.stdout); print('exit=',run.returncode)
    assert run.returncode==0 and '3<=n<200: 946 graphs, 78 survive' in run.stdout and 'ALL PAW CHECKS PASS' in run.stdout
    target=d/'step3_n2.py';s=target.read_text();assert s.count('second=[r for r in res if not r[2]]')==1
    target.write_text(s.replace('second=[r for r in res if not r[2]]','H2=K\nsecond=[r for r in res if not r[2]]'))
    run=subprocess.run([sys.executable,'step3_n2.py'],cwd=d,capture_output=True,text=True,timeout=120)
    print('=== wrong n2 minimizer ===');print(run.stdout);print('exit=',run.returncode)
    assert run.returncode==0 and 'closest non-K222 graph is H_2 (isomorphic): False' in run.stdout
print('BOTH ORIGINAL REV6 DEFECTS REPRODUCED (not a proof pass).')
