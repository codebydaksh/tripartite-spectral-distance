# Manhattan (p = 1), Step 2: reduction to two families, and go / no-go (24 Nov 2026)

> **CORRECTION (see STEP3_FAMILIES_PROOF.md):** the statement below that σ₁(K_{n−1,n,n+1}) → 1 and that the gaps are O(1/n) is wrong; σ₁(K_{n−1,n,n+1}) → 2/√3. The rest of this note is unchanged.

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Status: exact checks passed; not human-reviewed; not public. Decision: GO to Step 3.**

## Lemma M2
Let n ≥ 3 and let H be a graph on 3n vertices with H ≇ K_{n,n,n} and σ₁(H) ≤ σ₁(Hₙ). Then
**H = K_{a,b,c} ∪ tK₁** (complete tripartite plus isolated vertices) **or H = paw(w) ∪ tK₁** (a blow-up of the paw plus isolated vertices).

**Proof.**
1. *Cograph.* By Lemma M1, H is a cograph.
2. *At most two negative eigenvalues.* Since Σ(λᵢ − μᵢ) = 0, σ₁/2 = Σ(μᵢ − λᵢ)₊ ≥ (−λ_{N−2})₊. No cograph has an eigenvalue in (−1, 0) (Mohammadian–Trevisan). So if H had 3 negative eigenvalues, then λ_{N−2} ≤ −1 and σ₁ ≥ 2 > 11/9 > σ₁(Hₙ).
3. *Reduction.* H = R(w) ∪ tK₁ with R reduced (twin-merged; Torgašev's "canonical" graph). R is an induced subgraph of H, so it is a cograph, and n₋(R) = n₋(H) ≤ 2 by congruence.
4. *Classification* (structural, self-contained). Let R be a reduced cograph with no isolated vertices and n₋(R) ≤ 2.
   - **Disconnected:** every component has an edge, so n₋ ≥ 1 per component and there are at most 2 components. With two components, each has n₋ = 1. A connected cograph with n₋ = 1 is complete bipartite: in a join A ∨ B, an edge on one side plus any vertex on the other gives a K₃, which has n₋ = 2. A reduced complete bipartite graph is K₂, so R = 2K₂.
   - **Connected:** R = A ∨ B. If both sides contain an edge there is an induced K₄ (n₋ = 3), which is impossible. So one side is edgeless, its vertices are false twins, and it has exactly one vertex: R = K₁ ∨ A.
   - If A is edgeless, R = K₂.
   - Otherwise A has at most one isolated vertex (false twins), and exactly one component C with edges (two such components would give an induced bowtie K₁ ∨ 2K₂, with n₋ = 3). If C = C₁ ∨ C₂ had an edge inside C₁, the apex plus that edge plus a vertex of C₂ would form a K₄. So C = K_{p,q}, and reducedness forces C = K₂. Hence R = K₃ or the paw.

   **So R ∈ {K₂, K₃, paw, 2K₂}.**
5. *Exclusions.* K₂ and 2K₂ blow-ups are bipartite, so σ₁ ≥ |λ₁ − 2n| + |n − λ₁| ≥ n ≥ 3. The empty graph has σ₁ = 4n. ∎

**Exact checks** (`step2_reduction_exact.py`, log `step2.log`):
- n₋(K₄) = n₋(bowtie) = 3; n₋(K₃) = n₋(paw) = n₋(2K₂) = 2; n₋(K₂) = 1. Computed by Descartes' rule on the real-rooted characteristic polynomial.
- **Second method:** every cograph on ≤ 10 vertices was enumerated (counts 2, 4, 10, 24, 66, 180, 522, 1532, 4624, matching OEIS A000084). The reduced ones with n₋ ≤ 2 are exactly K₂, K₃, the paw and 2K₂.
- **Literature cross-check:** Torgašev's theorem says a graph has exactly two negative eigenvalues iff its canonical graph is one of nine graphs (K₃, P₄, the paw, P₅, C₅, …; the full list is only in a figure I could not see). The only cographs among those visible are K₃ and the paw, which is consistent.

## Sanity scan (floating point; not proof)
By Lemma M1, every competitor at n = 3, 4 is among the cographs on 9 and 12 vertices (1,532 and 43,930 of them).

| n | closest | σ₁ | runner-up | σ₁ |
|---|---|---|---|---|
| 3 | H₃ (23 edges) | 1.218752 | K_{2,3,4} | 1.325649 |
| 4 | H₄ (43 edges) | 1.158805 | K_{3,4,5} | 1.278010 |

**Hₙ is the unique minimizer for n = 3 and 4**, which is consistent with Conjecture 20 (p = 1). Making these two cases exact is easy and is part of Step 3.

## Go / no-go: GO
The whole Manhattan problem reduces to **two explicit families**:
- K_{a,b,c} ∪ tK₁: nonzero spectrum = the roots of a cubic;
- paw blow-ups ∪ tK₁: the roots of a quartic.

These are the same families as the core of the Euclidean proof. The rank ≥ 6 obstruction from yesterday is **gone**: rank ≥ 5 cannot occur at all.

## Step 3 (next; harder part)
Show σ₁ > σ₁(Hₙ) on both families, except at Hₙ (and K_{n,n,n}), for every n ≥ 3.
- **Difficulty:** the gap is O(1/n). σ₁(Hₙ) = 1 + 7/(12n) + …, and K_{n−1,n,n+1} has σ₁ → 1 as well (source, Theorem 15 / 17). The constant-gap shortcuts of the Euclidean proof will not work. We need exact perturbation inequalities in both families, plus finite exact certificates for small n.
- **Tools available:** the density lemma (σ₁ ≥ |λ₁ − 2n|), the cubic and quartic formulas, the zero-sum identity, and the exact-certificate machinery already built.
- **Stop point:** if the O(1/n) comparison cannot be made uniform, record the exact obstruction and stop.

Credits: the route via λ₂ comes from the source paper's concluding remarks. The cograph observation, the reduction and the checks are this session's work and need human review.
