#!/usr/bin/env python3
# Author: codebydaksh (https://github.com/codebydaksh)
# Repository: https://github.com/codebydaksh/tripartite-spectral-distance
"""Reproducible figures for the layperson explainer (matplotlib + numpy + networkx).
Figures explain the mathematics; they do not prove anything."""
import numpy as np, networkx as nx, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
BLUE, ORANGE, INK, MUTED, GRID = "#2a78d6", "#eb6834", "#1f1f1e", "#6b6a64", "#e4e3de"
CREDIT = "codebydaksh · github.com/codebydaksh · illustration, not evidence"
plt.rcParams.update({"svg.hashsalt": "rev3-fixed-salt", "font.size": 11, "axes.edgecolor": MUTED, "axes.labelcolor": INK, "xtick.color": MUTED, "ytick.color": MUTED})

def K333():
    G = nx.complete_multipartite_graph(3, 3, 3)
    parts = {v: G.nodes[v]["subset"] for v in G}
    return G, parts
def H(n=3):
    # H_n = (n-1)K1 join (K1 u K_{n,n}):  X = n-1 hub vertices, F = 1 vertex, Y,Z = sides of K_{n,n}
    G = nx.Graph(); X = [f"x{i}" for i in range(n-1)]; F = ["f"]; Y = [f"y{i}" for i in range(n)]; Z = [f"z{i}" for i in range(n)]
    G.add_nodes_from(X + F + Y + Z)
    for a in X:
        for b in F + Y + Z: G.add_edge(a, b)
    for b in Y:
        for c in Z: G.add_edge(b, c)
    return G, X, F, Y, Z
G1, parts = K333(); G2, X, F, Y, Z = H(3)
assert G1.number_of_nodes() == 9 and G1.number_of_edges() == 27
assert G2.number_of_nodes() == 9 and G2.number_of_edges() == 23     # 3n^2-n-1 = 23
# ---------- Figure 1: the two graphs ----------
fig, ax = plt.subplots(1, 2, figsize=(11, 5))
ang = {0: 90, 1: 210, 2: 330}
pos1 = {}
for v, s in parts.items():
    k = [u for u in G1 if parts[u] == s].index(v); a = np.deg2rad(ang[s]); c = np.array([np.cos(a), np.sin(a)]) * 1.6
    t = np.array([-np.sin(a), np.cos(a)]); pos1[v] = c + (k - 1) * 0.45 * t
nx.draw_networkx_edges(G1, pos1, ax=ax[0], edge_color=GRID, width=1.2)
nx.draw_networkx_nodes(G1, pos1, ax=ax[0], node_color=BLUE, node_size=260, edgecolors="white", linewidths=2)
ax[0].set_title("$K_{3,3,3}$: 9 vertices, 27 edges\nthree groups of 3; every vertex joined to all vertices in other groups", fontsize=11, color=INK)
pos2 = {}
for i, v in enumerate(X): pos2[v] = (0, 0.5 - i * 1.0)
pos2["f"] = (-1.6, 0)
for i, v in enumerate(Y): pos2[v] = (1.6, 1.2 - i * 1.2)
for i, v in enumerate(Z): pos2[v] = (3.0, 1.2 - i * 1.2)
nx.draw_networkx_edges(G2, pos2, ax=ax[1], edge_color=GRID, width=1.2)
nx.draw_networkx_nodes(G2, pos2, ax=ax[1], node_color=ORANGE, node_size=260, edgecolors="white", linewidths=2)
for lab, xy in [("2 hub vertices\n(joined to all)", (0, -1.25)), ("1 extra\nvertex", (-1.6, -0.6)), ("$K_{3,3}$ block", (2.3, -1.45))]:
    ax[1].text(*xy, lab, ha="center", va="top", fontsize=9, color=MUTED)
