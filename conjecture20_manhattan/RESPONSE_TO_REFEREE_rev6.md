# Response to the independent referee audit of rev6 (Manhattan case)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Date:** 25 November 2026.

**What was audited:** the referee's reports (first and second pass), `Manhattan_rev6_referee_report.md` and its supplement. All 34 supplement hashes verified. They are preserved unchanged in `conjecture20_manhattan/independent_referee_review_rev6/`.

**Status:** the referee is an AI-assisted reviewer, not a human expert. This response is AI-assisted too. Nothing has been published.

**Overall verdict:** every finding was checked independently before being acted on. **All findings are accepted.** None is fatal to the mathematics; both software defects were real and are fixed.

rev6 (ZIP SHA-256 `7d831b0c028b3d5f380f988caaa3df8a87ac785b8f7d5dcbc00f84c6478733d3`) is frozen and was never published. rev5 (public tag) is unchanged.

## Software findings

| ID | Finding | Verified by us | Disposition (rev7) | Evidence |
|---|---|---|---|---|
| V1 | Coverage bypass: `STEP3_ENUM_NMAX=12 python3 step3_paw.py 200 3` exits 0 after 946 triples and still claims coverage of n < 200 | **Yes, reproduced.** Our own test-harness override caused it. | Production `step3_paw.py` now:<br>• takes no arguments and refuses any `STEP3_*` variable;<br>• has the coverage fixed in the code and aborts at the first FAIL;<br>• asserts every count against an independent closed form: per-n ⌊(3n−2)²/4⌋, 5,895,545 triples, 197 Hₙ, 5,895,348 competitors, 5,876,348 density-rejected, 19,000 root-certified, 11,955 all-small;<br>• prints a `COVERAGE COMPLETE` line, which `VERIFY.sh` requires.<br>Mutations run only on temporary copies. | `checks/step3_paw.py`, `step3_paw.log`; controls in `step3_crosscheck.py`/`.log` (env override, arguments, shortened w=1 range, shortened all-small range: all rejected) |
| V2 | `step3_n2.py` is fail-open | **Yes, reproduced:** it exits 0 even with a wrong target. | Now fail-closed. It requires 156 atlas graphs, exactly one K₂,₂,₂, exactly one H₂, and a strictly positive certified gap (0.0812). It refuses arguments, and is labelled optional (n = 2 is outside the conjecture). | `step3_n2.py`/`.log`; controls for H₂ := K, a truncated atlas and a non-positive gap are all rejected |
| V3 | `exact.eigen_intervals` sorted enclosures from different square-free factors without checking that they are disjoint | **Yes.** A new test fails on the original routine (simple root 10⁻²⁰ from a double root). No wrong certificate occurred in our actual domain; all 19,000 cases were also re-certified independently by the referee. | The routine now verifies pairwise disjointness and refines until the enclosures separate (distinct Yun factors are coprime). | `exact.py`, `test_exact_ordering.py`/`.log` (5 stress tests; the first fails on `original_rev6/exact.py`) |
| V4 | Floating-point residuals were printed but not enforced, and the mutations did not cover V1 or V2 | Yes | The residuals are labelled DIAGNOSTIC (not proof) and enforced below 1e-6. The mutation and control suite grew from 7 to 16, all rejected at the targeted check. A new mutation (one engine term dropped) is now caught, because the engine total must equal the audited exact rational. | `step3_crosscheck.py`/`.log` |

## Mathematical findings

