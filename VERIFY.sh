#!/usr/bin/env bash
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
# Single verification command for this release. FAIL-CLOSED: every check is a separate command
# run through `step`, which aborts on the first nonzero exit; there are no `A && B` chains.
#   bash VERIFY.sh                      full run (about 25-30 minutes on 2 cores)
#   VERIFY_STOP_AFTER=integrity bash VERIFY.sh   integrity check only (used by the fail-closed tests)
# Requirements: bash, Python >= 3.10 with networkx and numpy, g++ (C++17), sha256sum, cmp. No network.
set -euo pipefail
cd "$(dirname "$0")"
ROOT="$(pwd)"; TS="$(date -u +%Y%m%dT%H%M%SZ)"; mkdir -p logs; LOG="$ROOT/logs/verify_$TS.log"
exec > >(tee "$LOG") 2>&1
fail() { echo "VERIFICATION FAILED: $*"; exit 1; }
step() { local name="$1"; shift; echo "-- $name"; if ! "$@"; then fail "$name"; fi; }
same() { if ! cmp -s "$1" "$2"; then fail "files differ: $1 vs $2"; fi; echo "IDENTICAL: $(basename "$2")"; }
if [[ "${PYTHONOPTIMIZE:-0}" != "0" ]]; then fail "PYTHONOPTIMIZE is set"; fi
echo "== environment"
python3 --version; g++ --version | head -1
step "python deps" python3 -c "import networkx, numpy; print('networkx', networkx.__version__, 'numpy', numpy.__version__)"
echo "== 0. release file integrity"
step "manifest present" test -s hashes/RELEASE_SHA256SUMS.txt
step "sha256 manifest" sha256sum -c hashes/RELEASE_SHA256SUMS.txt --quiet
echo "RELEASE HASHES OK"
if [[ "${VERIFY_STOP_AFTER:-}" == "integrity" ]]; then echo "STOPPED AFTER INTEGRITY (as requested)"; exit 0; fi
TMP="$(mktemp -d)"; trap 'rm -rf "$TMP"' EXIT
echo "== 1. Problem 21: verification package"
step "P21 run_all.sh" bash -c 'cd problem21/original_package && bash run_all.sh'
echo "== 1b. Problem 21: independent re-implementation"
step "compile census7" g++ -O2 -std=c++17 problem21/independent_checks/census7_independent.cpp -o "$TMP/census7"
step "census7" "$TMP/census7"
step "six/five-vertex lemmas" bash -c 'cd problem21/independent_checks && python3 cert_rank5_and_six.py'
echo "== 2. Conjecture 20: primary exact checks"
cd "$ROOT/conjecture20/primary_checks"
for s in reduced_graphs_exact.py verify_Pi_identity.py tail_bound_independent.py local_obstruction_independent.py scalar_inequalities.py hn_and_rank3.py negative_controls.py; do
  step "$s" python3 "$s"
done
step "compile enum_rank4_small" g++ -O2 -std=c++17 enum_rank4_small.cpp -o "$TMP/enum"
step "enum_rank4_small" bash -c "\"$TMP/enum\" > rank4_small_survivors.txt"
step "cert_small_rank4.py" python3 cert_small_rank4.py
echo "== 3. Conjecture 20: regenerate paw certificates and compare with frozen table"
cd "$ROOT/conjecture20/certificates"
python3 paw_t0_certify.py 20 900 "$TMP/a.csv" & P1=$!
python3 paw_t0_certify.py 901 1500 "$TMP/b.csv" & P2=$!
step "paw certify 20..900" wait "$P1"
step "paw certify 901..1500" wait "$P2"
{ head -1 "$TMP/a.csv"; tail -n +2 "$TMP/a.csv"; tail -n +2 "$TMP/b.csv"; } > "$TMP/paw.csv"
same "$TMP/paw.csv" paw_certificates_n20_1500.csv
echo "== 4. Conjecture 20: second-method checks"
cd "$ROOT/conjecture20/independent_checks"
step "handoff rank-5 check" python3 handoff_verify_rank5_independent.py
step "ic1 classification (atlas)" python3 ic1_rank4_classification_atlas.py
step "ic2 small-n domain + inertia" python3 ic2_small_n_domain_and_inertia.py "$ROOT/conjecture20/primary_checks/rank4_small_survivors.txt" "$TMP/small_n.csv"
step "compile ic3" g++ -O2 -std=c++17 ic3_paw_coverage.cpp -o "$TMP/ic3"
step "ic3 coverage counts" bash -c "\"$TMP/ic3\" > \"$TMP/ic3.txt\""
same "$TMP/ic3.txt" ic3_counts_n20_1500.txt
step "ic4 tail falsification" python3 ic4_tail_falsification.py
step "ic5 H_n bisection" python3 ic5_hn_bisection.py
step "ic6 paw cross-check" python3 ic6_paw_crosscheck.py
echo "== 5. mutation / fail-closed tests"
step "mutation tests" bash -c 'cd "$0/conjecture20/qa" && python3 mutation_tests.py' "$ROOT"
step "fail-closed tests" bash "$ROOT/conjecture20/qa/test_fail_closed.sh"
rm -f "$ROOT/conjecture20/primary_checks/rank4_small_survivors.txt"
echo "== 6. Conjecture 20, Manhattan case (p = 1)"
cd "$ROOT/conjecture20_manhattan/checks"
step "M: exact root-enclosure ordering tests" python3 test_exact_ordering.py
step "M: H_n formula (self-contained)" python3 step4_hn_formula.py
step "M: step 1 cograph lemma" python3 step1_cograph_reduction.py
step "M: step 2 reduction" python3 -W ignore step2_reduction_exact.py
step "M: tripartite identities" python3 check_identities.py
step "M: paw closed form" python3 paw_identities.py
step "M: manuscript formulas" python3 check_manuscript_formulas.py
step "M: tripartite family (all n>=3) + enumeration n<=25" python3 step3_tripartite.py
step "M: regenerate engine term ledger" bash -c "python3 print_engine_ledger.py > \"$TMP/ledger.csv\""
same "$TMP/ledger.csv" engine_term_ledger.csv
step "M: paw family, production (no arguments, fixed coverage)" bash -c "python3 step3_paw.py > \"$TMP/paw.out\""
cat "$TMP/paw.out"
step "M: paw coverage certificate present" grep -qx "COVERAGE COMPLETE: paw family; analytic n>=200; enumerated w=1,t=0 n=3..199 (5895545 triples incl. 197 H_n; 19000 root-certified); all w,t n=3..8 (11955 non-H_n)" "$TMP/paw.out"
step "M: sigma(H_n) < T for 3<=n<200" python3 step3_hn_check.py
step "M: n = 2 exhaustive (optional)" python3 step3_n2.py
step "M: QA (diagnostics + 16 mutation/negative controls)" python3 step3_crosscheck.py
cd "$ROOT"
echo "ALL RELEASE VERIFICATION STEPS PASSED"
