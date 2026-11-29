# Problem 21: proof and exact reproducibility package (review revision 4)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Research snapshot:** 21 November 2026. **Status:** Candidate complete computer-assisted mathematical proof of Problem 21 from Jovanović, Sedlar and Škrekovski, [arXiv:2610.18636v2](https://arxiv.org/abs/2610.18636), awaiting qualified independent review and an external priority check. **Not** Lean-verified, journal-refereed, or an exclusive-priority claim.

## One authoritative manuscript

- `Problem21_Proof.pdf` / `Problem21_Proof.tex` — one consistent two-page mathematical paper, including the sharp universal constant, Jacobi reduction, exact finite lemmas, proof, corollary, equality witnesses and limitations. The old contradictory PDFs were deliberately removed.
- `PROOF_AND_REVIEW_NOTE.md` — proof dependency summary and interpretation of the executable checks; contains no competing theorem statement.
- `REVIEW3_DECISIONS.md` — response to the two submitted reviews, including corrections of claims that do not survive source inspection.

## Single reproducibility command

On Linux/macOS with Bash, Python **3.10+** and a **C++17** compiler (`g++`):

```bash
bash run_all.sh
```

No network connection, NumPy, NetworkX, SymPy, or Lean is needed for the main verifier. The runner first checks `SHA256SUMS.txt`, then checks graph-to-table completeness, rational inertia thresholds, the sharp constant, the independent Sturm root isolation, negative interval mutations, the exact seven-vertex structural census, and C++/Python census parity. It refuses Python optimization. The final line is `PROBLEM 21 RELEASE VERIFICATION PASSED` if all checks pass. Report any failure as a failure; do not copy success lines from saved logs.

**Proof dependencies:**
1. `hardened_recheck.py` independently exhausts 32,768 labelled six-vertex graphs and establishes polynomial/certificate coverage.
2. `verify_inertia_primary.py` consumes `inertia_certificates.csv` and checks all rational spectral thresholds by Sylvester inertia. It also certifies the exact extremal bracketing, uniqueness of the minimizing *spectrum*, and the extremal inertia $(3,3,0)$.
3. `verify_seven_vertex_all_masks.cpp` checks the fixed 7-to-6 obstruction by exact integer Bareiss determinants on $2^{21}$ labelled seven-vertex graphs. The mathematical Jacobi descent then makes the conclusion valid at **arbitrary graph order**.
4. Cauchy interlacing and the explicit spectrum of $K_{n,n,n}$ finish the universal proof on paper. This step is *not* proof-kernel-checked.

**Redundant checks:** `verify_certificate_sturm.py` provides independent exact polynomial/root verification; `verify_sharp_beta.py` checks the narrow extremal root intervals; `test_interval_mutations.py` checks that invalid intervals/bounds are rejected; `inertia_and_seven_vertex_check.py --part-a-only` re-checks the local bounds via a second interface. The C++ six-vertex enumerator must reproduce the archived polynomial CSV byte-for-byte.

**Optional (not load-bearing):** `python3 independent_atlas_check.py` and `python3 inertia_and_seven_vertex_check.py` require `networkx` (the former also needs `sympy`). Both scripts refuse `python -O` and execute only under a `main()` guard. `verify_exact.py` is an optional SymPy certificate *generator*: its output is written to `rational_certificates_REGENERATED_optional.csv`, not over the frozen certificate.

## Main result and scope

For any finite simple graph $G$ on $N\ge6$ vertices with adjacency rank at least six,

$$
\sum_{i=2}^{N-2}\lambda_i(G)^2 \ge
\beta=8-\frac{\sqrt5+\sqrt{93+32\sqrt3}}2\approx0.7904632031943608>\frac34>\frac23.
$$

This proves the rank implication of Problem 21, even for disconnected competitor graphs. The bound is sharp across general simple graphs for every $N\ge6$, attained by $F_*\cup(N-6)K_1$, with $F_*=K_1\vee(P_4\cup K_1)$. At $N=6$, $F_*$ itself is connected; for $N>6$ the supplied equality witnesses are disconnected. **No claim** is made about the optimal spectral-distance threshold restricted to connected graphs, or about the original paper's Conjecture 20. The Manhattan $\ell^1$ tangent is omitted from the paper.

## Provenance and priority

GitHub [the-omega-institute/trureturing #26696](https://github.com/the-omega-institute/trureturing/issues/26696) **exists**; it was created **2026-11-04 22:56:37 UTC**, predating this research. It records an overlapping strategy, claimed machine checks, and a Lean statement *without a finished proof*. Its referenced experiments commit was not retrievable through the repository API in the prior inspection. This does **not** prove that an earlier complete theorem exists, and it does **not** establish exclusive priority for this work. The earlier issue belongs in the research provenance log; no priority has been conceded or claimed. See `REVIEW3_DECISIONS.md`.

The entire note is AI-assisted, and an independent mathematician should review the proofs and earlier literature before any publication. No repo upload, Zenodo DOI, e-mail, preprint, or journal submission is claimed here.
