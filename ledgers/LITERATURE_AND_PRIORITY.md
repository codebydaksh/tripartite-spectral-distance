# Literature and priority audit (searches made 23 Nov 2026)

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

**Scope and limits.** I ran web searches (general and arXiv-focused) and read the source paper's arXiv pages (abstract, HTML, v1 HTML), the GitHub issue and the experiments commit. MathSciNet, zbMATH, Google Scholar alerts, the authors' institutional pages and journal tables of contents were **not** systematically checked. Absence of a hit proves nothing.

## Primary source
- Jovanović, Sedlar, Škrekovski, arXiv:2610.18636. v1 (13–14 Oct 2026) was titled *Two conjectures on the cospectrality of complete tripartite graphs are false*; v2 (2–3 Nov 2026) is *Disproving two conjectures…*. Conjecture 20 and Problem 21 are as used here. The v1 abstract already notes that the rank-3 graphs are exactly the complete tripartite graphs plus isolated vertices, and that a **rank-four** graph beats the old conjectured minimiser. Our rank-based strategy is therefore natural, and close to the authors' own framing.

## Equivalent or older results used (credited, not claimed)
| Result | Source | Use |
|---|---|---|
| Spectral Turán inequality λ₁² ≤ 2(1−1/ω)m | Nikiforov, CPC 11 (2002) 179–189 | Lemma 2.3 |
| Graphs of rank 4; rank 5 | Chang, Huang, Yeh, LAA 434 (2011) 1793–1798; LAA 436 (2012) 4241–4250; independently Cheng–Liu (per later surveys) | our classification agrees (8 connected generators H1–H5, P4, P5, K4); we re-prove it |
| Cauchy interlacing; blow-up spectra | standard (e.g. Brouwer–Haemers 2012) | Lemmas 2.1, 2.5 |
| Principal rank / Jacobi complementary minors | standard; Barrett et al., LAA 459 (2014) on principal rank sequences | Problem 21 descent |
| Spectral distances, cospectrality | Jovanović–Stanić, LAA 436 (2012); Abdollahi–Zakeri, Ars Math. Contemp. 22 (2022) | background |

No published theorem was found that is equivalent to either main result (rank ≥ 6 ⇒ S ≥ β; Hₙ unique nearest graph for p = 2).

## Public related activity
| Item | Date | Classification |
|---|---|---|
| GitHub the-omega-institute/trureturing **#26696** (ElonSG) | opened 4 Nov 2026 | **Public, incomplete research plan** for Problem 21 (connected H) with the same high-level strategy (nonsingular induced 6/7-vertex subgraph → interlacing → certificates). Lean statement only, no proof. No mention of Conjecture 20. |
| Commit `f5a53e4` in trureturing-experiments (committer "loning") | date not shown | **Computational observation**: `check.py` checks identities and two integer certificates. Its own README says it is not the general proof. |

## Assessment
- **Problem 21.** No previously published complete proof found. A timestamped public plan with the same strategy predates our work. Accurate framing: "a complete computer-assisted proof; a closely related strategy was proposed publicly in #26696 (4 Nov 2026)." Do not claim the idea as first, and do not concede complete-proof priority to a plan.
- **Conjecture 20 (p = 2).** No prior resolution, partial result or public plan found. Novelty is plausible but **not established** until the authors and a systematic database search confirm.
- **Equivalence check.** Our Problem 21 result is a stronger statement (connectedness dropped; sharp constant). Our Conjecture 20 proof uses the older theorems listed above, which are credited.
