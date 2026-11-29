# Manhattan (p = 1), Step 1: cograph reduction (24 Nov 2026)

> **HISTORICAL NOTE (rev7):** this research note is kept as written. Where it cites the source paper's Theorem 6 for σ₁(Hₙ) = 2(2n − λ₁(Hₙ)), that dependency has since been removed: the formula is proved directly (STEP4 note, and Lemma 2 of the manuscript, Revision 2), which also proves 1 < σ₁(Hₙ). Current statements are in the manuscript and `COVERAGE_AND_DEPENDENCY_LEDGER_MANHATTAN.md`.

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Status: exact computer check passed; not human-reviewed; not public.** Rules: separate from the frozen Euclidean release rev1; exact arithmetic only; no claims; time-boxed.

## Lemma M1
For n ≥ 3, let H be any graph on 3n vertices with H ≇ K_{n,n,n} and σ₁(K_{n,n,n}, H) ≤ σ₁(K_{n,n,n}, Hₙ). Then H contains no induced P₄, so H is a cograph.

**Proof.**
1. Both adjacency matrices have trace 0, so Σᵢ(λᵢ(H) − μᵢ) = 0, where μ is the sorted spectrum of K_{n,n,n} (μ₂ = 0). Hence σ₁(H) = 2Σᵢ(λᵢ(H) − μᵢ)₊ ≥ 2·max(λ₂(H), 0).
2. If H has an induced P₄, Cauchy interlacing gives λ₂(H) ≥ θ₂(P₄) = (√5 − 1)/2. So σ₁(H) ≥ √5 − 1 > 1.2360.
3. σ₁(Hₙ) = 2(2n − λ₁(Hₙ)) (source, Theorem 6). Also n³·c(2n − ½ − 1/(3n)) = −n⁴/4 + 17n³/24 − n²/36 − n/6 − 1/27 < 0 for all n ≥ 3 [exact], and c(½) < 0. So λ₁(Hₙ) > 2n − ½ − 1/(3n), and σ₁(Hₙ) < 1 + 2/(3n) ≤ 11/9 < √5 − 1 (since 405 > 400). This contradicts step 2. ∎

**Remarks.**
- The lemma is self-contained. It uses only the source's formula for σ₁(Hₙ), and none of the Euclidean machinery.
- The source paper states the weaker λ₂ bound (< 11/18) and points to graphs with λ₂ ≤ (√5 − 1)/2. The step "therefore P₄-free, therefore a cograph" is not stated there as far as I have seen; check before claiming it as new.
- Hₙ and K_{n,n,n} are themselves cographs, which is consistent.

## Known cograph facts now available (literature; verify before use)
- A graph is a cograph iff no induced subgraph has an eigenvalue in (−1, 0) (Ghorbani, arXiv:1602.02069).
- No cograph has an eigenvalue in the open interval (−1, 0) (Mohammadian–Trevisan; survey arXiv:2611.06981).
- Cographs have cotree (join / disjoint-union) decompositions, and their eigenvalues can be located algorithmically.
- A recent survey exists: *The Spectral Theory of Cographs: A Survey, Organized by Graph Matrix*, arXiv:2611.06981 (Nov 2026). It must be checked for any result on spectral distance to K_{n,n,n}.

## Step 2 (go / no-go), not started
Restrict to cographs with σ₁ < 1 + 2/(3n), and decide whether this is finite or analysable. In particular, check whether it kills the rank ≥ 6 obstruction (where the local bound was exactly 1).

Reproduce: `python3 step1_cograph_reduction.py` (needs `exact.py`; a few seconds). Log: `step1.log`.
