# Coverage and dependency ledger: Conjecture 20, Manhattan case (rev7)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

Manuscript: `manuscript/Conjecture20_Manhattan.pdf`, Revision 2. Every row is checked by `VERIFY.sh` section 6.

## Logical dependencies
| Claim | Depends on | External results used | Exact check |
|---|---|---|---|
| Lemma 2: 1 < σ(Hₙ) < Tₙ, σ(Hₙ) = 2(2n − λ₁) | Lemma 7(a) (paw inertia) | Nikiforov + Turán (λ₁ ≤ 2n) | `step4_hn_formula.py`, `step1_cograph_reduction.py`, `check_manuscript_formulas.py`; numeric confirmation for 3 ≤ n < 200 in `step3_hn_check.py` |
| Lemma 3: σ < Tₙ ⇒ cograph | Tool (i), interlacing | none | `step1_cograph_reduction.py` (√5 − 1 > 11/9) |
| Lemma 4: σ < Tₙ ⇒ two families | Lemma 3, blow-up congruence | Mohammadian–Trevisan (no cograph eigenvalue in (−1, 0)) | `step2_reduction_exact.py` (exact inertias, and all cographs on ≤ 10 vertices); bowtie polynomial in `check_manuscript_formulas.py` |
| Prop. 5 (tripartite, all n ≥ 3) | identities (I), (II) | Nikiforov + Turán | `check_identities.py`, `check_manuscript_formulas.py`, `step3_tripartite.py` |
| Lemma 7 (paw closed form, inertia, φ) | — | Perron–Frobenius | `paw_identities.py`, `check_manuscript_formulas.py`, `step3_paw.py` section (i) |
| Prop. 8 (t = 0; w = 1 for n ≥ 4) | Lemma 7 | Nikiforov + Turán | `step3_paw.py` section (ii) |
| Prop. 9 (w = 1, n ≥ 200) | Lemma 7, (J), (G) | Nikiforov | `step3_paw.py` (engine: 76 terms, total asserted), `print_engine_ledger.py` vs `engine_term_ledger.csv` |
| Prop. 10 (n < 200; n ≤ 8 all w, t) | Lemma 7(a) | — | `step3_paw.py` sections (iii), (iv) |
| n = 2 (optional, outside the conjecture) | — | networkx graph atlas (its completeness is imported) | `step3_n2.py` |

## Coverage (asserted by the production verifier; any shortfall exits 1)
| Domain | Count | Method |
|---|---|---|
| paw, w = 1, t = 0, 3 ≤ n ≤ 199: all triples x ≤ y | **5,895,545** = Σ ⌊(3n−2)²/4⌋ (asserted for every n) | — |
| … of which Hₙ | 197 (one per n) | Lemma 2 |
| … non-Hₙ competitors | 5,895,348 | — |
| … rejected by the exact density test 48mn² < (12n²−3n−2)² | 5,876,348 | Tool (ii): λ₁ < 2n − Tₙ/2 ⇒ σ > Tₙ |
| … root-certified by exact Sturm enclosures | **19,000** | certified σ ≥ Tₙ; smallest certified margin > 0.8247 |
| paw, all w ≥ 1, t ≥ 0, 3 ≤ n ≤ 8, non-Hₙ | **11,955** | density test or root certification |
| paw, w = 1, t = 0, n ≥ 200 | infinite | Prop. 9 (engine) |
| paw, t ≥ 1 (all n); w ≥ 2 (n ≥ 4) | infinite | Prop. 8 |
| tripartite, all n ≥ 3 | infinite | Prop. 5 by hand; cross-check enumeration n ≤ 25: 81,180 graphs |

## Independent re-checks (supplementary, not human review)
In `independent_referee_review_rev6/`, an AI-assisted referee independently:
- re-certified all 19,000 and all 11,955 cases by a different method;
- re-derived J, G and every Aᵢ;
- reconstructed the engine bound (14.94653… < 16);
- re-checked n = 2.

## Known residual risks
- No human expert review, and no formal verification.
- The n ≥ 200 engine is a program-assisted bound. It has two implementations that agree (ours, and the referee's reconstruction), but no hand proof.
- The bibliographic volume and pages of Mohammadian–Trevisan are as supplied by the referee; the DOI is verified.
- Novelty is not established.
