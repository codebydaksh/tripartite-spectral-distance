# Referee report: Manhattan spectral-distance candidate proof, rev6

**Date:** 25 November 2026. **Status:** AI-assisted adversarial audit; not human peer review or formal verification.

## Scope and provenance

Reviewed the actual uploaded `RELEASE_2026-11-25_rev6.zip`, the separately supplied Manhattan PDF and reviewer brief. SHA-256 of original ZIP: `7d831b0c028b3d5f380f988caaa3df8a87ac785b8f7d5dcbc00f84c6478733d3`. ZIP CRC test passed; all 130 release-manifest entries passed; the archived and separately supplied Manhattan PDFs are byte-identical. The two extra files outside the manifest are the manifest itself and `logs/.keep`. Nothing was edited in the original ZIP or public rev5.

**Verdict:** no fatal mathematical counterexample found in the Manhattan proof examined. Two reproducible fail-open defects in the supplied verification software block publication of rev6 as-is. The stronger theorem and limiting claim need textual repair. These issues do not negate the independently reproduced mathematical bounds or finite-range certificates.

## Findings and required dispositions

| ID | Location | Severity | Finding and correction |
|---|---|---|---|
| V1 | `step3_paw.py` lines 108–123, `VERIFY.sh` Manhattan invocation | Fixable; release-blocking | `STEP3_ENUM_NMAX=12 python3 step3_paw.py 200 3` exits 0 and claims n<200 after only 946 triples and 78 non-Hn survivors. Separate production from test-only execution; production must reject a coverage override, assert exact coverage counts, and report actual ranges. |
| V2 | `step3_n2.py` lines 17–22 | Fixable; release-blocking | The winner/isomorphism and strict-gap conditions are printed but not enforced. A mutated target `H2=K` prints False and exits 0. Assert 156 atlas representatives, exactly one K222, exactly one H2, and H2 upper bound strictly below every other eligible lower bound. Negative controls must fail nonzero. |
| M1 | Lemma 2 / Theorem 1 | Fixable | The limiting Manhattan minimum 1 is part of Conjecture 20 but is not stated/proved. Add c(2n−1/2)=(14n−5)/8>0, yielding 1<sigma(Hn)<1+2/(3n) and the limit. |
| M2 | Lemmas 3,4 and Section 6 | Fixable | Assuming sigma(H)<=sigma(Hn) proves uniqueness, not the stronger sigma(H)>=Tn claimed. State both reductions with sigma(H)<Tn and start final contradiction with this hypothesis. Their existing exclusions exceed Tn. |
| M3 | Lemma 4 | Fixable | Empty reduced graph omitted. Explicitly exclude 3n isolated vertices (distance 4n). Prove reduction via one representative per nonzero row, incidence matrix, diagonal congruence. |
| M4 | Proposition 5 | Cosmetic/fixable | Identity (II) parenthetical equality holds using (I), not off the constraint surface. Prove Q != 2 by Q ≡ (d1−d2)^2 mod 3; the script's small residue-unrelated finite sample alone does not prove it. In the Q=1 branch explicitly use u<Tn/2<1 to see 3u²−u³/n>=0. |
| M5 | Lemma 7 / Prop 8 | Fixable exposition | Supply inertia, quotient polynomial, and pair-sum factorization of phi; show denominator strictly positive and monotonicity in the w-bound. |
| M6 | Proposition 9 | Cosmetic/fixable exposition | The engine and independent expansion agree. Print or archive the actual monomial ledger (current source prints total, not the individual term list the text promises). Derive domain ratio monotonicity explicitly. |
| M7 | Proposition 10 / Remark 6 | Cosmetic | Total 5,895,545 includes 197 Hn triples. Non-Hn total 5,895,348; 19,000 retained, 5,876,348 rejected by density. Use >= Tn in success messages unless strict > is actually enforced. State the certified margin exceeds 0.8247 among the root-certified survivors, not an exact 0.825 or a proven global minimum across all density-filtered cases. Use the analogous qualifier for the tripartite numerical margin. |
| M8 | Brief / notes | Fixable | A uniform positive asymptotic gap for ALL competitors does not follow merely from sigma>=Tn since Tn→1. Remove or separately prove stronger gap; fixed sample families are illustrations. Reconcile older notes citing source Theorem 6 with the new self-contained Lemma 2, preserving historical notes as historical. |
| V3 | `exact.py` eigen_intervals | Hardening recommendation | Sorting by interval upper endpoint assumes correctly ordered enclosures across squarefree factors. No failure identified in the actual finite domain, and independent alternative certificates pass. For general robustness verify disjointness of distinct intervals (refine if needed), or compute order-statistic enclosures by sorting lower and upper endpoints separately. Test repeated and very close roots. |
| V4 | `step3_crosscheck.py` | Cosmetic/hardening | Floating-point residuals are printed, not enforced; label them exploratory or add explicitly non-proof diagnostic criteria. Existing seven mutations passed, but they do not test coverage bypass or n=2 fail-open. |
| L1 | References | Fixable | Complete Mohammadian–Trevisan bibliographic data; acknowledge Torgašev's 1985 two-negative-eigenvalue classification as relevant antecedent, not as a proof of the distance conjecture. |

