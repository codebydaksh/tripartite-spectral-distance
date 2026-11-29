# How the three results were obtained: a brief for independent (AI or human) reviewers

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Revision:** rev7 (25 Nov 2026). This brief was corrected after the independent referee audit of rev6; see `RESPONSE_TO_REFEREE_rev6.md`.

**Status:**
- Computer-assisted candidate proofs; no human expert has checked them.
- Problem 21 and the Euclidean case are public (tag `rev5`).
- The Manhattan case is in the **unpublished** local release rev7. rev6 was never published and is superseded.
- Prepared with AI assistance (ChatGPT, OpenAI; Claude, Anthropic).

Source: Jovanović, Sedlar, Škrekovski, arXiv:2610.18636v2. Throughout:
- K_{n,n,n} has spectrum (2n, 0^{3n−3}, −n, −n);
- Hₙ = (n−1)K₁ ∨ (K₁ ∪ K_{n,n});
- σ^{(p)} is the ℓ_p spectral distance (Manhattan p = 1, Euclidean p = 2) between sorted spectra.

**Conjecture 20** says that for every n ≥ 3 and p ∈ {1, 2}, Hₙ is the unique nearest graph to K_{n,n,n}.

---

## 1. Problem 21 (public, rev5)
**Claim.** If a graph H on N ≥ 6 vertices has adjacency rank ≥ 6, then Σ_{i=2}^{N−2} λᵢ² ≥ β ≈ 0.79046 (sharp). Hence rank ≥ 6 cannot be close to K_{n,n,n} in σ⁽²⁾.

**Route:**
- reduce to small induced subgraphs (Jacobi-type descent, plus interlacing);
- an exhaustive exact census of 7-vertex graphs;
- exact rational and Sturm certificates for the extremal cases.

The manuscript is `problem21/original_package/Problem21_Proof.pdf`.

## 2. Conjecture 20, Euclidean p = 2 (public, rev5)
**Route:** split by rank.
- **Rank ≥ 6:** excluded by Problem 21.
- **Rank 5:** an exact lower bound.
- **Rank 4:** competitors are blow-ups of 9 reduced graphs.
  - Nikiforov's spectral Turán bound prunes most of them.
  - The decisive paw family is handled by the identity Π, a tail theorem for n ≥ 1000, and 5,403,046 exact certificates for 20 ≤ n ≤ 1500.
  - Small n: 1,653 exact certificates.
- **Rank ≤ 3:** handled analytically.

σ⁽²⁾(Hₙ) < 0.5748. The manuscript is `conjecture20/manuscript/Conjecture20_Euclidean.pdf`.

## 3. Conjecture 20, Manhattan p = 1 (rev7; unpublished)
The manuscript is `conjecture20_manhattan/manuscript/Conjecture20_Manhattan.pdf` (6 pages, Revision 2).

**Target.** Write T = 1 + 2/(3n). We prove 1 < σ(Hₙ) < T (so the minimum tends to 1), and that σ(H) ≥ T for every other H ≠ K_{n,n,n}.

**Step 0: the value at Hₙ.**
- Hₙ's nonzero spectrum is given by the roots of (t + n)·c(t), with c(t) = t³ − nt² − (2n² − n − 1)t + n² − n.
- c(−n) = −2n < 0 < n² − n = c(0), so the negative eigenvalues are −n and r ∈ (−n, 0).
- The trace then gives σ(Hₙ) = 2(2n − λ₁).
- Exact sign checks of c give 2n − ½ − 1/(3n) < λ₁ < 2n − ½ (using c(2n − ½) = (14n − 5)/8 > 0), so 1 < σ(Hₙ) < T.

**Step 1: cograph.** (A "competitor" is any H ≠ K_{n,n,n} with σ(H) < T.)
- By the zero-trace identity, σ(H) = 2Σ(λᵢ − μᵢ)₊ ≥ 2λ₂(H).
- An induced P₄ forces λ₂ ≥ (√5 − 1)/2, so σ ≥ 1.236 > T.
- Hence a competitor is P₄-free, i.e. a cograph.

**Step 2: two families.**
- Cographs have no eigenvalue in (−1, 0) (Mohammadian–Trevisan, doi:10.1016/j.disc.2015.11.005). So a third negative eigenvalue would cost ≥ 2, and a competitor has n₋ ≤ 2.
- A structural argument on the twin-reduced cograph (cross-checked by enumerating all cographs on ≤ 10 vertices) leaves the reduced graphs K₂, K₃, paw and 2K₂.
- The bipartite ones are far away (σ ≥ n), and the edgeless graph has σ = 4n.
- So H = K_{a,b,c} ∪ tK₁ or H = paw(x,y,z,w) ∪ tK₁.

