# A plain-language explanation

**Author:** codebydaksh · GitHub: [https://github.com/codebydaksh](https://github.com/codebydaksh) · Repository: [https://github.com/codebydaksh/tripartite-spectral-distance](https://github.com/codebydaksh/tripartite-spectral-distance)

*The pictures here explain the ideas. They are not evidence: the proofs are in the manuscripts, and they still need checking by independent mathematicians.*

**Complete tripartite graphs.** Draw dots in three groups and connect every pair of dots that sit in different groups. With n dots in each group this is K_{n,n,n}. Figure 1 (left) shows n = 3: 9 dots and 27 lines.

**Why eigenvalues can compare graphs.** A graph can be written as a table of 0s and 1s (1 = "these two dots are joined"). That table has special numbers, its eigenvalues. Sorted from largest to smallest, they act like a fingerprint. To compare two graphs with the same number of dots, line up their fingerprints, subtract position by position, square the differences and add them up. That total is the squared spectral distance σ. Figure 2 does this for K₃,₃,₃ and H₃, giving σ ≈ 0.575.

**What Conjecture 20 asks.** Of all the other graphs with 3n dots, which one has the fingerprint closest to K_{n,n,n}'s? For years the guess was K_{n−1,n,n+1}. In 2026 Jovanović, Sedlar and Škrekovski showed a different graph, Hₙ (Figure 1, right), is closer. They conjectured it is the *unique* closest one.

**What Problem 21 asks.** The *rank* counts how many eigenvalues are not zero; roughly, how many different "kinds" of dot the graph has. Problem 21 asks: if a graph is very close to K_{n,n,n} (σ < 2/3), must its rank be at most 5?

**Why rank helps.** Every graph has a rank, and graphs of small rank are very structured. They are copies of a handful of small shapes in which each dot has been "cloned" some number of times. High-rank graphs must contain a small, rigid piece whose eigenvalues force them to be far away. So the problem breaks into cases (Figure 3):
- rank 6 or more: always at distance ≥ 0.79 (Problem 21);
- rank 5: always ≥ 0.596;
- rank 3 or less: always ≥ 0.6, except K_{n,n,n} itself;
- rank 4: nine possible shapes. Eight are ruled out, and in the ninth (the "paw", a triangle with a tail) every member except Hₙ is ruled out, by algebra for large n and by exact computer arithmetic for the rest.

**What the results claim.** For every n ≥ 3, Hₙ is the closest graph to K_{n,n,n}, and the only one. The distance tends to ½. The other half of Conjecture 20, which uses plain differences instead of squares, is **not** covered.

**Why human review still matters.** The arguments were developed and checked with AI assistance, and parts rely on large exact computations. Agreement between programs, including independently written ones, shows the arithmetic is right. It cannot show that the cases were split correctly or that no hypothesis was misapplied. Only careful reading by independent experts can establish that, and until then these are claims, not accepted theorems.

Figures: `fig1_K333_and_H3.(png|svg)`, `fig2_eigenvalues.(png|svg)`, `fig3_rank_case_split.(png|svg)`; regenerate with `python3 make_figures.py`.
