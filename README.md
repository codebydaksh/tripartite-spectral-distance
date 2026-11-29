# Problem 21 and Conjecture 20 (both cases, p = 1 and p = 2) of arXiv:2610.18636

[codebydaksh](https://github.com/codebydaksh)

**Status: computer-assisted candidate proofs, submitted for independent mathematical scrutiny.** They have not been peer reviewed or formalised in a proof assistant. Their novelty is not established, and the authors of the source paper have not yet assessed them. AI assistance (ChatGPT, OpenAI; Claude, Anthropic) was used throughout and is disclosed in all three manuscripts; the author takes responsibility for all claims.

## What is claimed
The source paper is I. M. Jovanović, J. Sedlar, R. Škrekovski, *Disproving two conjectures on the cospectrality of complete tripartite graphs*, arXiv:2610.18636v2.

| Question in the source paper | Claim in this archive | Manuscript |
|---|---|---|
| **Problem 21** | Every graph of order N ≥ 6 with adjacency rank ≥ 6 has Σ_{i=2}^{N−2} λᵢ² ≥ β = 8 − (√5 + √(93+32√3))/2 ≈ 0.79046 (sharp). So σ⁽²⁾(K_{n,n,n}, H) < β forces rank ≤ 5, and connectedness is not needed. | `problem21/original_package/Problem21_Proof.pdf` (3 pp.) |
| **Conjecture 20, p = 2** | For every n ≥ 3, Hₙ = (n−1)K₁ ∨ (K₁ ∪ K_{n,n}) is the unique graph on 3n vertices, other than K_{n,n,n}, minimising σ⁽²⁾; the minimum tends to ½. The proof uses the Problem 21 result for rank ≥ 6. | `conjecture20/manuscript/Conjecture20_Euclidean.pdf` (5 pp.) |
| **Conjecture 20, p = 1** (rev7) | For every n ≥ 3, Hₙ is the unique graph on 3n vertices, other than K_{n,n,n}, minimising σ⁽¹⁾; every other graph has σ⁽¹⁾ ≥ 1 + 2/(3n), while 1 < σ⁽¹⁾(Hₙ) < 1 + 2/(3n), so the minimum tends to 1. Route: competitors are cographs with ≤ 2 negative eigenvalues, hence complete tripartite graphs or paw blow-ups (plus isolated vertices), and both families are settled by exact identities. Revision 2 incorporates an independent AI-assisted referee audit (`conjecture20_manhattan/RESPONSE_TO_REFEREE_rev6.md`). | `conjecture20_manhattan/manuscript/Conjecture20_Manhattan.pdf` (6 pp.) |

## Verify
```
bash VERIFY.sh
```
**Requirements:** bash, Python ≥ 3.10 with `networkx` and `numpy` (`pip install networkx numpy`), g++ with C++17, and `sha256sum` and `cmp` (GNU coreutils / diffutils). `matplotlib` is needed only to regenerate the illustrations. No network access and no computer-algebra system are needed.

**Time:** about 25–30 minutes on 2 cores (the Manhattan part adds about 17 minutes). A log is written to `logs/`.

**Fail-closed:** every check is a separate step, and the first failing step aborts with a nonzero exit status. `conjecture20/qa/test_fail_closed.sh` demonstrates this on corrupted copies.

**Integrity only:** `VERIFY_STOP_AFTER=integrity bash VERIFY.sh` checks the SHA-256 manifest and stops.

## How the computations are checked (scope stated precisely)
| Finite claim | Primary exact certificate | Additional independent check |
|---|---|---|
| rank-4 reduced-graph list (9 graphs) | inverse-parametrisation enumeration | **second proof**: induced-subgraph lemma + all 1,253 graphs on ≤ 7 vertices |
| rank-5 lemma (≥ 0.59596) | Sturm, exact rational comparison | separate inertia-based script |
| small orders 3 ≤ n ≤ 19 (259,691,728 weight vectors; 1,653 certificates) | Sturm | separate enumeration (same 1,670 survivors) and **all 1,653** re-certified by Sylvester inertia |
| paw family, 20 ≤ n ≤ 1500 (5,403,046 certificates) | exact sign tests | direct enumeration confirms the domain size for every n; **2,054 selected** members re-certified by inertia |
| tail theorem, n ≥ 1000 | exact constants over all 96 monomials | **no second proof**: exact search of 3,150 extreme configurations, no violation |
| σ(Hₙ) < 0.5748 | Sturm + polynomial positivity | bisection |
| **Manhattan:** tripartite family, all n ≥ 3 | proof by hand; exact check of its inequalities | exact enumeration for n ≤ 25 (81,180 graphs) |
| **Manhattan:** paw family, w = 1, n ≥ 200 | exact bounding of all 76 monomials of one identity (ledger `engine_term_ledger.csv`) | independent AI referee reconstruction (bound 14.94653 < 16); 16 mutation/negative controls; **no hand proof** |
| **Manhattan:** paw family, n < 200 (5,895,545 triples incl. 197 Hₙ; 5,876,348 density-rejected; 19,000 root-certified; all counts asserted) | exact density test plus Sturm enclosures (disjointness checked) | full enumeration over all w, t for n ≤ 8 (11,955); all 19,000 and 11,955 re-certified independently by the AI referee |

## Contents
| Path | What |
|---|---|
| `problem21/` | Problem 21 note (`original_package/`: manuscript, certificates, verifiers, with the 21 Nov 2026 mathematics unchanged and author attribution added), `independent_checks/`, `REFEREE_GUIDE_P21.md` |
| `conjecture20/manuscript/` | Conjecture 20 manuscript (`.tex`/`.pdf`), errata of revision 1 |
| `conjecture20/primary_checks/`, `certificates/`, `independent_checks/`, `qa/` | exact checkers, certificate tables, second checks, mutation and fail-closed tests |
| `conjecture20/REFEREE_GUIDE_C20.md` | guide to the most delicate lemmas |
| `conjecture20_manhattan/` | Manhattan case (p = 1): manuscript Revision 2 (`.tex`/`.pdf`), exact checks and logs (`checks/`; preserved rev6 originals in `checks/original_rev6/`), research notes (`notes/`), `REFEREE_GUIDE_MANHATTAN.md`, `COVERAGE_AND_DEPENDENCY_LEDGER_MANHATTAN.md`, `RESPONSE_TO_REFEREE_rev6.md`, `HOW_WE_SOLVED_IT_for_reviewers.md`, and the independent referee material as supplied (`independent_referee_review_rev6/`) |
| `ledgers/` | proof-dependency and coverage ledger, hostile referee report, literature and priority audit, Lean decision |
| `explainer/` | plain-language explanation and labelled illustrations (illustrations are not evidence) |
| `hashes/` | SHA-256 manifest of this archive; original working-file provenance retained privately |
| `LIMITATIONS.md`, `CHANGELOG.md` | open issues; revision history |
| `AUTHORS.md`, `CITATION.cff`, `LICENSE`, `LICENSE-CC-BY-4.0.md`, `LICENSING.md` | attribution, citation, licences |

## Licence
Code (`*.py`, `*.cpp`, `*.sh`, `*.yml`): **MIT** (`LICENSE`). Manuscripts, documentation, figures, certificate and data files: **CC BY 4.0** (`LICENSE-CC-BY-4.0.md`). See `LICENSING.md`.

## Cite
See `CITATION.cff` (GitHub shows a "Cite this repository" button). Repository: https://github.com/codebydaksh/tripartite-spectral-distance

## Distribution history

Problem 21 and the squared Euclidean case of Conjecture 20 were first released by this project on 25 November 2026 (IST). This distribution includes the subsequent Manhattan case and additional verification and manuscript corrections. Earlier artifacts and verification records are preserved.
