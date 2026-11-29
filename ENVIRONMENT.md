# Environment used to produce the release candidate

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

| Component | Version |
|---|---|
| OS | Linux 6.18 x86_64 (cloud workspace) |
| Python | 3.13.18 (stdlib `fractions` for all exact arithmetic) |
| networkx | 3.7 (graph6 parsing, graph atlas, isomorphism tests only) |
| numpy | 2.5.3 (float *proposals* of thresholds and vectorised enumeration with int64; never decides) |
| matplotlib | 3.11.2 (figures only) |
| g++ | 13.3.0, `-O2 -std=c++17` |
| pdfTeX | 3.141592653-2.6-1.40.25 (TeX Live 2023) |
| coreutils sha256sum | 9.4 |

Not used: sympy, mpmath, nauty, Lean, network access.

Determinism: every load-bearing table except `independent_checks/small_n_certificates_inertia.csv` is integer-only and reproduced byte-for-byte by `VERIFY.sh`. The exact lower bounds in that CSV come from float-proposed rational thresholds, so their digits may differ across platforms. Each bound is still checked exactly, and validity does not depend on those digits.
