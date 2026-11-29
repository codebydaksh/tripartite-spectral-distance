# Hostile referee report: final gate (AI auditor, 23 Nov 2026)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**This is not independent human validation.** I disregarded my earlier verdicts, re-read the release manuscript with no access to intent, and tried to break each step.

## 1. Objections tested

| # | Objection | Outcome |
|---|---|---|
| 1 | Do the rank-5 and rank-6 exclusions apply under the stated hypotheses? | Yes. Rank 5 needs an induced nonsingular 5-vertex subgraph (it exists: a symmetric matrix of rank r has a nonsingular r×r principal submatrix) and N ≥ 7 (here N ≥ 9). Rank ≥ 6 needs N ≥ 6. Neither needs connectivity. |
| 2 | Is the reduced-graph classification complete over arbitrary order? | Yes, by two proofs. (i) The F⁻¹ parametrisation is exhaustive over all candidate sets. (ii) Induced subgraphs containing a nonsingular core are reduced, so a counterexample of order ≥ 7 would yield one of order exactly 7. All graphs on ≤ 7 vertices contain none. Blow-ups, isolated vertices and arbitrary positive weights are handled by Lemma 2.5 (rank G = rank R via full-column-rank P). |
| 3 | Clique number and strictness in the density inequalities | Nikiforov is applied with p = ω: p = 3 for paw, bull, house, EKLW and prism; p = 4 for K₄ (enumeration filter only). σ < 3/5 gives \|λ₁ − 2n\| < √(3/5), hence λ₁ > 2n − √(3/5) > 0. All filters use a strict ">" and a constant c ≥ √(3/5), so they are supersets of the true condition. |
| 4 | Do the paw sign tests identify the intended roots? | Yes. q has real roots (symmetric matrix). q(0) > 0 > q(½), and Descartes gives exactly two positive roots. q < 0 exactly on (ρ₂, ρ₁) ∪ (ρ₄, ρ₃). So q(r) < 0 with r ∈ (0, ½) gives ρ₂ < r, and q(L) > 0 with L > ρ₂ gives L > ρ₁. Tested negatively: H_n is rejected, and κ = 1.9 fails. |
| 5 | Large-n estimates at the domain extremes | Monomials with growing powers are excluded structurally (2a + b ≤ 2j + 2, checked for all 96 monomials). D up to 3n is allowed, so offsets may grow like √n. An exact search of 3,150 extreme configurations (n up to 10¹², θ outside its domain too) found no violation; the minimum slack is 50.8. |
| 6 | Do the finite certificates establish strict uniqueness? | Each certificate proves σ > 3/5 or σ ≥ 3/5 (strict for the paw range), while σ(H_n) < 0.5748. Hₙ itself appears exactly once per n and is the only uncertified member (both enumerations). Isomorphic copies of Hₙ have the same reduced form, so no other (R, w) represents Hₙ. |
| 7 | Does the conclusion need an unstated numerical assumption? | No. All constants used (0.7746, 2.3238, 0.45, 0.78, 0.37, 0.4376, 2.75, 0.95, 24.24, 2.27, 0.5959, 0.5748) are rational and verified exactly. Floating point only proposes thresholds. |

## 2. Findings (none mathematical)

| # | Finding | Severity | Status |
|---|---|---|---|
| F1 | My earlier audit scripts used Python `assert`. Under `python -O` a **deliberately wrong Π identity printed "VERIFIED" and exited 0** (demonstrated in `qa/mutation_tests.log`). | QA defect, not mathematical. Earlier runs were made without -O, so their results stand | Fixed: release scripts refuse `-O`; second-method checkers use explicit `need()` |
| F2 | The 23 Nov original manuscript errors (Lemma 4 typo, Theorem 10 constant, citation location) | minor | already corrected; preserved in the earlier audit |
| F3 | The original Conjecture 20 scripts mostly cannot run as shipped (missing `reduced.pkl`, run scripts; sympy/mpmath/nauty) | reproducibility | the original runs remain **UNREPRODUCED**; superseded by the release checkers |
| F4 | ic2/ic6 initially had harness errors (an import placed after use; dead code) | QA | fixed; logs are of the fixed versions |

No incorrect inequality, missing case, circular dependency or silently introduced assumption was found. The repair steps (exact finite ranges, the new classification proof, the H_n bound) do not change any theorem statement except that Theorem 10's constant is now 83.7D − 36.9.

## 3. What a human referee should still challenge

1. The two classification arguments (Prop 2.6), especially "R[U] is reduced for U ⊇ C".
2. Lemma 2.1's use with capped patterns, and the need for N ≥ 2|F| − 1.
3. Theorem 4.6's domain derivation (it holds only for n ≥ 1000, while the exact range runs to 1500).
4. The rank-3 analytic argument (Prop 3.2), which is the least computer-checked step for n ≥ 41.
5. Whether a structural proof could replace the 7-vertex census (Problem 21).

## Addendum (rev 1)
An external reviewer found two defects this report missed: (i) Lemma 2.3 stated for every c ≥ √(3/5); this is false (counterexample H₃, c = 100) and requires c ≤ 2n; (ii) Lemmas 2.4 and 4.1 allowed fewer than 3n vertices while using σ. Both are corrected in rev 1. Neither affects any use in the proof (c = 0.7746 throughout).