**Step 3a: complete tripartite family (by hand, all n ≥ 3).**
- The nonzero spectrum is given by the roots of x³ − mx − 2abc.
- With u = 2n − λ and D = ν₁ − ν₂: σ = |u| + max(|u|, D) exactly, and D² = 4m − 3λ².
- Isolated vertices force λ ≤ 2n − 2/3, so σ ≥ 4/3.
- Otherwise write the parts as n + dᵢ, with Q = Σdᵢ²/2 ∈ {1, 3, 4, …} and P = d₁d₂d₃. Two exact identities hold:
  - **(I)** 4Q = 12nu − 3u² − D²
  - **(II)** 4Q = 3D² − 3u² + (8P − D²u + u³)/n
- If σ < T: Q ≥ 3 contradicts (II), and Q = 1 (i.e. K_{n−1,n,n+1}) gives D ≥ 2/√3.
- Net effect: D² ≈ 4Q/3, so any deviation in the part sizes costs a constant. σ(K_{n−1,n,n+1}) → 2/√3.

**Step 3b: paw family.**
- Closed form, with S = λ₁ + λ₂:
  - (λ₁ − λ₂)² = 2m − S² + 4R/S
  - D² = 2m − S² − 4R/S
  - S is the largest root of S²(S² − m)² − 4RwS² − 4R²
- **t ≥ 1:** excluded by Turán.
- **w ≥ 2:** if λ₂ ≥ T/2 then σ ≥ 2λ₂ ≥ T. Otherwise the root product gives w = 2λ₂F < T(2n−T)/(2n−3T) ≤ 1.772, which forces w = 1 for n ≥ 4 (n = 3 is checked by enumeration).
- **w = 1, t = 0:** with offsets a, b, c (the merged class Z ∪ W has offset c), Q̃ = (a²+b²+c²)/2. Put s = 2n − S. Then φ(S) − 6n³J = n⁴(16Q̃ − 12D² − 12s + 69s²) + lower-order terms, an exact identity.
  - For n ≥ 200, bounding every monomial gives 16 ≤ 14.95 unless Q̃ = 0, i.e. H = Hₙ.
  - For n < 200: an exact enumeration of 5,895,545 triples (5,895,348 competitors after removing 197 copies of Hₙ). 5,876,348 are excluded by an exact density test; 19,000 are certified by Sturm root isolation, with smallest certified margin > 0.8247.

**n = 2:** exhaustive over 156 graphs; H₂ is the unique nearest graph.

**What is proved, and what is only observed.**
- **Proved:** every competitor has σ ≥ Tₙ = 1 + 2/(3n), while 1 < σ(Hₙ) < Tₙ. The proved separation from Hₙ is therefore only of order 1/(12n).
- **Observed numerically, not proved:** for particular families the excess over 1 stays constant, about 2/√3 for K_{n−1,n,n+1} and about 2 for the nearest paws. These are illustrations.
- **Correction:** our first scouting note wrongly predicted gaps shrinking like 1/n. The earlier version of this brief wrongly implied a proved constant gap for all competitors (referee finding M8).

## Where we most want criticism
1. The bounding engine (`engine()` in `conjecture20_manhattan/checks/paw_core.py`) behind the n ≥ 200 paw case. It has a 76-term ledger and has been reconstructed independently by an AI referee, but has no hand proof.
2. Lemma 4's classification of twin-reduced cographs with n₋ ≤ 2, and whether the Mohammadian–Trevisan theorem is used exactly as stated.
3. The sign and ordering conventions in σ = |λ₁ − 2n| + λ₂ + |ν₁ + n| + |ν₂ + n|, and the claim that paw blow-ups have inertia (2, ·, 2).
4. Whether any step is already in the literature (novelty).
5. Anything in Problem 21 or p = 2 flagged in `LIMITATIONS.md`.

---

## Paste-ready prompt for a reviewing agent
> You are a hostile referee. Attached is a computer-assisted proof archive for Problem 21 and Conjecture 20 (p = 1, 2) of arXiv:2610.18636, together with this brief. Do not trust any claim. Try to break the Manhattan (p = 1) proof in `conjecture20_manhattan/manuscript/Conjecture20_Manhattan.pdf`. In particular:
> (a) check every inequality of Lemma 2 and Propositions 5, 8 and 9;
> (b) audit the code of `engine()` in `paw_core.py` and the ledger `engine_term_ledger.csv` against Proposition 9: is every monomial bounded correctly, is maximising over 1 ≤ Q̃ ≤ 0.7n valid, and is every term non-increasing in n?;
> (c) check Lemma 4's case analysis and its use of the theorem that cographs have no eigenvalues in (−1, 0);
> (d) look for any graph family the reduction misses;
> (e) look for prior literature.
> For each issue, report: location; severity (fatal / fixable / cosmetic); a concrete counterexample or a corrected statement. If you find nothing fatal, say exactly what you checked and what you did not.
