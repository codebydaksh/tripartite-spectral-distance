# Proof dependency and coverage ledger (release candidate, 23 Nov 2026)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

Kinds: **A** = analytic proof on paper; **E** = exact finite computation (integers/rationals only); **L** = published theorem.
"2nd method" names an independently written check. Its scope varies: a full second proof (classification), a full re-certification (small n), partial re-certification plus domain counting (paw range), or a falsification search only (tail).
Numbering follows `conjecture20/manuscript/Conjecture20_Euclidean.tex` (C20) and `problem21/Problem21_Proof.tex` (P21).

## Problem 21 (stand-alone)

| ID | Exact statement | Depends on | Kind | Complete for all orders? | Certificate / 2nd method | Falsification attempt |
|---|---|---|---|---|---|---|
| P21-L1 | Every nonsingular 6-vertex simple graph F has (θ₂)₊²+(θ₃)₊²+(−θ₄)₊² ≥ β ≈ 0.7904632 | — | E | finite statement | inertia CSV + Sturm (original); own Sturm code (`cert_rank5_and_six.py`) | all 32,768 labelled graphs enumerated; 56 charpolys; equality only for K₁∨(P₄∪K₁) |
| P21-L2a | Symmetric real A of rank r has a nonsingular r×r principal submatrix | — | A (standard) | yes | — | — |
| P21-L2b | Nonsingular m×m symmetric (m≥3) has a nonsingular principal submatrix of order m−1 or m−2 | Jacobi identity | A | yes | — | checked that descent from 7 may hit 5, hence L2c needed |
| P21-L2c | Every nonsingular 7-vertex graph has a nonsingular induced 6-vertex subgraph | — | E | finite | original C++ Bareiss; own C++ (`census7_independent.cpp`) | 2,097,152 graphs; 243,216 with all 6-minors zero; 0 nonsingular among them |
| P21-T | rank A(G) ≥ 6, N ≥ 6 ⇒ S(G) ≥ β (sharp) | L1, L2, Cauchy interlacing [L] | A | yes, all N ≥ 6 | — | indices 2, 3, N−2 distinct for N ≥ 6; sign handling via positive parts checked |
| P21-C | n ≥ 3, σ < β ⇒ rank ≤ 5 (no connectivity needed) | P21-T | A | yes | — | — |

## Conjecture 20, Euclidean (depends on P21-T only through Prop 3.1)

