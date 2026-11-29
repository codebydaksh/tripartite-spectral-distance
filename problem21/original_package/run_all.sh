#!/usr/bin/env bash
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
# Exact, reproducible verification; does not require NetworkX, SymPy, NumPy or Lean.
set -euo pipefail
cd "$(dirname "$0")"
if [[ "${PYTHONOPTIMIZE:-0}" != "0" ]]; then echo 'Python optimization is not permitted' >&2; exit 2; fi
python3 -c 'import sys; assert sys.flags.optimize == 0'
sha256sum -c SHA256SUMS.txt --quiet
printf 'ARCHIVED INPUT INTEGRITY PASSED\n'
python3 hardened_recheck.py
python3 verify_inertia_primary.py
python3 verify_certificate_sturm.py
python3 verify_sharp_beta.py
python3 test_interval_mutations.py
python3 inertia_and_seven_vertex_check.py --part-a-only
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
g++ -std=c++17 -O2 -Wall -Wextra -pedantic -DNDEBUG verify_seven_vertex_all_masks.cpp -o "$TMP/verify7"
"$TMP/verify7"
g++ -std=c++17 -O2 -Wall -Wextra -pedantic -DNDEBUG enum_six_vertex_charpolys.cpp -o "$TMP/enum6"
"$TMP/enum6" > "$TMP/regenerated.csv"
cmp polynomials.csv "$TMP/regenerated.csv"
printf 'C++ CENSUS / ARCHIVED TABLE BYTE PARITY PASSED\n'
if python3 -O verify_certificate_sturm.py > "$TMP/opt.out" 2>&1; then
  echo 'FAIL: optimized verifier unexpectedly succeeded' >&2; exit 1
fi
if grep -q 'INDEPENDENT STURM VERIFICATION PASSED' "$TMP/opt.out"; then
  echo 'FAIL: optimized verifier falsely printed PASS' >&2; exit 1
fi
printf 'OPTIMIZED PYTHON FAIL-CLOSED TEST PASSED\n'
printf 'PROBLEM 21 RELEASE VERIFICATION PASSED\n'