ax[1].set_title("$H_3=2K_1\\vee(K_1\\cup K_{3,3})$: 9 vertices, 23 edges", fontsize=11, color=INK)
for a in ax: a.set_axis_off(); a.margins(0.15)
fig.tight_layout(); fig.text(0.99, 0.01, CREDIT, ha="right", fontsize=8, color=MUTED); fig.savefig("fig1_K333_and_H3.svg", metadata={"Date": None}); fig.savefig("fig1_K333_and_H3.png", dpi=160, metadata={"Software": None}); plt.close(fig)
# ---------- Figure 2: sorted eigenvalues ----------
def spec(G): return np.sort(np.linalg.eigvalsh(nx.to_numpy_array(G)))[::-1]
s1, s2 = spec(G1), spec(G2); d = s1 - s2; sigma = float(np.sum(d**2))
fig, ax = plt.subplots(figsize=(10, 4.6)); idx = np.arange(1, 10); w = 0.38
ax.bar(idx - w/2, s1, w, color=BLUE, label="$K_{3,3,3}$", zorder=3)
ax.bar(idx + w/2, s2, w, color=ORANGE, label="$H_3$", zorder=3)
ax.axhline(0, color=MUTED, lw=0.8); ax.grid(axis="y", color=GRID, zorder=0); ax.set_axisbelow(True)
for i in idx:
    ax.text(i, max(s1[i-1], s2[i-1], 0) + 0.25, f"diff$^2$={d[i-1]**2:.3f}", ha="center", fontsize=8, color=MUTED)
ax.set_xticks(idx); ax.set_xticklabels([f"$\\lambda_{i}$" for i in idx]); ax.set_ylabel("eigenvalue")
ax.set_title(f"Sorted adjacency eigenvalues. Squared spectral distance = sum of diff$^2$ = {sigma:.4f}", fontsize=11, color=INK, loc="left")
ax.legend(frameon=False); [ax.spines[s].set_visible(False) for s in ("top", "right")]
fig.tight_layout(); fig.text(0.99, 0.01, CREDIT, ha="right", fontsize=8, color=MUTED); fig.savefig("fig2_eigenvalues.svg", metadata={"Date": None}); fig.savefig("fig2_eigenvalues.png", dpi=160, metadata={"Software": None}); plt.close(fig)
print("K333 spectrum", np.round(s1, 4)); print("H3 spectrum", np.round(s2, 4)); print("sigma(K333,H3) =", sigma)
# ---------- Figure 3: the case split by rank ----------
fig, ax = plt.subplots(figsize=(11, 5.2)); ax.set_xlim(0, 11); ax.set_ylim(0, 6); ax.set_axis_off()
rows = [("rank $\\geq$ 6", "Problem 21 note: distance $\\geq$ 0.7905", "proof checked; reproduced independently"),
        ("rank = 5", "five-vertex lemma: distance $\\geq$ 0.5959", "proof checked; reproduced independently"),
        ("rank $\\leq$ 3", "complete (bi/tri)partite piece + isolated vertices: distance $\\geq$ 0.6", "proof checked; exact small-n check"),
        ("rank = 4", "9 shapes; all but one 'paw' family excluded;\npaw family: only $H_n$ is below 0.6", "closed by exact certificates\n(this audit); awaiting human review")]
for i, (r, what, status) in enumerate(rows):
    y = 5 - i * 1.3
    ax.add_patch(plt.Rectangle((0.2, y - 0.5), 1.8, 1.0, color=BLUE if i < 3 else ORANGE, alpha=0.9))
    ax.text(1.1, y, r, ha="center", va="center", color="white", fontsize=12)
    ax.text(2.3, y, what, ha="left", va="center", color=INK, fontsize=10)
    ax.text(7.6, y, status, ha="left", va="center", color=MUTED, fontsize=9)
ax.text(0.2, 5.85, "Every graph on 3n vertices falls in exactly one row.  $\\sigma(H_n)$ is always below 0.575, so every other graph is farther away.", fontsize=10, color=INK)
fig.text(0.99, 0.01, CREDIT, ha="right", fontsize=8, color=MUTED); fig.savefig("fig3_rank_case_split.svg", metadata={"Date": None}); fig.savefig("fig3_rank_case_split.png", dpi=160, metadata={"Software": None}); plt.close(fig)
