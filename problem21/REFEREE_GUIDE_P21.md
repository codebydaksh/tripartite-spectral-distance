# Referee guide: Problem 21 (arXiv:2610.18636v2)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Claim.** Every simple graph G on N ≥ 6 vertices with rank A(G) ≥ 6 has Σ_{i=2}^{N−2} λ_i(G)² ≥ β = 8 − (√5 + √(93+32√3))/2 ≈ 0.7904632. β is sharp, attained by K₁∨(P₄∪K₁) ∪ (N−6)K₁. Hence σ⁽²⁾(K_{n,n,n}, H) < β ⇒ rank ≤ 5. This includes the case asked in Problem 21 (σ < 2/3, H connected); connectedness is not needed.

**Manuscript:** `original_package/Problem21_Proof.pdf` (3 pp.; mathematics unchanged since 21 Nov 2026; author attribution added 24 Nov 2026, so the file differs from the 21 Nov package).

**Proof in three steps.**
1. Rank ≥ 6 ⇒ an induced nonsingular subgraph on 6 or 7 vertices (principal rank and Jacobi descent). The 7-vertex case is reduced to 6 by an exhaustive census.
2. Every nonsingular 6-vertex F has (θ₂)₊² + (θ₃)₊² + (−θ₄)₊² ≥ β (56 characteristic polynomials, exact).
3. Interlacing: λ₂ ≥ θ₂, λ₃ ≥ θ₃, λ_{N−2} ≤ θ₄.

**Please scrutinise:** the descent argument (in particular why landing on order 5 is avoided), sign handling in step 3, and whether a structural argument could replace the 2²¹ census.

**Verify:** `cd original_package && bash run_all.sh` (5 s). Independent re-implementation: `independent_checks/` (own Bareiss census, own Sturm-based 6-vertex check).

**Priority:** a public plan with the same strategy exists (GitHub trureturing #26696, 4 Nov 2026, no proof). See `../ledgers/LITERATURE_AND_PRIORITY.md`.
