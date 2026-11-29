# Unresolved mathematical and reproducibility limitations

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

## Mathematical
- **No human expert has checked the arguments.** The audits were made by AI systems. Two lemma statements were found false or imprecise by an external (AI) review and corrected in rev1; similar errors may remain.
- **Most fragile points:** completeness of the rank-4 reduced-graph list; two-sided interlacing applied to capped blow-up patterns; use of Nikiforov's inequality as a necessary condition bounding every finite search; the root-identification sign logic for the paw quartic; the domain derivation and constants of the tail theorem (n ≥ 1000); the analytic rank-3 argument (n ≥ 8).
- **The tail theorem has no independent second proof.** Only an exact search of 3,150 extreme configurations was made.
- **The 5,403,046 paw certificates are produced by one program.** A second program confirms the domain size per n and re-certifies 2,054 selected members, not all of them.
- **The Problem 21 7-vertex step relies on an exhaustive computer census.** No structural proof is known to us.
- **Manhattan case (p = 1), not reviewed by a human expert.** An independent **AI-assisted** referee audited rev6 and found no fatal mathematical error, but did find two fail-open software defects; these are fixed in rev7 (see `conjecture20_manhattan/RESPONSE_TO_REFEREE_rev6.md`). Remaining fragile points:
  - the bounding engine for paw blow-ups when n ≥ 200: a program-assisted bound with two agreeing implementations, but **no hand proof**;
  - the structural classification in Lemma 4;
  - reliance on the Mohammadian–Trevisan theorem (DOI 10.1016/j.disc.2015.11.005, verified; the volume, issue and pages 339(4) 1261–1264 were supplied by the referee and not confirmed by us).
- **The referee's SymPy scripts are not run by `VERIFY.sh`**; their logs are preserved as supplied.
- **Novelty of the p = 1 argument is not established.** A search on 25 Nov 2026 found no prior resolution.
- **Priority and novelty are not established.** A public plan for Problem 21 with a similar strategy exists (GitHub the-omega-institute/trureturing #26696, 4 Nov 2026).

## Reproducibility
- Exact lower bounds in `conjecture20/independent_checks/small_n_certificates_inertia.csv` come from floating-point proposals that are then checked exactly, so their digits may differ across platforms. Validity does not depend on them.
- Tested on one Linux environment (see `ENVIRONMENT.md`) only. Windows needs WSL or a POSIX shell.
- Some original exploratory scripts from the research process are not included and are not claimed.
- No formal verification (Lean or similar) has been done.