## Mathematical audit

### Lemma 2

Let c(t)=t^3−nt^2−(2n^2−n−1)t+n^2−n. Exact expansion verifies c(−n)=−2n, c(0)=n²−n, c(1/2)=5/8−3n/4, c(2n−1/2)=(14n−5)/8. Also n³c(2n−1/2−1/(3n)) = −n^4/4+17n^3/24−n²/36−n/6−1/27, negative for n≥3 (all coefficients after n=3+j negative). Paw inertia (2 positive, 2 negative) follows from determinant +1 and trace zero of its base adjacency, preserved under positive diagonal congruence. Perron–Frobenius gives strict largest root. The negative root of c lies in (−n,0), the smaller positive in (0,1/2); Nikiforov/Turán gives lambda1<=2n. Trace gives sigma(Hn)=2(2n−lambda1). The two sign evaluations above bracket lambda1 and give the missing lower bound and limit.

### Lemmas 3–4

Trace zero gives sigma/2 equal to either positive or negative mass of ordered spectral differences. Induced P4 gives lambda2>11/18 (5>400/81); thus sigma>=sqrt(5)−1>11/9>=Tn. Cograph theorem excludes (−1,0), so a third negative eigenvalue implies sigma>=2. Empty graph costs 4n. A nonempty reduced graph R is induced; blow-up quotient D^(1/2) B D^(1/2) preserves inertia. Each nontrivial disconnected component contributes at least one negative eigenvalue. Connected cograph = join of two nonempty cographs; a connected cograph with just one negative eigenvalue cannot contain K3, hence both join parts edgeless and complete bipartite. Thus disconnected R=2K2. In connected R, if both join parts contain edges there is K4, three negative eigenvalues. Otherwise the edgeless part reduces to one vertex, R=K1 join A. If A edgeless, R=K2. Otherwise at most one isolated vertex in A, and at most one nontrivial component (K1 join 2K2 obstruction: (x+1)^2(x−1)(x²−x−4), three negative eigenvalues). That component is a complete bipartite cograph because any edge within a join part creates a triangle and hence K4 in R. Reducedness gives K2, leaving K3 or paw. Bipartite cases cost at least n. All exclusions also hold for sigma<Tn. Original exact cograph census through 10 vertices rerun successfully.

### Proposition 5

