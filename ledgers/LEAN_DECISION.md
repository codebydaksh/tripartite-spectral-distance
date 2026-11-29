# Lean decision (final gate)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Decision: do not start Lean now.** Revisit only after human referee feedback.

1. **Readiness for refereeing does not need Lean.** Every load-bearing finite claim has an exact certificate; independently written checks cover each claim to the extent stated in the ledger (full for some, partial or falsification-only for others), plus mutation and fail-closed tests. The remaining trust gaps are human-reviewable mathematics (classification, interlacing bookkeeping, tail domain, rank-3 analysis), not arithmetic.
2. **Cost versus the stated rules.** Without `native_decide`, kernel checking of a 2²¹ determinant census, about 15,800 inertia certificates and 5.4 million paw certificates is impractical. It would require a verified certificate checker with reflection, which is a multi-month project. A partial formalization would invite misrepresentation.
3. **A meaningful future plan, if referees ask for it:**
   1. Mathlib-level lemmas: Cauchy interlacing for principal submatrices; Jacobi complementary minors; Sylvester inertia under congruence; blow-up spectrum (A = PBPᵀ); Nikiforov's inequality (large).
   2. Problem 21 first. Replace the 7-vertex census by a structural argument if one can be found. Otherwise check 56 inertia certificates by kernel `decide` on small rational matrices.
   3. Conjecture 20 only if (2) succeeds. Replace the finite ranges by sharper analytic bounds wherever possible before formalizing.

   Acceptance criteria: pinned toolchain, clean build, and `#print axioms` showing only `propext`, `Classical.choice`, `Quot.sound`, with the universal theorem stated with all quantifiers.

No Lean files are included. No proof skeleton was generated.