| ID | Exact statement | Depends on | Kind | Complete? | Certificate / 2nd method | Falsification attempt |
|---|---|---|---|---|---|---|
| (2.1) eq. | σ = (λ₁−2n)² + S + (λ_{N−1}+n)² + (λ_N+n)² | spec K_{n,n,n} | A | yes | — | — |
| L2.1 | induced F on k ≥ 3 vertices, N ≥ 2k−1 ⇒ S(G) ≥ L(F); k=5, N≥7 ⇒ S ≥ θ₂²+θ₃² | Cauchy [L] | A | yes | — | N = 2k−2 makes the index ranges overlap (hypothesis is needed) |
| L2.2 | bipartite ⇒ σ ≥ n²/2 | — | A | yes | — | — |
| L2.3 | G on 3n vertices, ω ≤ p (p ≥ 2), σ < 3/5 ⇒ m > p/(2(p−1))·(2n−c)² for √(3/5) ≤ c ≤ 2n (rev 1: upper bound c ≤ 2n added; all uses take c = 0.7746) | Nikiforov CPC 11 (2002) [L] | A+L | yes (no connectivity in Nikiforov) | constants: `scalar_inequalities.py` | rounding direction: 3·0.7746 ≥ 3√0.6 checked; strictness: σ<3/5 ⇒ \|λ₁−2n\|<√(3/5) |
| L2.4 | unique-triangle blow-ups: m ≤ 3nc + 9n²/4; σ<3/5 ⇒ (c≤2 ⇒ n≤11), (c≤4 ⇒ n≤19) | L2.3 | A+E | yes | exact polynomial checks | thresholds sharp (fail at 11 and 19) |
| L2.5 | G = R(w) ∪ tK₁, R reduced unique; rank G = rank R; nonzero spec = spec(D^{1/2}BD^{1/2}); ω preserved; capped patterns are induced | — | A | yes, all orders, all positive integer weights, any t | `ic1` round-trip test on random weights with isolated vertices | — |
| P2.6 | reduced rank-4 graphs = {2K₂, P₄, paw, K₄, P₅, bull, house, EKLW, prism} | L2.5 | A+E | yes | method 1: F⁻¹ parametrisation (`reduced_graphs_exact.py`); **method 2: induced-reduced lemma + all 1,253 graphs on ≤7 vertices (`ic1`)**; literature: 8 connected = Chang–Huang–Yeh (2011) | no reduced rank-4 graph on 7 vertices exists, hence none on ≥ 7 |
| P3.1a | rank ≥ 6 ⇒ σ ≥ β | P21-T | A | yes | — | — |
| P3.1b | rank 5 ⇒ σ ≥ 0.5959633 | L2.1 (k=5), finite lemma | A+E | yes (N ≥ 9) | 268 labelled graphs; 2 independent exact codes | — |
| P3.2 | rank ≤ 3, G ≇ K_{n,n,n} ⇒ σ ≥ 3/5; rank ≤ 2 ⇒ σ ≥ 1.5n² | — | A (n ≥ 8) + E (3 ≤ n ≤ 12) | yes | exact check n=3..12 in `primary_checks/hn_and_rank3.py` (overlaps n ≥ 8); an earlier n=3..40 run is not included in this archive and is not claimed | constants A₁(8)=0.9195, A₂(8)=0.909 |
| L4.1 | K₄ blow-ups (any t) ⇒ σ ≥ 1 | secular equation | A | yes | 3,000 exact Sturm spot checks | — |
| L4.2 | local obstructions L(R(w)) ≥ 3/5 for the listed capped patterns | — | E | finite | Sturm (`local_obstruction_independent.py`); original table matches | minima 1,1,1,0.6261,0.7547,0.6234 |
| P4.3 | n ≥ 20, rank 4, σ < 3/5 ⇒ paw, pendant 1, triangle classes ≥ 5 | P2.6, L2.1–L2.5, L4.1, L4.2 | A | yes for n ≥ 20 (needs N ≥ 39 and L2.4 thresholds) | — | every (R, weight-pattern) case enumerated in the proof |
| L4.4 | paw roots ρ₁>ρ₂>0>ρ₃≥ρ₄, ρ₂<½<ρ₁, sign tests identify ρ₂/ρ₁ | — | A | yes | `negative_controls.py` (quartic = true charpoly) | sign tests fail on purpose for H_n and for κ = 1.9 |
| P4.5 | paw pendant 1, t ≥ 1 ⇒ σ ≥ 0.6084 | L4.4 | A+E | yes, all n ≥ 1 | exact cubic | — |
| ID-Π | 216n³c₃(L) = Π (polynomial identity) | — | E (symbolic) | yes | `verify_Pi_identity.py`; mutated coefficient rejected | — |
| T4.6 | n ≥ 1000, t = 0, D ≥ 2 ⇒ Π/n⁴ ≥ 83.7D − 36.9 | L2.3, L4.4, ID-Π | A+E | yes, offsets up to D < 3n (grow with n) | constants recomputed (`tail_bound_independent.py`); **2nd method: exact extreme-point falsification (`ic4`), 3,150 configurations up to n=10¹², min slack 50.8** | over-claimed slope 110D is caught |
| P4.7 | 20 ≤ n ≤ 1500, t = 0: only H_n has σ < 3/5 | L2.3, L4.4 | E | finite | `certificates/paw_t0_certify.py` (per-n table, hashes); **2nd: direct (x,y,z) coverage in C++ (`ic3`), identical per-n counts, total 5,403,046; inertia re-certification of 2,054 members incl. boundary members (`ic6`)** | box shrink, κ raise, row drop/dup all rejected |
| P4.8 | 3 ≤ n ≤ 19, rank 4: only H_n has σ < 3/5 | P2.6, L2.2, L2.3, L4.1 | E | finite | domain size Σ C(3n,k) = 259,691,728 (stars and bars) equals the enumeration; **2nd: numpy enumeration (identical survivor set of 1,670); Sylvester-inertia certificates for all 1,653 non-H_n** | omitted / duplicated / weakened records rejected |
| L5.1 | σ(H_n) < 0.5748 for all n ≥ 3 (max 0.574795970962 at n = 3); bounds for n ≥ 20 | JSS Thm 4 [L] | A+E | yes | Sturm (`hn_and_rank3.py`); **2nd: bisection (`ic5`)** | — |
| MAIN | n ≥ 3, G ≇ K_{n,n,n}, H_n ⇒ σ(G) ≥ 0.5959 > 0.5748 > σ(H_n); limit ½ | all above | A | yes | — | see coverage below |

## Coverage of all graphs on 3n vertices (Theorem 1.1)

| rank A(G) | covered by | n-range | strict bound obtained |
|---|---|---|---|
| 0 | empty graph | all | σ = 6n² |
| 1 | impossible (zero diagonal) | — | — |
| 2 | P3.2 (K_{a,b} ∪ tK₁) | all | ≥ 1.5n² |
| 3 | P3.2 (K_{a,b,c} ∪ tK₁, excluding K_{n,n,n}) | all | ≥ 0.6 |
| 4: P₄, P₅, 2K₂ blow-ups | L2.2 | all | ≥ n²/2 |
| 4: K₄ blow-ups | L4.1 | all | ≥ 1 |
| 4: other 5 shapes | P4.8 | 3–19 | ≥ 0.6 unless H_n |
| 4: other 5 shapes | P4.3 → (σ ≥ 0.6) or paw/pendant 1/triangles ≥ 5 | ≥ 20 | — |
| 4: paw, pendant 1, t ≥ 1 | P4.5 | ≥ 20 (valid all n) | ≥ 0.6084 |
| 4: paw, pendant 1, t = 0, G ≠ H_n | P4.7 / T4.6 | 20–1500 / ≥ 1000 | > 0.6 |
| 5 | P3.1b | all | ≥ 0.5959 |
| ≥ 6 | P3.1a (Problem 21) | all | ≥ 0.7904 |

No residual family. The smallest bound over all competitors is 0.5959 (rank 5). The largest σ(H_n) is 0.574796 (n = 3). The gap is 0.0211.