For tripartite graph, cubic x³−mx−2abc; ordered nonzero roots lambda>0>nu1>=nu2. Let u=2n−lambda>=0, D=nu1−nu2. Trace gives sigma=u+max(u,D). If t>=1, lambda<=2(3n−1)/3 so sigma>=4/3>Tn. Otherwise Q=(sum d_i²)/2, P=prod d_i, sum d_i=0. Discriminant 4Q³−27P²>=0. Q is nonnegative integer and mod 3 equals (d1−d2)². Q=0 excluded. The exact identities (I),(II) were independently expanded; (II) is on (I)'s locus. Under sigma<Tn, u<Tn/2, D<Tn−u, Q<3nTn/2. For Q>=3, bound −3u² and −D²u by zero; then divide by Q, bound 3Tn²/Q<=Tn² and |P|/Q<=2 sqrt(Q/27). Gives 4<Tn²+(16/sqrt(27))*sqrt(3Tn/(2n))+Tn³/(24n). Each term decreases in n; exact rational upper bound at n=3 is <4. For Q=1, P=0 and (II) yields 3D²>=4 because u<Tn/2<1. (I) then gives u>=4/(9n); sigma>=2/sqrt(3)+4/(9n)>=Tn, verified by 4/3>(1+2/27)² and monotonicity. Original extra enumeration of 81,180 tripartite candidates through n=25 rerun successfully; its printed minimum is among retained cases.

### Lemma 7 and Proposition 8

Symbolic quotient determinant confirms q(t)=t⁴−mt²−2Rt+Rw for arbitrary positive x,y,z,w, not just samples. Set S=lambda1+lambda2, D=nu1−nu2. Vieta gives the two squared-difference formulas and 4Rw=lambda1 lambda2(S²−D²). The sextic phi(X) factors exactly as product over r=lambda2,nu1,nu2 of [X²−(lambda1+r)²]. Because of the root ordering and zero sum, S is the largest absolute pair sum. The negative-pair distance is max(D,|2n−S|). Isolates imply lambda1<=2n−2/3. For w>=2, n>=4, assume sigma<Tn; then 2lambda2<Tn, D<Tn, S>2n−Tn>2Tn. In F's denominator, (S−2lambda2)²−D²>(S−Tn)²−Tn²=S(S−2Tn)>0; numerator (S−lambda2)(S²−D²)<S³, so F<S/(S−2Tn). This is decreasing in S. Then w<Tn(2n−Tn)/(2n−3Tn)=Tn[1+2Tn/(2n−3Tn)], decreasing in n>=4, equals 287/162<2 at n=4. Contradiction.

### Proposition 9, actual engine audit

Density: m=3n²−n−Q+2c−1 and m>3/4*(2n−Tn/2)² imply Q−2c<n/2−3Tn²/16<n/2. Thus Q <= (KC+sqrt(KC²+n/2))², KC=1.1548. Its ratio to n decreases, since it is [KC/sqrt(n)+sqrt(KC²/n+1/2)]². At n=200 the original engine's rational upper bound is about 125.916616<140. The constants KC²>=4/3, rho²>=4/27 (rho=.385) hold exactly. Tn<=301/300. From exact J=0, 6n²|s|<=sum abs monomials of Jrest; all other bounds use |s|,D<=T200, |c|<=KC sqrt(Q), |P|<=rho Q^(3/2).

Independent SymPy expansion confirms J and every coefficient in printed Appendix A. Actual source `engine()` was executed without editing its function body by loading only the prefix before the enumeration. Traced term ledger contains 76 terms: 11 A3, 13 A2, 21 A1, 17 A0, 13 Jrest, one direct D². For a term with powers (s^i,Q^j,P^k,c^l,D^m), coefficient bound |v| T200^(i+m) rho^k KC^l and Q exponent (2j+3k+l)/2 are correct. Divide by Q; if residual Q exponent <=0 use Q>=1, else Q<=.7n. Every resulting n exponent is <=0 (75 strictly negative, one zero). The factor 2 for Jrest is 12/6. The engine's `ub_pow` is a strict rational upper bound: with p/q=x^h, integer r=floor(sqrt(p*10^24/q))+1 implies (r/10^12)^2>p/q even for negative h, provided x>0. All x values positive. Exact original total:

    106406091487627554731389841529385828363919 / 7119140625000000000000000000000000000000
    = 14.946479791952074... < 14.95 < 16.

Separate conservative independent reconstruction gives 14.946531935809... <14.95. These are exact rational comparisons, decimals for display. Dropping the negative −69s² term after rearranging G is valid. Thus no flaw found in the conditional infinite tail proof. CSV provides complete ledger; independent checks and original trace are both supplied.

