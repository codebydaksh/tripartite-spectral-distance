# Revision 1: errata to the release-candidate manuscript (23 Nov 2026)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

The release candidate (`../RELEASE_CANDIDATE_2026-11-23/` and its ZIP) is left frozen. This revision changes only the statements of three lemmas plus one global convention. **No proof step, constant, certificate or computation changes, and no rerun is needed.** Every use in the proof, and every filter in the code, takes c = 0.7746 with n ≥ 3, so c ≤ 6 ≤ 2n.

| # | Location (rev 0) | Problem (reported by external review, confirmed) | Correction (rev 1) |
|---|---|---|---|
| 1 | Lemma 2.3 (density) | "for every c ≥ √(3/5)" is **false**. Squaring 2n − c < λ₁ needs 2n − c ≥ 0. Counterexample: G = H₃ (m = 23, ω = 3, σ ≈ 0.5748 < 3/5) with c = 100 would give 23 > (3/4)(6−100)² = 6627. | "for every c with √(3/5) ≤ c ≤ 2n"; also states G has 3n vertices and p ≥ 2. The proof now shows the step 0 ≤ 2n − c ≤ 2n − √(3/5). |
| 2 | Lemma 2.4 (unique triangle) | Said \|V(G)\| ≤ 3n while using σ(G), which is defined only for graphs on 3n vertices. | G = R(w) ∪ tK₁ on exactly 3n vertices, isolated vertices included. |
| 3 | Lemma 4.1 (K₄) | Same order imprecision. | "on 3n vertices". |
| 4 | Lemma 2.2, §2 | Implicit order convention. | Explicit: every G compared has exactly N = 3n vertices, isolated vertices included. |

Also affected (documentation only): `ledgers/PROOF_DEPENDENCY_AND_COVERAGE_LEDGER.md`, row L2.3, says "any c ≥ √(3/5)". Read it as √(3/5) ≤ c ≤ 2n.

(Historical note from rev 1: the corrected files were then named `Conjecture20_Euclidean_rev1.tex/.pdf`; in this archive they are `Conjecture20_Euclidean.tex/.pdf`.) Diff: `ERRATA_diff_rev0_to_rev1.diff`.