| ID | Finding | Verified by us | Disposition (manuscript Revision 2) |
|---|---|---|---|
| M1 | The limit 1 (part of Conjecture 20) is not proved | Yes: c(2n−½) = (14n−5)/8 > 0, checked exactly | Lemma 2 now proves 1 < σ(Hₙ) < 1 + 2/(3n). Theorem 1(b) and the limit are stated. |
| M2 | Lemmas 3–4 assumed σ(H) ≤ σ(Hₙ), which proves uniqueness but not the stronger σ ≥ Tₙ | Yes: a genuine gap in the stated theorem | Lemmas 3–4 now assume σ(H) < Tₙ (their exclusion bounds √5 − 1, 2, n and 4n all exceed Tₙ). The proof of Theorem 1(a) starts from σ(H) < Tₙ. |
| M3 | The empty graph is omitted, and the reduction lacks an argument | Yes | The edgeless graph (σ = 4n) is excluded explicitly. The blow-up is written as A = BA(R)Bᵀ, with inertia preserved through the congruence W^{1/2}A(R)W^{1/2}. The bowtie polynomial (x+1)²(x−1)(x²−x−4) is stated and checked exactly. |
| M4 | (II) holds only modulo (I); Q ≠ 2 rested on a finite sample; the Q = 1 step was implicit | Yes. Exact identity: n(3D²−3u²−4Q)+8P−D²u+u³+4f(2n−u) = (3n−u)(D²+4Q−12nu+3u²) | All stated in Prop. 5. Q ≡ (d₁−d₂)² mod 3 is now checked over all 9 residue pairs, which is a complete proof. 3u² − u³/n ≥ 0 because u < 1. |
| M5 | Lemma 7 and Prop. 8 needed more detail | Yes. φ = ∏(X² − (λ₁+r)²) is now checked exactly | Lemma 7 gives the inertia argument (det = +1, trace 0), the factorisation of φ, and why S is its largest root. Prop. 8 shows the denominator > S(S−2Tₙ) > 0, monotonicity, and the value 287/162 at n = 4. |
| M6 | The term list was promised but not printed; the monotonicity of the domain ratio was not derived | Yes | `print_engine_ledger.py` writes the 76-term CSV, which `VERIFY.sh` compares byte-for-byte. Prop. 9 derives Q̃ − 2c ≤ n/2 − 3Tₙ²/16 and Q̃/n ≤ (K/√n + √(K²/n + ½))² < 0.63 at n = 200. |
| M7 | Counting and rounding | Yes: 5,895,545 includes 197 Hₙ, leaving 5,895,348 | Prop. 10 now gives the exact breakdown. The margin is stated as a certified lower bound above 0.8247, among root-certified cases only. Messages use ≥ Tₙ. |
| M8 | A uniform constant gap for all competitors is not proved | Yes. The brief overstated it. | Brief corrected: the proved separation is σ ≥ Tₙ > σ(Hₙ), a gap of order 1/(12n). The constants 2/√3 and about 2 are numerical illustrations for particular families. |
| L1 | Incomplete bibliography; Torgašev not mentioned | DOI and zbMATH 1329.05196 verified by us. Volume, issue and pages 339(4) 1261–1264 are as given by the referee; **we could not confirm them independently.** | Bibliography completed, with the referee-supplied data flagged in LIMITATIONS. Torgašev (1985) is cited as an antecedent. The λ₂ route is credited to the source authors. |

## Engine cross-audit

| | Original `engine()` | Referee's reconstruction |
|---|---|---|
| Terms | 76 (11 A₃, 13 A₂, 21 A₁, 17 A₀, 13 Jrest, 1 D²) | 76 |
| Exact total | 106406091487627554731389841529385828363919 / 7119140625000000000000000000000000000000 = 14.946479791952… | 14.946531935809… |

The difference, 5.2e-5, lies entirely in the A₃ group (2.663383 vs 2.663435). It comes from different rational over-approximations of square roots. Both are valid upper bounds, and both are below 16. The original logic is preserved byte-identically in `checks/original_rev6/step3_paw.py`. The rev7 `paw_core.engine()` reproduces its total exactly; this is asserted in production.

## Not done
- The referee's SymPy-based scripts could not be re-run here: SymPy is unavailable and package installs are disabled. Their logs are preserved as supplied.
- Problem 21 and the p = 2 proof were not re-audited in this round. They remain byte-identical to rev5.
- No human expert review. No formal verification. Novelty not established.
