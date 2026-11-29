# Manhattan (p = 1), Step 3: both families beat Hₙ (24 Nov 2026)

> **HISTORICAL NOTE (rev7), referee finding M8:** the counts and margins below were superseded by the asserted coverage ledger (5,895,545 triples include 197 copies of Hₙ; certified margin > 0.8247), and the remark that "the gaps are bounded below by a constant" is a numerical observation for particular families, not a proved statement.

> **HISTORICAL NOTE (rev7):** this research note is kept as written. Where it cites the source paper's Theorem 6 for σ₁(Hₙ) = 2(2n − λ₁(Hₙ)), that dependency has since been removed: the formula is proved directly (STEP4 note, and Lemma 2 of the manuscript, Revision 2), which also proves 1 < σ₁(Hₙ). Current statements are in the manuscript and `COVERAGE_AND_DEPENDENCY_LEDGER_MANHATTAN.md`.

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Status: computer-assisted proof, all exact checks pass. Not human-reviewed, not public, not part of any release.** Prepared with AI assistance (Claude, Anthropic); the author takes responsibility for all claims.

## Result
Combined with Lemma M1 (Step 1) and Lemma M2 (Step 2):

> **Theorem M (claimed).** For every n ≥ 3 and every graph H on 3n vertices with H ≇ K_{n,n,n} and H ≇ Hₙ,
> σ₁(K_{n,n,n}, H) ≥ 1 + 2/(3n) > σ₁(K_{n,n,n}, Hₙ).
> So Hₙ is the unique closest graph to K_{n,n,n} in Manhattan spectral distance. For n = 2 the same holds by exhaustive exact check (all 156 graphs on 6 vertices).

This is the Manhattan (p = 1) case of Conjecture 20 of arXiv:2610.18636, if Steps 1–3 are correct.

**Correction to the Step 2 note.** Step 2 said the gaps shrink like 1/n and that σ₁(K_{n−1,n,n+1}) → 1. That was wrong. σ₁(K_{n−1,n,n+1}) → 2/√3 ≈ 1.1547, so the gaps are bounded below by a constant. That is why Step 3 closes.

## Notation
- N = 3n, and μ = (2n, 0^{N−3}, −n, −n) is the spectrum of K_{n,n,n}.
- σ = Σ|λᵢ − μᵢ| over sorted spectra, and T := 1 + 2/(3n). Lemma M1 gives σ(Hₙ) < T.
- So it suffices to show **σ ≥ T for every other member of both families.** We always argue by contradiction from σ < T.
- Two facts are used throughout:
  - σ = 2Σ(λᵢ − μᵢ)₊ = 2Σ(μᵢ − λᵢ)₊, since both traces are 0.
  - Nikiforov's bound λ₁² ≤ 2m(1 − 1/ω), here with ω = 3 (all graphs below are K₄-free).

## Family A: H = K_{a,b,c} ∪ tK₁ (1 ≤ a ≤ b ≤ c)
The nonzero spectrum is given by the roots of x³ − m x − 2abc: λ > 0 > ν₁ ≥ ν₂. Put u = 2n − λ and D = ν₁ − ν₂. Then:

**(A1) σ = |u| + max(|u|, D).** Here νᵢ + n = (u ± D)/2.

**t ≥ 1.** λ ≤ 2(3n−1)/3 = 2n − 2/3 (Nikiforov + Turán), so σ ≥ 2u ≥ 4/3 > 11/9 ≥ T.

**t = 0.** Write a, b, c = n + dᵢ with Σdᵢ = 0.
- Let Q = Σdᵢ²/2. This is d₁² + d₁d₂ + d₂², so Q ∈ {1, 3, 4, 7, …}; Q = 2 never occurs, and Q ≥ 1 unless H = K_{n,n,n}.
- Let P = d₁d₂d₃. The dᵢ are the roots of t³ − Qt − P, so 27P² ≤ 4Q³.
- u ≥ 0.
- By Vieta, D² = 4m − 3λ². This gives two exact identities on the spectrum:
  - **(I)** 4Q = 12nu − 3u² − D²
  - **(II)** 4Q = 3D² − 3u² + (8P − D²u + u³)/n

Suppose σ < T. Then u < T/2 and D < T − u, and (I) gives Q < 3nT/2.
- **Q ≥ 3.** Dividing (II) by Q: 4 < T² + 8ρ√(3T/(2n)) + T³/(24n), with ρ = 2/√27. The right side decreases in n and equals 3.927 at n = 3. Contradiction.
- **Q = 1** (so P = 0, i.e. H = K_{n−1,n,n+1}):
  - (II) gives 3D² ≥ 4, so D ≥ 2/√3.
  - (I) then gives u ≥ 4/(9n).
  - So σ ≥ 2/√3 + 4/(9n) ≥ T, because 4/3 ≥ (1 + 2/(9n))². Contradiction.

**So every tripartite H other than K_{n,n,n} has σ ≥ T, for all n ≥ 3.** This part has no finite search. An exact enumeration for n ≤ 25 (81,180 graphs) agrees; its smallest margin is 0.103, at K_{2,3,4}.

## Family B: H = paw(x,y,z,w) ∪ tK₁
X, Y, Z form the triangle classes; W is joined to Z. The nonzero spectrum is given by the roots of θ⁴ − mθ² − 2Rθ + Rw, where m = xy + z(x+y+w) and R = xyz. The inertia is (2, ·, 2): λ₁ > λ₂ > 0 > ν₁ ≥ ν₂.

