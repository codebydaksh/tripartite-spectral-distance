#!/usr/bin/env bash
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
# Fail-closed tests for VERIFY.sh. Each mutated copy MUST make the verifier exit nonzero.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"; ROOT="$(cd "$HERE/../.." && pwd)"
W="$(mktemp -d)"; trap 'rm -rf "$W"' EXIT
pass=0; bad=0
mk() { rm -rf "$W/r"; mkdir -p "$W/r"; (cd "$ROOT" && tar -cf - .) | (cd "$W/r" && tar -xf -); mkdir -p "$W/r/logs"; }
expect() { # expect <0|nonzero> <label>
  (cd "$W/r" && VERIFY_STOP_AFTER=integrity bash VERIFY.sh >/dev/null 2>&1); rc=$?
  if [[ "$1" == "0" && $rc -eq 0 ]] || [[ "$1" == "nonzero" && $rc -ne 0 ]]; then echo "OK   ($2) exit=$rc"; pass=$((pass+1)); else echo "BAD  ($2) exit=$rc"; bad=$((bad+1)); fi; }
mk; expect 0 "control: unmodified copy passes integrity"
mk; printf 'x' >> "$W/r/README.md"; expect nonzero "one byte appended to README.md"
mk; printf 'x' >> "$W/r/conjecture20/certificates/paw_certificates_n20_1500.csv"; expect nonzero "certificate table corrupted"
mk; rm "$W/r/conjecture20/primary_checks/exact.py"; expect nonzero "checker file deleted"
mk; sed -i '1s/^./0/' "$W/r/hashes/RELEASE_SHA256SUMS.txt"; [[ "$(head -c1 "$W/r/hashes/RELEASE_SHA256SUMS.txt")" == 0 ]] || sed -i '1s/^./1/' "$W/r/hashes/RELEASE_SHA256SUMS.txt"; expect nonzero "hash value in manifest altered"
mk; : > "$W/r/hashes/RELEASE_SHA256SUMS.txt"; expect nonzero "manifest emptied"
# the helper functions actually used by VERIFY.sh
sed -n '/^fail()/p;/^step()/p;/^same()/p' "$ROOT/VERIFY.sh" > "$W/h.sh"
[[ $(wc -l < "$W/h.sh") -eq 3 ]] || { echo "BAD  (helper functions not found in VERIFY.sh)"; bad=$((bad+1)); }
echo a > "$W/x"; echo b > "$W/y"
bash -c "source '$W/h.sh'; same '$W/x' '$W/y'" >/dev/null 2>&1 && { echo "BAD  (same() accepted different files)"; bad=$((bad+1)); } || { echo "OK   (same() rejects a failed certificate comparison)"; pass=$((pass+1)); }
bash -c "source '$W/h.sh'; step 'failing check' false; echo SHOULD-NOT-REACH" 2>/dev/null | grep -q SHOULD-NOT-REACH && { echo "BAD  (step() continued after failure)"; bad=$((bad+1)); } || { echo "OK   (step() aborts on a failing check)"; pass=$((pass+1)); }
echo "fail-closed tests: $pass passed, $bad unexpected"
[[ $bad -eq 0 ]]
