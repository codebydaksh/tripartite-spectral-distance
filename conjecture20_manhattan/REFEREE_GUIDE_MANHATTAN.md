# Referee guide: Conjecture 20, Manhattan case (p = 1)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Status:** computer-assisted candidate proof. It has not been reviewed by a human expert. Revision 2 (rev7) incorporates an independent AI-assisted referee audit; see `RESPONSE_TO_REFEREE_rev6.md`. Manuscript: `manuscript/Conjecture20_Manhattan.pdf` (6 pages). Coverage and dependencies: `COVERAGE_AND_DEPENDENCY_LEDGER_MANHATTAN.md`.

## Logical chain
| Step | Statement | Where | Checked by |
|---|---|---|---|
| Hₙ | σ(Hₙ) = 2(2n − λ₁(Hₙ)) and 1 < σ(Hₙ) < 1 + 2/(3n) | Lemma 2 | `step4_hn_formula.py`, `step1_cograph_reduction.py` (c(2n−½−1/(3n)) < 0), `check_manuscript_formulas.py`; exact numeric check for 3 ≤ n < 200 in `step3_hn_check.py` |
| M1 | σ(H) < Tₙ ⇒ no induced P₄ | Lemma 3 | `step1_cograph_reduction.py` |
| M2 | σ(H) < Tₙ ⇒ K_{a,b,c} ∪ tK₁ or paw(x,y,z,w) ∪ tK₁ | Lemma 4 | `step2_reduction_exact.py` (exact inertias, plus all cographs on ≤ 10 vertices) |
| A | tripartite family: σ ≥ 1 + 2/(3n), for all n ≥ 3, by hand | Prop. 5 | `check_identities.py`, `step3_tripartite.py` (inequalities, plus enumeration n ≤ 25) |
| B1, B2 | paw family: t = 0; w = 1 for n ≥ 4 | Prop. 8 | `paw_identities.py`, `step3_paw.py` |
| B3 | paw family, w = 1, n ≥ 200 | Prop. 9 | `step3_paw.py` (bounding engine) |
| B4 | paw family, n < 200; and n = 3 for all w, t | Prop. 10 | `step3_paw.py` (exact enumeration, Sturm) |
| n = 2 | H₂ is the unique nearest graph | remark | `step3_n2.py` |

## Most delicate points (please check these first)
1. **The bounding engine of Prop. 9** (`engine()` in `paw_core.py`; the full 76-term ledger is in `checks/engine_term_ledger.csv`):
   - Every monomial of A₃…A₀ and of Jrest is bounded using |s|, D ≤ T(200), |c| ≤ 1.1548√Q̃, |P̃| ≤ 0.385 Q̃^{3/2}.
   - After dividing by Q̃, each term is maximised over 1 ≤ Q̃ ≤ 0.7n.
   - Each term must be non-increasing in n; the code refuses any term that is not.
   - The total is then evaluated at n = 200 as an exact rational.
2. **The a priori bounds used in Prop. 9:** |s| < T, D < T, 0 ≤ 2n − λ₁ ≤ T/2, and Q̃ − 2c ≤ n/2 (from Nikiforov's bound).
3. **The reduction (Lemma 4)**, in particular the use of the Mohammadian–Trevisan theorem (no cograph eigenvalue in (−1, 0)), and the structural classification R ∈ {K₂, K₃, paw, 2K₂}.
4. **The sign and ordering conventions** behind σ = |λ₁ − 2n| + λ₂ + |ν₁ + n| + |ν₂ + n| (the paw inertia is (2, ·, 2)). `step3_crosscheck.py` plugs real spectra into J and G; the residuals are about 1e-10.

## QA
- `step3_crosscheck.py` runs 16 mutation and negative-control tests, including the referee's two rev6 fail-open exploits. Each must be rejected at the check it targets.
- `test_exact_ordering.py` tests root-enclosure ordering with repeated and near-coincident roots (referee finding V3).
- The production verifier `step3_paw.py` accepts no arguments or overrides and asserts every coverage count.
- Floating-point exploration (not evidence): `scan2.py`, `lib.py`, `step2_explore_reduced_cographs.py`, `step2_sanity_n3_n4.py`.

## Notes
`notes/STEP1…STEP4` are the research notes, in order. STEP2 carries a correction banner: its O(1/n) remark was wrong.