### Proposition 10 and n=2

Independent exact finite check regenerated all 5,895,545 triples by different loop order (z then x, with y determined), excludes 197 designated Hn, prunes via exact integer test, and certifies all 19,000 retained non-Hn cases. A separate count formula for each n is floor((3n−2)^2/4), obtained by summing floor(s/2) for s=2,...,3n−2; summing over n=3,...,199 gives 5,895,545. Integer filter 48mn² >= (12n²−3n−2)² is exact; the fixed n<=199 bounds both sides by 144*199^4<2^63. Floats only propose root brackets; exact integer signs certify four disjoint simple-root intervals, SymPy exact rational isolation handles repeated-root fallback. Independent additional check certified all 11,955 non-Hn paw configurations for n=3..8 without using density pruning. Minimum certified margin across these exact root-certified cases is 742262407/900000000 > 0.8247, at n=3, paw(2,3,3,1). This is a lower bound, not an exact value of the true distance and not asserted as the global min among all density-excluded large-order graphs. Independent graph-atlas check certifies H2 unique among the 155 eligible atlas representatives. Completeness of the atlas is imported, not independently reconstructed.

## Literature audit

- Original question: Jovanović, Sedlar, Škrekovski, arXiv:2610.18636v2. https://arxiv.org/abs/2610.18636v2 . Direct arXiv v2 open failed during this audit; indexed copy at https://arxiv.cnoctave.top/pdf/2610.18636 confirms Conjecture 20 includes both limits and explicitly proposes the lambda2 route. This is antecedent, not a claim of priority.
- A. Mohammadian and V. Trevisan, Some spectral properties of cographs, Discrete Mathematics 339(4) (2016), 1261–1264. https://doi.org/10.1016/j.disc.2015.11.005 . Publisher abstract confirms no adjacency eigenvalues in (−1,0).
- E. Ghorbani, Spectral properties of cographs and P5-free graphs, https://arxiv.org/abs/1602.02069 ; https://doi.org/10.1080/03081087.2018.1466865 . Confirms characterization through induced subgraphs.
- A. Torgašev, Graphs with Exactly Two Negative Eigenvalues, Math. Nachr. 122 (1985), 135–140. https://doi.org/10.1002/mana.19851220113 . Publisher abstract classifies connected graphs with two negative eigenvalues by nine canonical graphs. Review full text to compare definitions and exact subset; no claim of inspecting full classification here.
- V. Nikiforov, Some inequalities for the largest eigenvalue of a graph, Combinatorics, Probability and Computing 11 (2002), 179–189. Spectral Turán inequality; used with ordinary Turán bound.
- Focused searches did not locate another complete solution to the Manhattan question. This does not establish novelty. Rev5 already acknowledges the 4 Nov 2026 Problem 21 preregistration. Do not erase that disclosure.

## Executed vs not executed

Original short scripts: step4_hn_formula, step1_cograph_reduction, step2_reduction_exact, check_identities, paw_identities, check_manuscript_formulas, step3_tripartite 25, step3_hn_check, step3_n2 and step3_crosscheck (7 mutations) all rerun, exit 0. Original engine traced. Original paw short-run exploit and n2 mutation both reproduced. Independent tail, finite paw, all small paw and n2 checks rerun. Original full 19,000-case Sturm run and entire 25–30 minute VERIFY.sh were NOT rerun; the former was independently re-certified instead. Problem 21 and Euclidean proof not re-audited end-to-end in this round. No formal verification or human review. No claim that a checksum establishes proof validity.

## Release gate

Keep rev5 and rev6 frozen. Fix V1/V2, mathematical statement gaps M1–M8, and remaining disclosure/hardening recommendations. Produce a separately versioned candidate archive; include alternative scripts, exact monomial ledger, logs and clear scopes. Re-run full verifier from final extracted archive, assert coverage counts and new targeted mutation failures, regenerate manifests last, and verify fresh clone. Do not publish or change prior GitHub release without author approval. Ask an independent human expert to review mathematics. Figures are illustrations of results/coverage, not additional proof evidence.
