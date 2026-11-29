# Adversarial review triage and changes — 21 November 2026

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

Source under review: user-provided `Pasted text(20261121-070441).txt` with two reviewer narratives. We treat reviewers' statements as **claims to verify**, not facts.

| Claim | Finding | Action |
|---|---|---|
| "100% rock solid / zero chance of error" | Unjustifiably categorical. The proof has multiple independent certificates but no human referee or Lean kernel. | Rejected the absolute assurance. |
| GitHub preregistration might be hallucinated | **Incorrect**. GitHub connector fetched issue #26696, created 2026-11-04T22:56:37Z, unchanged, open, zero comments. It contains a proof outline, claim of checks, and a Lean *statement*, not a verified full Lean proof. | Kept accurate provenance in README; dropped blanket "blocks priority" claims. Earlier unretrievable SHA does not make the issue nonexistent. |
| Preregistration by itself earns theorem priority | Not established. A proposed approach is different from a completed and available proof; exact chronology of any unexamined experiments remains unknown. | No exclusive-priority assertion, no concession to another completed proof. |
| Four files missing from round-3 ZIP | **Incorrect for archived release**: `verify_seven_vertex_all_masks.cpp`, `verify_sharp_beta.py`, `verify_exact.py`, and `run_review_round3.sh` were all in the actual archive. A reviewer may have received an incomplete selection. | New release includes all claimed files and one clear driver `run_all.sh`. |
| Atlas checker unsafe under `python -O` and import | Correct. | Explicit optimization guard, runtime `need()` conditions, `main()` guard. Optional only. |
| Old PDF and Markdown disagree | Correct. | Replaced old competing PDFs with one authoritative two-page `Problem21_Proof.pdf`, plus matching text note. |
| Radical $8-(\sqrt5+\sqrt{93+32\sqrt3})/2$ | Correct: derived symbolically from the reciprocal quartic; high-precision comparison also agrees. | Included exact radical and a derivation. |
| Barrett Theorem 5.1 gives a wholly analytic proof | **Incorrect**. Published Section 5 explicitly reports finite computer searches at small orders; its theorem does apply but its proof is not wholly computation-free. | General Jacobi descent + exact independent 7-vertex census used instead; Barrett cited as historical alternate. |
| Lead with 56-class exact inertia certificate | Sounder, narrower trusted computational proof surface for the local lemma. | New `inertia_certificates.csv` and `verify_inertia_primary.py`; original Sturm checks become secondary. |
| No hash check / runner | Incorrect for prior actual ZIP, which contained a driver and SHA256 manifest. | New driver checks all frozen hashes and presents one supported command. |
| Additional mutation tests needed | Software improvement, not mathematical discovery. | Added shifted/widened/swapped root-interval tests and inflated-bound test; hash verification and Python -O negative test. |
| Manhattan $\ell^1$ sharpness | Not established. Previous $1$ bound is valid but not sharp by the offered $K_6$ example. | Removed tangential $\ell^1$ check and paper discussion. |
| $F_*$ connected at $N=6$ | True. Equality witnesses for $N>6$ via isolates are disconnected. | Wrote precise qualification. |
| Lean should be completed immediately | Not necessary for a computer-assisted manuscript or the current priority gate. | No Lean claim, no costly Lean development. |

**Source status:** Original paper: [arXiv:2610.18636](https://arxiv.org/abs/2610.18636). Earlier public issue: [the-omega-institute/trureturing #26696](https://github.com/the-omega-institute/trureturing/issues/26696). Independent review and author inquiry remain necessary before public originality claims. Nothing in this package implies an upload, external contact, or submission has occurred.