**Exact closed form.** Let S = λ₁ + λ₂ = −(ν₁ + ν₂) and D = ν₁ − ν₂. Then:
- S(λ₁ − λ₂)² = S(2m − S²) + 4R
- S·D² = S(2m − S²) − 4R
- 4Rw = λ₁λ₂(S² − D²)
- S is the largest root of φ(S) = S²(S² − m)² − 4RwS² − 4R²
- |ν₁ + n| + |ν₂ + n| = max(D, |2n − S|)

**B1: t ≥ 1.** The same Turán argument as in Family A gives σ ≥ 4/3 > T.

**B2: w ≥ 2, n ≥ 4.** Suppose σ < T.
- If λ₂ ≥ T/2, then σ ≥ 2λ₂ ≥ T.
- Otherwise the identities give w = 2λ₂F with F = (S−λ₂)(S²−D²) / (S((S−2λ₂)²−D²)).
- Since |2n − S| < T and D < T, we get F < (2n−T)/(2n−3T).
- So w < T(2n−T)/(2n−3T) ≤ 1.772 < 2. Contradiction.

n = 3 is covered by an exhaustive check over all w and t.

**B3: w = 1, t = 0, n ≥ 200.** Write x = n+a, y = n+b and z = n−1+c with a+b+c = 0. Here c is the offset of the merged class Z ∪ W.
- Let Q̃ = (a²+b²+c²)/2. Then Q̃ ≥ 1 unless H = Hₙ.
- m = 3n² − n − Q̃ + 2c − 1.
- R = n³ − n² − nQ̃ + nc + P̃ − c² + Q̃, with P̃ = abc.
- Constraints: c² ≤ 4Q̃/3 and 27P̃² ≤ 4Q̃³.

Put s = 2n − S. Two relations hold exactly on the spectrum: J := S·D² − S(2m − S²) + 4R = 0, and φ(S) = 0. Combining them:

**G := φ − 6n³J = n⁴(16Q̃ − 12D² − 12s + 69s²) + n³A₃ + n²A₂ + nA₁ + A₀**

The Aᵢ are explicit polynomials, printed by the script. Asymptotically this says D² → 4Q̃/3, as in Family A.

Suppose σ < T and Q̃ ≥ 1.
- Then |s| < T, D < T and 0 ≤ 2n − λ₁ ≤ T/2.
- Nikiforov's bound then forces Q̃ − 2c ≤ n/2, hence Q̃ ≤ 0.7n.
- J bounds |s| by O(n^{−1/2}).
- Bounding every monomial of G exactly, all of them non-increasing in n, gives 16 ≤ RHS/Q̃ ≤ 14.95 for n ≥ 200. Contradiction.
- So Q̃ = 0, which means H = Hₙ.

**B4: w = 1, t = 0, 3 ≤ n < 200.** Exact enumeration:
- 5,895,545 graphs.
- 19,000 survive the exact integer Turán filter, 48mn² < (12n² − 3n − 2)².
- Every survivor is certified by exact Sturm root isolation to have σ ≥ T.
- Smallest margin: 0.825, at n = 3 for paw(2,3,3,1).
- A full enumeration over all w, t for n ≤ 8 (11,955 graphs) agrees.

## Margins (for intuition)
- **Closest tripartite competitor:** K_{n−1,n,n+1}, with σ → 2/√3.
- **Closest paw competitors:** paw(n−1,n,n,1) and paw(n,n,n−2,2), with σ ≈ 2.
- **Hₙ itself:** σ ≈ 1 + 7/(12n), which stays below T by about 1/(12n). This is checked exactly for 3 ≤ n < 200, independently of the source's formula.

## Dependencies and what to verify
1. **Step 1 (Lemma M1)** uses the source's formula σ₁(Hₙ) = 2(2n − λ₁(Hₙ)) (Theorem 6), to get σ(Hₙ) < T for all n. The independent exact check here covers only 3 ≤ n < 200.
2. **Step 2 (Lemma M2)** uses the literature theorem that cographs have no eigenvalues in (−1, 0) (Mohammadian–Trevisan). Check the exact statement.
3. **Nikiforov's bound** λ₁² ≤ 2m(1 − 1/ω), and Turán's theorem.
4. **Novelty.** The argument may already exist; search before claiming it. Treat everything as unverified until a human expert reads it.

## Files and reproduction
Each script refuses to run under `python -O`, and uses `exact.py`.

| Script | What it checks | Runtime |
|---|---|---|
| `check_identities.py` | the tripartite identities (I) and (II) | seconds |
| `paw_identities.py` | the paw closed form | seconds |
| `step3_tripartite.py 25` | Family A inequalities, plus enumeration | seconds |
| `step3_paw.py 200 8` | Family B identities, inequalities, the engine for n ≥ 200, and the enumerations | about 8 minutes |
| `step3_hn_check.py` | σ(Hₙ) < T for 3 ≤ n < 200 | |
| `step3_n2.py` | the n = 2 exhaustive check | |
| `step3_crosscheck.py` | floating-point convention residuals (about 1e-10), plus 7 mutation tests | |

- Every mutation test is rejected at the check it targets, and the baseline passes.
- `scan2.py` and `lib.py` are floating-point exploration only.
- Each script has a matching `.log`.
