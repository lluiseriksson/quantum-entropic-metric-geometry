"""Generate publication-grade 300-DPI figures for Quantum Entropic Metric Geometry."""

from __future__ import annotations

import json
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch
import networkx as nx
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
PAPER_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "code"))
import verify_quantum_entropic_metrics as vq

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif", "Times New Roman", "Computer Modern Roman"],
    "mathtext.fontset": "cm",
    "axes.edgecolor": "#334155",
    "axes.linewidth": 0.9,
    "xtick.color": "#1e293b",
    "ytick.color": "#1e293b",
    "text.color": "#0f172a",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

RESULTS = json.loads((ROOT / "code" / "certified_results.json").read_text(encoding="utf-8"))


def make_figure_1():
    """Figure 1: Nested Cone Phase Hierarchy (n=6,7) + 4 Iconic Extremal Graphs."""
    fig = plt.figure(figsize=(13.2, 6.4), dpi=300)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.12, 1.0], wspace=0.14)

    # Panel A: Phase Hierarchy Schematic (n=6 vs n=7)
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 10)
    ax.axis("off")
    ax.set_title("(a) Entropic Metric Cone Phase Hierarchy ($n=6$ vs. $n=7$)",
                 fontsize=12.5, fontweight="bold", pad=10, loc="left")

    # Left column: n = 6 Collapse & Separations
    ax.text(2.4, 9.45, r"$n = 6$ (Entanglement Universality)", ha="center", va="center",
            fontsize=11, fontweight="bold", color="#1b4f72")
    boxes_n6 = [
        (0.4, 7.65, 4.0, 1.2, "#eef6fc", "#1b4f72",
         r"$\mathcal{M}_6^{\mathrm{cb},+} = \mathcal{M}_6^{\mathrm{q},+} = \mathrm{MET}_6$",
         "296 rays, 8 $S_6$-orbits\nAll 296 in $\\mathrm{CB}_6^+$"),
        (0.4, 5.75, 4.0, 1.2, "#f0fdf4", "#117864",
         r"$\mathrm{POLY}_6 = \mathrm{MET}_6 \cap \{90\ I_{K_{3,3}-e}\}$",
         "1736 rays, 12 $S_6$-orbits\n(2/112 graphs fail: 9/8, 17/16)"),
        (0.4, 3.85, 4.0, 1.2, "#fef9e7", "#b9770e",
         r"$\mathrm{SUB}_6 \subseteq \mathrm{VI}_6 \subsetneq \mathrm{POLY}_6$",
         "Orbit 9 fails ZY98 ($\\kappa = 31/30$)\nyet lies in $\\mathrm{CB}_6^+$"),
        (0.4, 1.95, 4.0, 1.2, "#f8fafc", "#475569",
         r"$\mathrm{CUT}_6 \subsetneq \mathrm{SUB}_6$",
         "31 cut rays vs. Orbits 4-7\n($K_{2,3}, K_{2,4}, K_{3,3}$)"),
    ]
    for x, y, w, h, fc, ec, title, sub in boxes_n6:
        patch = FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.12,rounding_size=0.18",
                               facecolor=fc, edgecolor=ec, linewidth=1.6)
        ax.add_patch(patch)
        ax.text(x + w/2, y + h*0.69, title, ha="center", va="center", fontsize=9.8, fontweight="bold", color=ec)
        ax.text(x + w/2, y + h*0.27, sub, ha="center", va="center", fontsize=8.3, color="#334155")

    for y_top, y_bot, lbl in [
        (7.65, 6.95, r"$K_{3,3}-e$ ($\frac{9}{8}$)"),
        (5.75, 5.05, r"Orbit 9 ($\frac{31}{30}$)"),
        (3.85, 3.15, r"$K_{2,3}$ ($\mathbb{F}_2^2$)"),
    ]:
        ax.annotate("", xy=(2.4, y_top - 0.04), xytext=(2.4, y_bot + 0.04),
                    arrowprops=dict(arrowstyle="->", color="#475569", lw=1.3))
        ax.text(2.55, (y_top + y_bot)/2, lbl, ha="left", va="center", fontsize=8.0, color="#475569")

    # Right column: n = 7 Transversal Split & Universal Quantum Obstructions
    ax.text(7.5, 9.45, r"$n = 7$ (Transversal Split & Obstructions)", ha="center", va="center",
            fontsize=11, fontweight="bold", color="#922b21")

    # Outer Q_7 box
    q7_box = FancyBboxPatch((5.15, 1.98), 4.65, 6.90, boxstyle="round,pad=0.15,rounding_size=0.22",
                            facecolor="#fffaf0", edgecolor="#922b21", linewidth=1.6, linestyle="--")
    ax.add_patch(q7_box)
    ax.text(7.48, 8.62, r"$\mathcal{Q}_7 = \mathrm{QCONE}_7 \cap \mathrm{MET}_7$  (851 / 853 graphs)",
            ha="center", va="center", fontsize=9.2, fontweight="bold", color="#922b21")

    # Right/upper M_7^{q,+} region inside Q_7 (overlaps POLY_7 & encloses M_7^{cb,+}, NOT enclosing all of POLY_7)
    mq_box = FancyBboxPatch((6.82, 3.68), 2.82, 4.48, boxstyle="round,pad=0.10,rounding_size=0.20",
                            facecolor=(0.91, 0.95, 0.99, 0.45), edgecolor="#1b4f72", linewidth=1.5, zorder=2)
    ax.add_patch(mq_box)
    ax.text(8.23, 7.90, r"$\mathcal{M}_7^{\mathrm{q},+}$ (quantum, $S(i|j)\geq 0$)",
            ha="center", va="center", fontsize=8.8, fontweight="bold", color="#1b4f72", zorder=5)

    # Rem #4 witness badge inside M_7^{q,+} strictly outside POLY_7 and M_7^{cb}
    rem_box = FancyBboxPatch((6.98, 6.32), 2.50, 1.15, boxstyle="round,pad=0.08,rounding_size=0.15",
                             facecolor="#fef3c7", edgecolor="#b9770e", linewidth=1.5, zorder=4)
    ax.add_patch(rem_box)
    ax.text(8.23, 7.12, r"$\mathrm{Rem\ \#4}$ (G800)", ha="center", va="center",
            fontsize=9.0, fontweight="bold", color="#9a3412", zorder=5)
    ax.text(8.23, 6.66, r"$\kappa_{\mathrm{POLY}}=\frac{17}{16},\ \kappa_{\mathrm{CB}^+}=\frac{13}{12},\ \kappa_{\mathrm{q},+}=1$",
            ha="center", va="center", fontsize=7.9, color="#334155", zorder=5)

    # Transversely overlapping incomparable POLY_7 and M_7^{cb} cones inside Q_7
    poly7_box = FancyBboxPatch((5.34, 2.82), 2.46, 2.95, boxstyle="round,pad=0.08,rounding_size=0.18",
                               facecolor=(0.86, 0.98, 0.92, 0.62), edgecolor="#117864", linewidth=1.4, zorder=3)
    cb7_box = FancyBboxPatch((6.95, 2.82), 2.55, 2.95, boxstyle="round,pad=0.08,rounding_size=0.18",
                             facecolor=(0.88, 0.93, 1.00, 0.55), edgecolor="#1d4ed8", linewidth=1.4, zorder=3)
    ax.add_patch(poly7_box)
    ax.add_patch(cb7_box)

    # Inner M_7^{cb,+} subset inside M_7^{cb} \cap M_7^{q,+}
    cbp7_box = FancyBboxPatch((7.90, 3.88), 1.46, 1.32, boxstyle="round,pad=0.06,rounding_size=0.14",
                              facecolor=(0.82, 0.90, 1.00, 0.72), edgecolor="#1e40af",
                              linewidth=1.1, linestyle=":", zorder=4)
    ax.add_patch(cbp7_box)
    ax.text(8.63, 4.86, r"$\mathcal{M}_7^{\mathrm{cb},+}$", ha="center", va="center",
            fontsize=8.6, fontweight="bold", color="#1e40af", zorder=5)
    ax.text(8.63, 4.26, r"$\subseteq \mathcal{M}_7^{\mathrm{cb}} \cap \mathcal{M}_7^{\mathrm{q},+}$",
            ha="center", va="center", fontsize=7.5, color="#1e3a8a", zorder=5)

    ax.text(6.08, 5.38, r"$\mathrm{POLY}_7$", ha="center", va="center", fontsize=9.3, fontweight="bold", color="#117864", zorder=5)
    ax.text(6.08, 4.18, "112 fail\nCB$_7$ only", ha="center", va="center", fontsize=8.0, color="#14532d", zorder=5)
    ax.text(8.63, 5.52, r"$\mathcal{M}_7^{\mathrm{cb}}$", ha="center", va="center", fontsize=9.3, fontweight="bold", color="#1d4ed8", zorder=5)
    ax.text(8.63, 3.30, "22 fail POLY$_7$ only", ha="center", va="center", fontsize=7.8, color="#1e3a8a", zorder=5)
    ax.text(7.37, 3.36, "703 in\n$\\cap$", ha="center", va="center", fontsize=7.8, fontweight="bold", color="#0f172a", zorder=5)

    ax.text(7.48, 2.34, "14 Rem in $\\mathcal{Q}_7 \\setminus (\\mathrm{POLY}_7 \\cup \\mathcal{M}_7^{\\mathrm{cb}})$ (6 in cuts/Bell/GHZ/$\\mathbb{F}_2^4$-spread)",
            ha="center", va="center", fontsize=6.7, color="#475569")

    # Outside Q_7: QFail1 and QFail2!
    qf_box = FancyBboxPatch((5.08, 0.35), 4.80, 1.25, boxstyle="round,pad=0.1,rounding_size=0.16",
                            facecolor="#fef2f2", edgecolor="#922b21", linewidth=1.8)
    ax.add_patch(qf_box)
    ax.text(7.48, 1.20, r"Outside $\mathcal{Q}_7$: Universal Obstructions ($n \geq 7$)",
            ha="center", va="center", fontsize=8.5, fontweight="bold", color="#922b21")
    ax.text(7.48, 0.68, r"$\mathrm{QFail1}$ (G708): $\kappa_{\mathcal{Q}_7}=\frac{21}{20}$   |   "
                        r"$\mathrm{QFail2}$ (G873): $\kappa_{\mathcal{Q}_7}=\frac{41}{40}$",
            ha="center", va="center", fontsize=8.2, color="#7f1d1d")

    ax.text(2.4, 0.95, r"$n \leq 4$: $\mathrm{CUT}_n = \mathrm{MET}_n$" + "\n"
                       r"$n = 5$: $\mathrm{CUT}_5 \subsetneq \mathrm{SUB}_5 = \mathrm{MET}_5$",
            ha="center", va="center", fontsize=8.8, color="#334155",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#f8fafc", edgecolor="#cbd5e1"))

    # Panel B: 2x2 Gallery of the 4 Iconic Extremal Graphs
    gs_right = gs[0, 1].subgridspec(2, 2, wspace=0.16, hspace=0.26)

    # Graph 1: K_{3,3}-e
    ax1 = fig.add_subplot(gs_right[0, 0])
    G1 = nx.complete_bipartite_graph(3, 3)
    G1.remove_edge(2, 5)
    pos1 = {0: (-0.85, 0.85), 1: (0.0, 0.85), 2: (0.85, 0.85),
            3: (-0.85, -0.85), 4: (0.0, -0.85), 5: (0.85, -0.85)}
    nx.draw_networkx_edges(G1, pos1, ax=ax1, edge_color="#475569", width=1.8)
    ax1.plot([0.85, 0.85], [0.85, -0.85], linestyle="--", color="#dc2626", lw=1.8, zorder=1)
    nx.draw_networkx_nodes(G1, pos1, nodelist=[0, 1, 2], node_color="#dbeafe", edgecolors="#1d4ed8", node_size=340, linewidths=1.5, ax=ax1)
    nx.draw_networkx_nodes(G1, pos1, nodelist=[3, 4, 5], node_color="#fef3c7", edgecolors="#b45309", node_size=340, linewidths=1.5, ax=ax1)
    nx.draw_networkx_labels(G1, pos1, ax=ax1, font_size=8.5, font_weight="bold")
    ax1.set_title(r"$K_{3,3}-e$ ($n=6$, G154)", fontsize=10, fontweight="bold", pad=6)
    ax1.text(0, -1.32, r"$\kappa_{\mathrm{POLY}_6}=\frac{9}{8},\ \kappa_{\mathrm{CB}_6^+}=1$",
             ha="center", va="center", fontsize=8.6,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#eef6fc", edgecolor="#1b4f72"))
    ax1.set_xlim(-1.25, 1.25); ax1.set_ylim(-1.55, 1.2); ax1.axis("off")

    # Graph 2: Rem #4 (G800) with F4 5-cycle highlighted
    ax2 = fig.add_subplot(gs_right[0, 1])
    G2 = nx.Graph()
    G2.add_edges_from(RESULTS["theorem_2_and_qfail"]["rem4"]["edges"])
    # Place 5,6 as apex pair on top; 0-3-1-2-4-0 pentagon below (Wait: actual edges on 0..4 are (2,3),(3,4))
    pos2 = {5: (-0.45, 0.92), 6: (0.45, 0.92),
            0: (-0.95, -0.10), 4: (-0.45, -0.85), 3: (0.0, -0.35), 2: (0.45, -0.85), 1: (0.95, -0.10)}
    nx.draw_networkx_edges(G2, pos2, ax=ax2, edge_color="#64748b", width=1.6)
    # Draw dashed amber F4 5-cycle: 0-3-1-2-4-0
    c5 = [(0, 3), (3, 1), (1, 2), (2, 4), (4, 0)]
    for u, v in c5:
        x1, y1 = pos2[u]; x2, y2 = pos2[v]
        ax2.plot([x1, x2], [y1, y2], linestyle=":", color="#d97706", lw=2.0, zorder=1)
    nx.draw_networkx_nodes(G2, pos2, nodelist=[5, 6], node_color="#fce7f3", edgecolors="#9d174d", node_size=320, linewidths=1.5, ax=ax2)
    nx.draw_networkx_nodes(G2, pos2, nodelist=[0, 1, 2, 3, 4], node_color="#fef3c7", edgecolors="#b45309", node_size=320, linewidths=1.5, ax=ax2)
    nx.draw_networkx_labels(G2, pos2, ax=ax2, font_size=8.5, font_weight="bold")
    ax2.set_title(r"$\mathrm{Rem\ \#4}$ ($n=7$, G800)", fontsize=10, fontweight="bold", pad=6)
    ax2.text(0, -1.32, r"$\kappa_{\mathrm{POLY}}=\frac{17}{16},\ \kappa_{\mathrm{CB}^+}=\frac{13}{12},\ \kappa_{\mathrm{q},+}=1$",
             ha="center", va="center", fontsize=8.3,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#fef3c7", edgecolor="#b9770e"))
    ax2.set_xlim(-1.25, 1.25); ax2.set_ylim(-1.55, 1.25); ax2.axis("off")

    # Graph 3: QFail1 (G708)
    ax3 = fig.add_subplot(gs_right[1, 0])
    G3 = nx.Graph()
    qf1 = [q for q in RESULTS["theorem_2_and_qfail"]["n7_fail_Q"] if q["name"] == "G708"][0]
    G3.add_edges_from(qf1["edges"])
    pos3 = {3: (-0.5, 0.55), 4: (0.5, 0.55),
            0: (0.0, 1.02), 6: (0.0, 0.08),
            1: (-0.88, -0.55), 5: (0.88, -0.55), 2: (0.0, -0.95)}
    nx.draw_networkx_edges(G3, pos3, ax=ax3, edge_color="#475569", width=1.7)
    nx.draw_networkx_nodes(G3, pos3, nodelist=[3, 4], node_color="#fee2e2", edgecolors="#991b1b", node_size=320, linewidths=1.5, ax=ax3)
    nx.draw_networkx_nodes(G3, pos3, nodelist=[0, 1, 2, 5, 6], node_color="#e2e8f0", edgecolors="#334155", node_size=320, linewidths=1.5, ax=ax3)
    nx.draw_networkx_labels(G3, pos3, ax=ax3, font_size=8.5, font_weight="bold")
    ax3.set_title(r"$\mathrm{QFail1}$ ($n=7$, G708)", fontsize=10, fontweight="bold", pad=6)
    ax3.text(0, -1.35, r"$\kappa_{\mathrm{POLY}}=\frac{9}{8},\ \kappa_{\mathrm{CB}}=\frac{7}{6},\ \kappa_{\mathcal{Q}_7}=\frac{21}{20}$",
             ha="center", va="center", fontsize=8.3,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#fef2f2", edgecolor="#922b21"))
    ax3.set_xlim(-1.25, 1.25); ax3.set_ylim(-1.6, 1.25); ax3.axis("off")

    # Graph 4: QFail2 (G873)
    ax4 = fig.add_subplot(gs_right[1, 1])
    G4 = nx.Graph()
    qf2 = [q for q in RESULTS["theorem_2_and_qfail"]["n7_fail_Q"] if q["name"] == "G873"][0]
    G4.add_edges_from(qf2["edges"])
    pos4 = {5: (-0.52, 0.65), 6: (0.52, 0.65),
            1: (-0.92, -0.25), 2: (0.92, -0.25),
            3: (-0.42, -0.82), 4: (0.42, -0.82), 0: (0.0, -0.15)}
    nx.draw_networkx_edges(G4, pos4, ax=ax4, edge_color="#475569", width=1.7)
    nx.draw_networkx_nodes(G4, pos4, nodelist=[5, 6], node_color="#fee2e2", edgecolors="#991b1b", node_size=320, linewidths=1.5, ax=ax4)
    nx.draw_networkx_nodes(G4, pos4, nodelist=[0, 1, 2, 3, 4], node_color="#e2e8f0", edgecolors="#334155", node_size=320, linewidths=1.5, ax=ax4)
    nx.draw_networkx_labels(G4, pos4, ax=ax4, font_size=8.5, font_weight="bold")
    ax4.set_title(r"$\mathrm{QFail2}$ ($n=7$, G873)", fontsize=10, fontweight="bold", pad=6)
    ax4.text(0, -1.35, r"$\kappa_{\mathrm{POLY}}=\frac{9}{8},\ \kappa_{\mathrm{CB}}=\frac{7}{6},\ \kappa_{\mathcal{Q}_7}=\frac{41}{40}$",
             ha="center", va="center", fontsize=8.3,
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#fef2f2", edgecolor="#922b21"))
    ax4.set_xlim(-1.25, 1.25); ax4.set_ylim(-1.6, 1.25); ax4.axis("off")

    fig.text(0.75, 0.96, "(b) Four Canonical Extremal Witness Graphs", ha="center", va="center",
             fontsize=12.5, fontweight="bold")
    fig.subplots_adjust(left=0.02, right=0.98, top=0.90, bottom=0.04)
    for ext in ("png", "pdf"):
        fig.savefig(PAPER_DIR / f"fig1_cone_hierarchy_and_extremals.{ext}", dpi=300)
    plt.close(fig)


def make_figure_2():
    """Figure 2: The K_{m,m}-M Parity Staircase (m=3..18) & Asymptotic (5-e)/2 Law."""
    rows = RESULTS["theorem_3_staircase"]["staircase"]
    ms = np.array([r["m"] for r in rows])
    k_poly = np.array([r["kappa_POLY_float"] for r in rows])
    k_q = np.array([r["kappa_Q_float"] for r in rows])
    ms_cut = np.array([r["m"] for r in rows if r["kappa_CUT"] is not None])
    k_cut = np.array([float(Fraction(r["kappa_CUT"])) for r in rows if r["kappa_CUT"] is not None])

    fig = plt.figure(figsize=(12.8, 5.6), dpi=300)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.35, 1.0], wspace=0.24)

    # Panel A: Zoomed Odd/Even Parity Staircase on [1.08, 1.150] (plus top strip or inset for CUT!)
    ax1 = fig.add_subplot(gs[0, 0])
    asymp = (5.0 - math.e) / 2.0
    ax1.axhline(asymp, color="#64748b", linestyle=":", linewidth=1.4,
                label=rf"Conjectured asymptote $(5-e)/2 \approx {asymp:.6f}$")

    ax1.step(ms[2:], k_poly[2:], where="post", color="#117864", linewidth=2.2, zorder=3,
             label=r"$\kappa_{\mathrm{POLY}_{2m}}$ (monotone plateau on $(2k{-}1, 2k)$)")
    ax1.plot(ms[2:], k_poly[2:], "s", color="#117864", markersize=5.5, zorder=4)

    ax1.plot(ms[2:], k_q[2:], color="#922b21", linewidth=1.8, linestyle="-", zorder=4,
             label=r"$\kappa_{\mathcal{Q}_{2m}}$ (SSA + WM odd/even parity staircase)")
    odd_mask = (ms % 2 == 1) & (ms >= 5)
    even_mask = (ms % 2 == 0) & (ms >= 6)
    ax1.plot(ms[odd_mask], k_q[odd_mask], "o", color="#dc2626", markersize=6.8, zorder=5,
             label=r"Odd $m$: $\kappa_{\mathcal{Q}_{2m}} < \kappa_{\mathrm{POLY}_{2m}}$")
    ax1.plot(ms[even_mask], k_q[even_mask], "D", color="#1b4f72", markersize=5.8, zorder=5,
             label=r"Even $m$: $\kappa_{\mathcal{Q}_{2m}} = \kappa_{\mathrm{POLY}_{2m}}$")

    # Annotate key exact fractions (keeping clear of the dotted asymptote)!
    annots = [
        (5, 12/11, r"$\frac{12}{11}$", (16, -4), "#922b21", None),
        (5, 9/8, r"$\frac{9}{8}$", (0, 12), "#117864", None),
        (6, 9/8, r"$\frac{9}{8}$", (8, -14), "#1b4f72", None),
        (7, 25/22, r"$\frac{25}{22}$", (10, -14), "#922b21", None),
        (7, 41/36, r"$\frac{41}{36}$", (-10, 21), "#117864", dict(arrowstyle="-", color="#117864", lw=0.75)),
        (9, 65/57, r"$\frac{65}{57}$", (8, -14), "#922b21", None),
        (9, 73/64, r"$\frac{73}{64}$", (0, 18), "#117864", dict(arrowstyle="-", color="#117864", lw=0.75)),
    ]
    for x, y, txt, off, col, arr in annots:
        ax1.annotate(txt, xy=(x, y), xytext=off, textcoords="offset points",
                     arrowprops=arr, ha="center", va="center", fontsize=8.8, color=col, fontweight="bold")

    ax1.set_xlim(4.4, 18.6)
    ax1.set_ylim(1.084, 1.153)
    ax1.set_xticks(range(5, 19))
    ax1.set_xlabel(r"Bipartition half-size $m$ ($n = 2m$ parties in $K_{m,m}-M$)", fontsize=10.5)
    ax1.set_ylabel(r"Optimal metric distortion $\kappa$", fontsize=10.5)
    ax1.set_title(r"(a) Exact Parity Staircase: $\kappa_{\mathcal{Q}_{2m}}$ vs. $\kappa_{\mathrm{POLY}_{2m}}$ ($m=5\dots 18$)",
                  fontsize=11.5, fontweight="bold", pad=10)
    ax1.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")
    ax1.legend(loc="lower right", fontsize=8.3, frameon=True, facecolor="white", edgecolor="#cbd5e1")

    # Inset showing macro scale with CUT vs POLY vs Q!
    ax_ins = ax1.inset_axes([0.48, 0.34, 0.48, 0.34])
    ax_ins.plot(ms_cut, k_cut, "^-", color="#b9770e", markersize=4, lw=1.4, label=r"$\kappa_{\mathrm{CUT}}$")
    ax_ins.plot(ms, k_poly, "s-", color="#117864", markersize=3, lw=1.2, label=r"$\kappa_{\mathrm{POLY}}$")
    ax_ins.plot(ms, k_q, "o-", color="#922b21", markersize=2.5, lw=1.0, label=r"$\kappa_{\mathcal{Q}}$")
    ax_ins.set_title(r"Macro gap: $\kappa_{\mathrm{CUT}} \to 2$", fontsize=8.3, pad=3)
    ax_ins.set_xlim(2.5, 18.5)
    ax_ins.set_ylim(0.96, 1.76)
    ax_ins.tick_params(labelsize=7.2)
    ax_ins.grid(True, linestyle=":", alpha=0.4)
    ax_ins.legend(loc="upper left", fontsize=7.0, frameon=False)

    # Panel B: Log-scale parity splitting gap (kappa_POLY - kappa_Q) at odd m vs step increment!
    ax2 = fig.add_subplot(gs[0, 1])
    odd_ms = [r["m"] for r in rows if r["m"] % 2 == 1 and r["m"] >= 5]
    gaps = [float(Fraction(r["kappa_POLY"]) - Fraction(r["kappa_Q"])) for r in rows if r["m"] % 2 == 1 and r["m"] >= 5]
    gap_strs = [str(Fraction(r["kappa_POLY"]) - Fraction(r["kappa_Q"])) for r in rows if r["m"] % 2 == 1 and r["m"] >= 5]

    k_steps = list(range(3, 10))
    step_ms = [2*k - 1 for k in k_steps]
    step_vals = [1.0 / (2 * math.factorial(k - 1) * (k - 1) * (k - 2)) for k in k_steps]

    ax2.semilogy(step_ms, step_vals, "s--", color="#117864", linewidth=1.8, markersize=6,
                 label=r"Polymatroid step $\frac{1}{2(k{-}1)!(k{-}1)(k{-}2)}$")
    ax2.semilogy(odd_ms, gaps, "o-", color="#922b21", linewidth=2.0, markersize=7,
                 label=r"Odd-$m$ quantum gap $\kappa_{\mathrm{POLY}} - \kappa_{\mathcal{Q}}$")

    for xm, gval, gstr in zip(odd_ms, gaps, gap_strs):
        txt = rf"$\frac{{{gstr.split('/')[0]}}}{{{gstr.split('/')[1]}}}$" if "/" in gstr else gstr
        ax2.annotate(txt, xy=(xm, gval), xytext=(0, -17), textcoords="offset points",
                     ha="center", va="center", fontsize=7.8, color="#922b21", fontweight="bold")

    ax2.set_xlim(4.2, 18.2)
    ax2.set_ylim(1.0e-9, 3.5e-1)
    ax2.set_xticks(odd_ms)
    ax2.set_xlabel(r"Odd half-size $m = 2k - 1$", fontsize=10.5)
    ax2.set_ylabel(r"Exact rational gap (log scale)", fontsize=10.5)
    ax2.set_title(r"(b) Factorial Decay of Steps & Odd-$m$ Splitting Gap",
                  fontsize=11.5, fontweight="bold", pad=10)
    ax2.grid(True, which="both", linestyle="--", alpha=0.32, color="#cbd5e1")
    ax2.legend(loc="upper right", fontsize=8.3, frameon=True, facecolor="white", edgecolor="#cbd5e1")

    fig.subplots_adjust(left=0.065, right=0.98, top=0.90, bottom=0.12)
    for ext in ("png", "pdf"):
        fig.savefig(PAPER_DIR / f"fig2_kmm_parity_staircase.{ext}", dpi=300)
    plt.close(fig)


def make_figure_3():
    """Figure 3: Complete 853-Graph n=7 Distortion Atlas + m=5 Non-Monotone Quantum Hump."""
    from scipy.optimize import linprog
    atlas = nx.graph_atlas_g()
    g7 = [g for g in atlas if g.number_of_nodes() == 7 and nx.is_connected(g)]
    plist7 = vq.pairs(7)
    D7 = np.array(vq.dq_projection_matrix(7, plist7), dtype=float)
    M_poly7 = np.array([r for _, _, r in vq.poly_ineqs(7)], dtype=float)
    _, gens7_S = vq.cb_entropy_generators(7)
    dq_cb7 = (D7 @ np.array(gens7_S, dtype=int).T)

    # Fast LP scan for plotting all 853 points (exact values already verified in verify_quantum_entropic_metrics.py!)
    coords = []
    for idx, G in enumerate(g7):
        d = np.array([nx.shortest_path_length(G, i, j) for i, j in plist7], dtype=float)
        # POLY_7
        A_p = np.vstack([
            np.hstack([-M_poly7, np.zeros((M_poly7.shape[0], 1))]),
            np.hstack([-D7, np.zeros((21, 1))]),
            np.hstack([D7, -d.reshape(-1, 1)]),
        ])
        b_p = np.concatenate([np.zeros(M_poly7.shape[0]), -d, np.zeros(21)])
        cp = np.zeros(128); cp[-1] = 1.0
        rp = linprog(cp, A_ub=A_p, b_ub=b_p, bounds=[(None, None)]*127 + [(1.0, None)], method="highs")
        # CB_7
        A_c = np.vstack([
            np.hstack([-dq_cb7, np.zeros((21, 1))]),
            np.hstack([dq_cb7, -d.reshape(-1, 1)]),
        ])
        b_c = np.concatenate([-d, np.zeros(21)])
        cc = np.zeros(148); cc[-1] = 1.0
        rc = linprog(cc, A_ub=A_c, b_ub=b_c, bounds=[(0.0, None)]*147 + [(1.0, None)], method="highs")
        kp = Fraction(rp.fun).limit_denominator(1000)
        kc = Fraction(rc.fun).limit_denominator(1000)
        coords.append((idx, G.name, kp, kc))

    clusters = Counter((kp, kc) for _, _, kp, kc in coords)

    fig = plt.figure(figsize=(12.8, 5.4), dpi=300)
    gs = fig.add_gridspec(1, 2, width_ratios=[1.15, 1.0], wspace=0.25)

    # Panel A: 853-graph (kappa_POLY7, kappa_CB7) Regime Map
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.axvline(1.0, color="#117864", linestyle="--", lw=1.1, alpha=0.6)
    ax1.axhline(1.0, color="#1d4ed8", linestyle="--", lw=1.1, alpha=0.6)

    for (kp, kc), cnt in sorted(clusters.items()):
        x, y = float(kp), float(kc)
        if kp == 1 and kc == 1:
            col, sz, mk = "#64748b", 130, "s"
        elif kp == 1 and kc > 1:
            col, sz, mk = "#117864", 45 + 10 * math.sqrt(cnt), "o"
        elif kp > 1 and kc == 1:
            col, sz, mk = "#1d4ed8", 45 + 12 * math.sqrt(cnt), "^"
        elif kp == Fraction(9, 8) and kc == Fraction(7, 6):
            # Contains QFail1 (G708), QFail2 (G873), and G874!
            col, sz, mk = "#922b21", 125, "D"
        else:
            col, sz, mk = "#d97706", 55 + 22 * math.sqrt(cnt), "o"
        ax1.scatter([x], [y], s=sz, c=col, marker=mk, edgecolors="#0f172a", linewidths=0.8, zorder=4)

    # Clean explicit annotations for key clusters!
    ax1.annotate(r"703 graphs: $(1, 1)$", xy=(1.0, 1.0), xytext=(1.012, 1.022),
                 arrowprops=dict(arrowstyle="->", color="#475569", lw=0.9),
                 fontsize=8.5, fontweight="bold", color="#334155")
    ax1.annotate(r"112 fail $\mathrm{CB}_7$ only" + "\n" + r"($\kappa_{\mathrm{CB}} \in [\frac{15}{14}, \frac{5}{4}]$)",
                 xy=(1.0, 1.25), xytext=(1.018, 1.225),
                 arrowprops=dict(arrowstyle="->", color="#117864", lw=1.0),
                 fontsize=8.3, color="#117864", fontweight="bold")
    ax1.annotate(r"22 fail $\mathrm{POLY}_7$ only" + "\n" + r"($\kappa_{\mathrm{POLY}} \in \{\frac{17}{16}, \frac{9}{8}\}$)",
                 xy=(1.125, 1.0), xytext=(1.076, 0.958),
                 arrowprops=dict(arrowstyle="->", color="#1d4ed8", lw=1.0),
                 fontsize=8.3, color="#1d4ed8", fontweight="bold")
    ax1.annotate(r"$\mathrm{Rem\ \#4}$ (G800) + 4 others" + "\n"
                 + r"$(\frac{17}{16}, \frac{13}{12}),\ \kappa_{\mathcal{Q}_7}=1$" + "\n"
                 + r"($\kappa_{\mathrm{q},+}=1$ for 3/5: G800, G956, G957)",
                 xy=(17/16, 13/12), xytext=(1.016, 1.118),
                 arrowprops=dict(arrowstyle="->", color="#b9770e", lw=1.1),
                 fontsize=7.9, color="#9a3412", fontweight="bold")
    ax1.annotate(r"$\mathrm{QFail1}$ (G708, $\frac{21}{20}$)" + "\n" + r"$\mathrm{QFail2}$ (G873, $\frac{41}{40}$)" + "\n" + r"+ G874 ($\mathcal{Q}_7$: $1$)",
                 xy=(9/8, 7/6), xytext=(1.060, 1.202),
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=1.2),
                 fontsize=8.2, color="#922b21", fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.25", facecolor="#fef2f2", edgecolor="#922b21", lw=1.0))

    ax1.set_xlim(0.990, 1.142)
    ax1.set_ylim(0.945, 1.275)
    ax1.set_xlabel(r"Polymatroid distortion $\kappa_{\mathrm{POLY}_7}$", fontsize=10.5)
    ax1.set_ylabel(r"Classical+Bell distortion $\kappa_{\mathrm{CB}_7}$", fontsize=10.5)
    ax1.set_title(r"(a) Exhaustive Atlas of All 853 Connected 7-Vertex Graphs",
                  fontsize=11.5, fontweight="bold", pad=10)
    ax1.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")

    # Panel B: m=5 vs m=6 Non-Monotone Quantum Entropy Profile (K_{m,m}-M)
    ax2 = fig.add_subplot(gs[0, 1])
    # Exact values from exact_staircase_point at m=5:
    ks5 = np.arange(6)
    s_poly_one5 = [0.0, 1.5, 2.5, 23/8, 3.0, 3.0]
    s_q_one5 = [0.0, 1.5, 2.5, 3.0, 35/11, 71/22]
    s_q_full5 = [0.0, 3.0, 34/11, 34/11, 3.0, 0.0]

    ax2.axhline(3.0, color="#64748b", linestyle=":", lw=1.3, label=r"Monotone ceiling $S([10]) \leq 3$")
    ax2.plot(ks5, s_poly_one5, "s--", color="#117864", lw=2.0, markersize=6,
             label=r"$\mathrm{POLY}_{10}$ one-sided $S(0,k,0)$ ($\kappa=\frac{9}{8}$)")
    ax2.plot(ks5, s_q_one5, "o-", color="#922b21", lw=2.2, markersize=6.5,
             label=r"$\mathcal{Q}_{10}$ one-sided $S(0,k,0)$ ($\kappa=\frac{12}{11}$)")
    ax2.plot(ks5, s_q_full5, "D-.", color="#1b4f72", lw=1.8, markersize=5.8,
             label=r"$\mathcal{Q}_{10}$ pure full-pair $S(k,0,0)$")

    ax2.fill_between(ks5[3:], s_poly_one5[3:], s_q_one5[3:], color="#fecaca", alpha=0.45,
                     label=r"Non-monotone entropy hump ($>3$)")
    ax2.annotate(r"$\frac{71}{22} > 3$", xy=(5, 71/22), xytext=(4.35, 3.33),
                 arrowprops=dict(arrowstyle="->", color="#922b21", lw=1.0),
                 fontsize=9.0, fontweight="bold", color="#922b21")
    ax2.annotate(r"Purification: $S([10])=0$", xy=(5, 0.0), xytext=(4.42, 0.56),
                 arrowprops=dict(arrowstyle="->", color="#1b4f72", lw=1.0),
                 ha="right", fontsize=8.4, fontweight="bold", color="#1b4f72")

    ax2.set_xlim(-0.2, 5.25)
    ax2.set_ylim(-0.15, 3.65)
    ax2.set_xticks(ks5)
    ax2.set_xlabel(r"Number of pairs / singletons $k$ ($m=5$)", fontsize=10.5)
    ax2.set_ylabel(r"Optimal entropy profile $S$", fontsize=10.5)
    ax2.set_title(r"(b) Why Odd $m=5$ Breaks the $\mathrm{POLY}_{10}$ Barrier",
                  fontsize=11.5, fontweight="bold", pad=10)
    ax2.grid(True, linestyle="--", alpha=0.35, color="#cbd5e1")
    ax2.legend(loc="lower left", bbox_to_anchor=(0.02, 0.03), fontsize=7.5,
               frameon=True, facecolor="white", edgecolor="#cbd5e1")

    fig.subplots_adjust(left=0.065, right=0.98, top=0.90, bottom=0.12)
    for ext in ("png", "pdf"):
        fig.savefig(PAPER_DIR / f"fig3_n7_atlas_and_quantum_hump.{ext}", dpi=300)
    plt.close(fig)


if __name__ == "__main__":
    make_figure_1()
    make_figure_2()
    make_figure_3()
    print("Generated all 3 publication figures (PNG + PDF) in", PAPER_DIR)
