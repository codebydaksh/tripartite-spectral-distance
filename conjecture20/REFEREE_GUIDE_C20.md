# Referee guide: Conjecture 20, Euclidean case

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Claim (Theorem 1.1).** For n ≥ 3 and every graph G on 3n vertices with G ≇ K_{n,n,n}, Hₙ: σ(G) ≥ 0.5959 > 0.5748 > σ(Hₙ). Also σ(Hₙ) → 1/2. Depends on the Problem 21 theorem for rank ≥ 6 only.

**Manuscript:** `manuscript/Conjecture20_Euclidean.pdf` (5 pp.). The full dependency table is `../ledgers/PROOF_DEPENDENCY_AND_COVERAGE_LEDGER.md`.

## Where an error would most likely hide (please attack these)
1. **Prop 2.6 (reduced rank-4 graphs).** Two proofs are given. The second rests on: for U ⊇ C (a nonsingular rank core), R[U] is reduced. Check the claim that rows of R are determined by their restriction to C.
2. **Lemma 2.1 with capped patterns (Prop 4.3).** It needs N ≥ 2|F| − 1, with |F| ≤ 20 and N ≥ 60.
3. **Lemma 2.3 as a filter.** All finite searches discard configurations with m ≤ (3/4)(2n − 0.7746)², which is valid only because 0.7746 ≥ √(3/5) and σ < 3/5 forces λ₁ > 2n − √(3/5).
4. **Lemma 4.4 sign logic** in the paw certificates.
5. **Theorem 4.6 domain** (n ≥ 1000): V ≤ 2.75n, D < 3n, θ ∈ [0.37, 0.4376], and the bound 24.24D + 2.27 over all 96 monomials.
6. **Prop 3.2 (rank 3)**, whose analytic part covers n ≥ 8.

## Finite claims and how they are certified
| Claim | Domain (derived from mathematics) | Primary certificate | Second check and its scope |
|---|---|---|---|
| rank-5 lemma | 268 labelled nonsingular 5-vertex graphs | Sturm | handoff `verify_rank5_independent.py` (inertia) |
| local obstructions | 81 + 729 + 729 + 9 + 9 + 4 patterns | Sturm | original table values agree |
| paw range 20 ≤ n ≤ 1500 | box from the identity (p−1)²+q²+r² = 2(3n²−n−m)+2 | `certificates/paw_t0_certify.py` | ic3: domain size per n by direct (x,y,z) enumeration (identical counts; not a re-certification); ic6: inertia re-certification of 2,054 selected members only |
| small n (3..19) | Σ C(3n,k) = 259,691,728 vectors | Sturm (`primary_checks/cert_small_rank4.py`) | ic2: separate enumeration (same 1,670 survivors) + Sylvester-inertia re-certification of all 1,653 |
| Hₙ bound | n = 3..19 exact; n ≥ 20 polynomial | Sturm | ic5 bisection |
| tail | n ≥ 1000 | exact constants | ic4: exact search of 3,150 extreme configurations, no violation. A falsification attempt, not a second proof |

**Verify:** `bash ../VERIFY.sh` from the release root.
