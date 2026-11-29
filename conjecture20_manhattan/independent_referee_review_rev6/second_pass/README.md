# Manhattan rev6 independent hostile referee supplement

Audit of the original uploaded `RELEASE_2026-11-25_rev6.zip` (SHA-256 `7d831b0c028b3d5f380f988caaa3df8a87ac785b8f7d5dcbc00f84c6478733d3`). This supplement is NOT a corrected research release. Do not replace or modify the original archive with it. No human expert review or formal verification is claimed.

Read `REFEREE_REPORT.md` and give `PROMPT_FOR_NEXT_AGENT.md` plus this ZIP and the original rev6 archive to the next agent. The earlier audit is superseded by this supplement, which also inspects the actual original engine. It includes new fail-open reproductions and separate independent checks.

## Reproduction (Python 3.13.5, NumPy 2.3.5, NetworkX 3.6.1, SymPy 1.14.0; Matplotlib for figures)

Run from extracted supplement with no `-O`:

```
python check_analytic_details.py
python check_symbolic_and_tail.py
python check_small_paws_all.py  # also runs main independent finite check
python check_n2_atlas.py
python audit_engine.py /path/to/extracted/RELEASE_2026-11-25_rev6 evidence/engine_term_ledger.csv
python reproduce_rev6_fail_open.py /path/to/extracted/RELEASE_2026-11-25_rev6
python make_figures.py
```

`audit_engine.py` executes the original source's prefix and traces the original engine; run only against the reviewed archive in an isolated workspace. The independent SymPy expansion is distinct from that trace. To reproduce the coverage exploit on a disposable original copy, cd to `conjecture20_manhattan/checks` and run `STEP3_ENUM_NMAX=12 python3 step3_paw.py 200 3`; this is not a production verification command. The optional n2 mutation is `H2 = K` inserted immediately before the `second=[...]` line in a temporary copy. Original scripts and full logs were not modified; captured outputs in `evidence/`. Full original Sturm loop and full end-to-end rev6 verifier not rerun here; alternative exact finite checker ran. Neither prior proof was re-reviewed end-to-end. Figures are pedagogical and not proof certificates.
