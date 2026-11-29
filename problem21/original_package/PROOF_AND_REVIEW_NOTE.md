# Problem 21: proof-chain and release note (round 4)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

Date: 2026-11-21. **Authority for the mathematics:** `Problem21_Proof.pdf` (`Problem21_Proof.tex`). This note explains the dependencies and does not supersede the mathematical paper.

## Statement

For a finite simple graph $G$ with $N\ge6$ and $\operatorname{rank}A(G)\ge6$, the middle ordered adjacency spectrum obeys

$$\sum_{i=2}^{N-2}\lambda_i(G)^2\ge\beta,
\qquad \beta=8-\tfrac12\sqrt5-\tfrac12\sqrt{93+32\sqrt3}\approx0.790463203194360821896.$$

This forces rank at most five whenever a graph on $3n$ vertices has squared ordered-spectral distance less than $\beta$ from $K_{n,n,n}$; in particular it proves the source's Problem 21 threshold $2/3$. It is not a proof of Conjecture 20.

## Logical chain

1. **Principal rank (general algebra):** a real symmetric matrix of rank $r$ has a nonsingular principal $r\times r$ minor, by the characteristic-polynomial coefficient/principal-minor identity.
2. **Jacobi descent (general algebra):** a nonsingular symmetric matrix of order $m\ge3$ has a nonsingular principal minor of order $m-1$ or $m-2$, by the complementary-minor identity applied to its inverse. Thus rank $\ge6$ gives a nonsingular induced graph on six or seven vertices.
3. **Local seven-to-six certificate:** all labelled seven-vertex adjacency matrices were checked by exact integer determinants; no nonsingular graph has all its six-vertex induced adjacency matrices singular. The fixed-order calculation combined with step 2 establishes a six-vertex witness for **arbitrary** graph size.
4. **Local six-vertex certificate:** exact census identifies 56 nonsingular six-vertex characteristic polynomials. For each, rational congruence/inertia certifies a lower bound for $(\theta_2)_+^2+(\theta_3)_+^2+(-\theta_4)_+^2$, all exceeding $3/4$. The extremal spectrum is represented by edge mask 703; the upper bracket on that example falls strictly below every other certificate's lower bound. The graph is $K_1\vee(P_4\cup K_1)$. The reciprocal quartic factor yields the exact radical for $\beta$.
5. **Interlacing (general algebra):** $\lambda_2(G)\ge\theta_2$, $\lambda_3(G)\ge\theta_3$, $\lambda_{N-2}(G)\le\theta_4$. Since the three indices are distinct for $N\ge6$ and signs are handled before squaring, the middle sum is at least the local certificate $\beta$.
6. **Spectral distance:** the $3n-3$ middle eigenvalues of $K_{n,n,n}$ are zero; dropping all nonnegative boundary terms completes the corollary. Connectivity is unused.

## Exact release evidence

- `hardened_recheck.py` verifies polynomial/certificate coverage independently, with no third-party dependencies.
- `verify_inertia_primary.py` verifies thresholds and the extremal sign/upper-bound inequalities without Sturm or numeric eigenvalues. `inertia_certificates.csv` is the *primary compact* local certificate; it contains one row per nonsingular spectrum (mask, three rational thresholds, inertia counts, squared lower bound).
- `verify_seven_vertex_all_masks.cpp` is the *primary* local structural certificate, requiring exact determinants, not the NetworkX atlas.
- `verify_certificate_sturm.py` and `verify_sharp_beta.py` remain independent, redundant arithmetic checks.
- `run_all.sh` first checks archived hashes, then runs all the proof-dependent checks and the remaining tests. `README.md` specifies optional dependencies.

## Limitations

- A human mathematical referee has not accepted the paper, and Lean has not verified it. No stronger general theorem is inferred from numerical graph cases.
- The unique minimizing **six-vertex spectrum** does not classify all graph extremizers at general $N$.
- $F_*$ is connected at order 6, but the explicit sharp witnesses for larger orders are disconnected; connected optimization is not established.
- No new Manhattan-distance statement, no proof of Conjecture 20, and no exclusive-first-discovery assertion is made.
- The November 4 public GitHub issue predates our work, but documents a plan rather than a retrievable complete proof. Its impact on priority remains unresolved.
