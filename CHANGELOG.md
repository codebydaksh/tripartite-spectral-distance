# Changelog

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

## rev7 (25 Nov 2026): Manhattan case corrected after an independent referee audit; supersedes the unpublished rev6
- **Software (release-blocking findings V1, V2 fixed):**
  - The production paw verifier takes no arguments, refuses overrides, aborts at the first failure, and asserts every coverage count against independent closed forms.
  - `step3_n2.py` is now fail-closed.
  - `exact.eigen_intervals` verifies that root enclosures are disjoint and refines them if not (V3).
  - Diagnostics are enforced (V4).
  - 16 mutation and negative controls, including both rev6 exploits.
  - The engine term ledger is printed and checked byte-for-byte.
- **Manuscript Revision 2:**
  - Theorem 1 now proves σ ≥ Tₙ for every other graph (Lemmas 3–4 assume σ < Tₙ), and 1 < σ(Hₙ) < Tₙ with the limit 1.
  - The empty graph is excluded; (II) is derived modulo (I); Q ≢ 2 (mod 3) is proved.
  - Lemma 7 now covers inertia and the factorisation of φ; Prop. 8 proves positivity of the denominator.
  - Exact counts (5,895,545 triples incl. 197 Hₙ); certified margin stated as > 0.8247.
  - Bibliography completed; Torgašev credited.
- **New:**
  - `RESPONSE_TO_REFEREE_rev6.md` and `COVERAGE_AND_DEPENDENCY_LEDGER_MANHATTAN.md`;
  - the referee material, preserved as supplied;
  - the original rev6 code, preserved in `checks/original_rev6/`.
- The brief no longer claims a proved constant gap (M8). Research notes keep historical banners.
- rev6 (ZIP SHA-256 7d831b0c…733d3) was never published and is superseded. Every rev5 file other than README, CHANGELOG, CITATION, LIMITATIONS, VERIFY.sh, .gitignore and the manifest is byte-identical to rev5.

## rev6 (25 Nov 2026, never published; superseded by rev7): Manhattan case (p = 1) of Conjecture 20 added
- New folder `conjecture20_manhattan/`: manuscript (5 pp.), exact checks with logs, research notes STEP1–STEP4, and `REFEREE_GUIDE_MANHATTAN.md`.
- `VERIFY.sh` gains section 6 (Manhattan). README, CITATION, LIMITATIONS and `.gitignore` are updated.
- Every rev5 file is unchanged except `README.md`, `CHANGELOG.md`, `CITATION.cff`, `LIMITATIONS.md`, `VERIFY.sh`, `.gitignore` and the manifest. Mathematics of Problem 21 and of p = 2 unchanged.

## rev5 (24 Nov 2026): repository link everywhere (mathematics and code logic unchanged)
- The repository URL https://github.com/codebydaksh/tripartite-spectral-distance added to every author header (all `.md`, `.py`, `.cpp`, `.sh`, `.yml` files), the CC BY notice, the title block and PDF metadata (Title, Author, Subject) of both manuscripts (PDFs recompiled; Conjecture 20 manuscript is now Revision 5, page counts unchanged: 5 and 3).
- Added `.gitattributes` (`* -text`): stops git end-of-line conversion, which would have changed the bytes of the CRLF certificate CSVs and broken `VERIFY.sh` for anyone cloning, especially on Windows. Added `.gitignore` for files `VERIFY.sh` creates (`__pycache__/`, `logs/*.log`).
- Problem 21 inner manifest `problem21/original_package/SHA256SUMS.txt` and the release manifest regenerated.
- Unchanged byte-for-byte: all certificate tables, data files, logs, figures and `hashes/ORIGINALS_SHA256.txt`.

## rev4 (24 Nov 2026): licensing and citation (mathematics and code logic unchanged)
- Licences applied with the author's approval: MIT for code (`LICENSE`), CC BY 4.0 for manuscripts, documentation, figures and data (`LICENSE-CC-BY-4.0.md`, `LICENSING.md`). `LICENSE_PROPOSAL.md` removed.
- `CITATION.cff` points to the repository https://github.com/codebydaksh/tripartite-spectral-distance and declares both licences.
- README: licence, citation and repository sections. The full verification log of each release is published as a separate release asset (a ZIP cannot contain the log of its own verification).

## rev3 (24 Nov 2026): publication gate fixes (mathematics unchanged)
Fixes from an external audit of rev2:
1. **rev2 integrity defect.** In the rev2 ZIP, the six illustration files did not match its own SHA-256 manifest. The figure script was not byte-reproducible (random SVG ids and embedded dates), and rev2 was verified from a working copy rather than from the extracted final ZIP. Fixes: figures are now deterministic (fixed SVG hash salt, no date or software metadata), and the final ZIP is verified after extraction.
2. **`VERIFY.sh` is now fail-closed.** All `A && B` chains are removed. They let a failing command continue under `set -e`, so a failed hash or table comparison could pass unnoticed. Every check now runs through `step`/`same`, which abort on failure.
3. `scalar_inequalities.py`, `hn_and_rank3.py` and `negative_controls.py` now exit nonzero when a check fails. Previously they only printed "FAILED".
4. New fail-closed tests (`conjecture20/qa/test_fail_closed.sh`): corrupted file, corrupted certificate table, deleted file, altered manifest hash, empty manifest, failed comparison, failing step. New mutation tests: a false scalar inequality, a false Hₙ bound, and a disabled negative control must each give a nonzero exit.
5. The rank-5 threshold is now certified as ≥ 0.59596 by exact rational comparison (previously > 0.59 was checked and a stronger decimal printed).
6. The rank-3 finite range is stated as 3 ≤ n ≤ 12, which is what this archive verifies (overlapping the analytic range n ≥ 8). The earlier "3 ≤ n ≤ 40" referred to a run not included here.
7. Page counts and provenance statements corrected: the Problem 21 note is 3 pp. after attribution, and is no longer byte-identical to the 21 Nov package.
8. The scope of the independent checks is stated precisely in the manuscript (Section 7), README, referee guide and ledgers.
9. Internal verdict labels replaced by "computer-assisted candidate proof, submitted for independent mathematical scrutiny".
10. Private correspondence drafts and local machine paths removed from the public archive.
11. Added `LICENSE_PROPOSAL.md`, `LIMITATIONS.md` and this changelog; README rewritten for public use; `CITATION.cff` version updated.

## rev2 (24 Nov 2026)
Author attribution (codebydaksh, github.com/codebydaksh) added throughout. *Contains the integrity defect fixed in rev3.*

## rev1 (23 Nov 2026)
Corrected statements of Lemmas 2.2–2.4 and 4.1. Lemma 2.3's "every c ≥ √(3/5)" was false and needs c ≤ 2n (found by external review). No use in the proof was affected.

## release candidate (23 Nov 2026)
First complete package.
