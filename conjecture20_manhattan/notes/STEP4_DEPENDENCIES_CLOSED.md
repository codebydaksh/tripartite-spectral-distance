# Manhattan (p = 1), Step 4: closing the dependencies (25 Nov 2026)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Status: not human-reviewed, not public, not part of any release.** Prepared with AI assistance (Claude, Anthropic).

## 1. σ₁(Hₙ) = 2(2n − λ₁(Hₙ)): now self-contained
Steps 1 and 3 previously took this from the source paper (Theorem 6). It is now proved directly; see `step4_hn_formula.py` / `.log`.
- Hₙ = paw(n, n, n−1, 1). Its quartic is q(t) = t⁴ − (3n² − n − 1)t² − 2n²(n−1)t + n²(n−1).
- q(−n) = 0, and exactly q = (t + n)·c(t). This is because x = y = n: the vector 1_X − 1_Y is an eigenvector for −n.
- c(−n) = −2n < 0 < n² − n = c(0). So the remaining negative eigenvalue r lies in (−n, 0).
- So ν₂ = −n ≤ r = ν₁. Also λ₂ > 0, and λ₁ ≤ 2n by Turán.
- Hence σ₁ = (2n − λ₁) + λ₂ + (r + n) = 2(2n − λ₁), by the trace identity λ₁ + λ₂ + r − n = 0.

Combined with Step 1's exact bound λ₁(Hₙ) > 2n − ½ − 1/(3n), this gives **σ₁(Hₙ) < 1 + 2/(3n) for all n ≥ 3, with no reliance on the source.**

## 2. Cographs have no eigenvalues in (−1, 0): confirmed in the literature
- This is stated as Theorem 3.2 (Mohammadian–Trevisan) in *The Spectral Theory of Cographs: A Survey*, arXiv:2611.06981.
- It also follows from Ghorbani's characterisation (arXiv:1602.02069): G is a cograph iff no induced subgraph of G has an eigenvalue in (−1, 0).
- **Still to do:** read the original Mohammadian–Trevisan paper and cite it exactly (journal, year).

## 3. Novelty search (25 Nov 2026)
- Conjecture 20 (arXiv:2610.18636) covers exactly p ∈ {1, 2} for n ≥ 3.
- I found no paper or post resolving it, in either case.
- The only related public item is a preregistration for **Problem 21** (GitHub issue #26696), which the rev5 manuscript already cites.
- This is not exhaustive. Ask the authors when they reply.

## What remains open (none of it can be closed by computation)
1. **Human expert review** of Steps 1–3: the cograph lemma M1, the classification M2, and both family proofs.
2. **An independent re-implementation** of the exact checks by someone else.
3. **The exact citation** for Mohammadian–Trevisan.
4. **Presentation:** a short manuscript for the p = 1 case, to be written only after review, and kept out of the frozen rev5 release.
