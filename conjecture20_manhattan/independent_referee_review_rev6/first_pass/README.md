# Independent Manhattan referee calculations

25 November 2026. Reconstructed from the supplied five-page manuscript, not from the author's unpublished rev6 source. These are AI-assisted supplementary checks, not human expert review or formal verification.

Run with Python 3, SymPy, NumPy and NetworkX; do not use Python -O:

    python check_symbolic_and_tail.py
    python check_finite_paws.py
    python check_n2_atlas.py

The first script checks the expansion of J and all coefficients of G against the printed Appendix and bounds each monomial using exact rational arithmetic. The conditional domain (1 <= Q <= 0.7n, n >= 200, bounds on c, P, s and D) must be justified by the analytic argument. Floating-point decimals in its output are presentation only. The second script independently enumerates x <= y, z >= 1, w=1 and t=0, excluding H_n for the certificates; the total 5,895,545 includes H_n for each n=3,...,199. It uses bounded int64 arithmetic for the edge filter and exact Python integer sign tests on disjoint rational intervals (floating-point eigenvalues merely propose endpoints); exact SymPy root isolation handles repeated roots in the n=3 all-paw enumeration. The third uses the published graph atlas via NetworkX; atlas completeness is imported, not independently re-enumerated. Scripts use assertions with an explicit guard against optimized execution. The original engine(), original logs, full release ZIP, and original verifier were not supplied, so cannot be audited here. The scripts do not establish novelty or validate the separate rev5 Euclidean and Problem 21 proofs.
