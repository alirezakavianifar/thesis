"""Generate publication-quality comparative figure of DARTSim method groups (Chapter 5).

Highlights:
  1. Common evaluation foundation shared across all groups.
  2. Common internal cores vs. key architectural/algorithmic differences across
     Groups 1, 2, and 3 (with Group 1 explicitly breaking down RS-DRL+, MU-RS-DRL,
     and CM-RS-DRL from Chapter 5).
  3. Compact 7-axis component matrix and Group 4 control-baseline footer note.

Outputs:
  - figures/fig_dartsim_method_groups.pdf (vector)
  - figures/fig_dartsim_method_groups.png (300 DPI)
"""

from pathlib import Path
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
    "mathtext.fontset": "dejavusans",
})


def rbox(ax, x, y, w, h, fc, ec, lw=1.2, ls="-", radius=0.10, zorder=2, alpha=1.0):
    patch = FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0.0,rounding_size={radius}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        zorder=zorder, alpha=alpha,
    )
    ax.add_patch(patch)
    return patch


def badge(ax, x, y, w, h, text, fc, ec, tc="#1A237E", fs=7.1, bold=True, lw=0.8, radius=0.07):
    rbox(ax, x, y, w, h, fc=fc, ec=ec, lw=lw, radius=radius, zorder=4)
    ax.text(
        x + w / 2, y + h / 2, text,
        ha="center", va="center", fontsize=fs,
        fontweight="bold" if bold else "normal", color=tc, zorder=5,
    )


def arrow(ax, x1, y1, x2, y2, color="#455A64", lw=1.4):
    arr = FancyArrowPatch(
        (x1, y1), (x2, y2),
        arrowstyle="-|>,head_length=6,head_width=3.8",
        color=color, linewidth=lw, zorder=3,
    )
    ax.add_patch(arr)


def draw_method_card(ax, x, y, w, h, title, title_color, lines, pill_left, pill_right,
                     fc="#FFFFFF", ec="#90A4AE", lw=1.25, pill_bg="#EEF2F6", pill_ec="#B0BEC5",
                     pill_tc="#263238", pill_right_bg=None, pill_right_ec=None, pill_right_tc=None):
    rbox(ax, x, y, w, h, fc=fc, ec=ec, lw=lw, radius=0.09, zorder=3)
    # Left accent bar
    bar = Rectangle((x + 0.005, y + 0.06), 0.075, h - 0.12, facecolor=title_color, edgecolor="none", zorder=4)
    ax.add_patch(bar)

    # Title
    ax.text(x + 0.17, y + h - 0.13, title, ha="left", va="top",
            fontsize=8.9, fontweight="bold", color=title_color, zorder=5)

    # Description lines (dynamically spaced between title and pills)
    title_pad = 0.375 if h < 1.0 else 0.39
    top_y = y + h - title_pad
    ph = 0.245 if h < 1.0 else 0.255
    py = y + 0.085 if h < 1.0 else y + 0.10
    bottom_limit = py + ph + 0.095
    n = len(lines)
    step = (top_y - bottom_limit) / max(n - 1, 1) if n > 1 else 0.0
    step = min(step, 0.24)
    for idx, ln in enumerate(lines):
        ax.text(x + 0.17, top_y - idx * step, ln, ha="left", va="center",
                fontsize=7.2, color="#37474F", zorder=5)

    # Bottom metric pills
    if pill_right is None:
        badge(ax, x + 0.17, py, w - 0.29, ph, pill_left, pill_bg, pill_ec, tc=pill_tc, fs=6.8, lw=0.75)
    else:
        pw1 = (w - 0.37) * 0.60
        pw2 = (w - 0.37) * 0.40
        badge(ax, x + 0.17, py, pw1, ph, pill_left, pill_bg, pill_ec, tc=pill_tc, fs=6.55, lw=0.75)
        badge(
            ax, x + 0.25 + pw1, py, pw2, ph, pill_right,
            pill_right_bg or "#E8F5E9",
            pill_right_ec or "#66BB6A",
            tc=pill_right_tc or "#1B5E20",
            fs=6.55, lw=0.75,
        )


def build_figure(out_dir: Path):
    fig, ax = plt.subplots(figsize=(16.0, 11.4), dpi=300)
    ax.set_xlim(0, 16.0)
    ax.set_ylim(0, 11.4)
    ax.axis("off")
    fig.patch.set_facecolor("#FFFFFF")

    # ── TITLE & SUBTITLE ──────────────────────────────────────────────────
    ax.text(
        8.0, 11.08,
        "Comparative Overview of DARTSim Method Groups: Common Components vs. Key Differences",
        ha="center", va="center", fontsize=14.8, fontweight="bold", color="#0D2B4E",
    )
    ax.text(
        8.0, 10.76,
        "Chapter 5 Evaluation Taxonomy (N = 200 closed-loop scenarios, strict corridor v3)  ·  "
        "Pre-runtime compilation (Numba + TorchScript) separated from runtime latency (ms)",
        ha="center", va="center", fontsize=9.1, color="#455A64",
    )

    # ── COMMON EVALUATION FOUNDATION BANNER ───────────────────────────────
    rbox(ax, 0.30, 9.50, 15.40, 1.02, fc="#ECEFF1", ec="#37474F", lw=1.6, radius=0.11, zorder=2)
    rbox(ax, 0.48, 10.18, 15.04, 0.27, fc="#37474F", ec="#37474F", lw=0.5, radius=0.06, zorder=3)
    ax.text(
        8.0, 10.315,
        "COMMON EVALUATION FOUNDATION  —  IDENTICAL ACROSS ALL GROUPS",
        ha="center", va="center", fontsize=8.4, fontweight="bold", color="#FFFFFF", zorder=4,
    )

    shared_pills = [
        ("6-DOF Closed-Loop\nDARTSim (C++ Physics)", 2.38),
        ("200 Scenarios (v3)\n& 20 Scenarios (v1)", 2.25),
        ("60 Discrete Actions\n$\\mathcal{A} \\subseteq \\mathcal{CF}$", 2.22),
        ("12 QoS / Safety Reqs\n$R_0 \\ldots R_{11}$ ($\\tau_k$)", 2.25),
        ("12 Tree Surrogates\n$\\{M_k\\}_{k=0}^{11}$ (pre-trained)", 2.48),
        ("Hard Control Deadline\n20–50 ms (Ryzen 9 5950X)", 2.74),
    ]
    px = 0.48
    gap = (15.04 - sum(w for _, w in shared_pills)) / (len(shared_pills) - 1)
    for label, pw in shared_pills:
        rbox(ax, px, 9.60, pw, 0.50, fc="#FFFFFF", ec="#607D8B", lw=0.95, radius=0.07, zorder=3)
        ax.text(px + pw / 2, 9.85, label, ha="center", va="center",
                fontsize=7.15, fontweight="bold", color="#263238", zorder=4, linespacing=1.2)
        px += pw + gap

    # ── BRANCHING CONNECTORS (clean short arrows; legend sits safely between them) ──
    col_specs = [
        (0.30, 4.98),   # Group 1 (center 2.79)
        (5.51, 4.98),   # Group 2 (center 8.00)
        (10.72, 4.98),  # Group 3 (center 13.21)
    ]
    colors = ["#1565C0", "#6A1B9A", "#C62828"]
    for (cx, cw), col in zip(col_specs, colors):
        mid = cx + cw / 2
        arrow(ax, mid, 9.50, mid, 9.08, color=col, lw=1.7)

    # Legend pills tucked cleanly in the open gaps between arrows (never overlapping!)
    rbox(ax, 3.30, 9.20, 0.22, 0.16, fc="#E8F5E9", ec="#2E7D32", lw=1.1, ls="--", radius=0.03)
    ax.text(3.60, 9.28, "Dashed green = shared core inside group", ha="left", va="center",
            fontsize=7.0, color="#1B5E20", fontweight="bold")
    rbox(ax, 8.58, 9.20, 0.22, 0.16, fc="#FFF3E0", ec="#EF6C00", lw=1.1, ls="--", radius=0.03)
    ax.text(8.88, 9.28, "Dashed orange = online search (no RL policy)", ha="left", va="center",
            fontsize=7.0, color="#E65100", fontweight="bold")

    # Shared vertical coordinates for the 3 group columns
    col_y0 = 3.74
    col_h = 5.32
    core_y = 7.77
    core_h = 0.62
    c1_y, c1_h = 6.26, 1.39
    c2_y, c2_h = 5.06, 1.09
    c3_y, c3_h = 4.00, 0.96
    note_y = 3.87

    # ══════════════════════════════════════════════════════════════════════
    # GROUP 1: PROPOSED TWO-TIER & UNREFINED VARIANTS
    # ══════════════════════════════════════════════════════════════════════
    g1x, g1w = 0.30, 4.98
    rbox(ax, g1x, col_y0, g1w, col_h, fc="#F0F6FC", ec="#1565C0", lw=1.8, radius=0.12, zorder=1)
    rbox(ax, g1x + 0.08, col_y0 + col_h - 0.50, g1w - 0.16, 0.42, fc="#1565C0", ec="#1565C0", lw=0.5, radius=0.08, zorder=2)
    ax.text(g1x + g1w / 2, col_y0 + col_h - 0.23, "GROUP 1 — Proposed Two-Tier & Unrefined Variants",
            ha="center", va="center", fontsize=8.95, fontweight="bold", color="#FFFFFF", zorder=3)
    ax.text(g1x + g1w / 2, col_y0 + col_h - 0.405, "SG-OS Offline Synthesis  +  Optional Online PG-ALR",
            ha="center", va="center", fontsize=6.9, color="#E3F2FD", zorder=3)

    # Shared Core (dashed green)
    rbox(ax, g1x + 0.15, core_y, g1w - 0.30, core_h, fc="#E8F5E9", ec="#2E7D32", lw=1.3, ls="--", radius=0.08, zorder=2)
    ax.text(g1x + g1w / 2, core_y + core_h - 0.15, "COMMON CORE WITHIN GROUP 1",
            ha="center", va="center", fontsize=7.1, fontweight="bold", color="#1B5E20", zorder=4)
    ax.text(g1x + g1w / 2, core_y + 0.21,
            "SG-OS offline shaping on 90.98% fail buffer  ·  Bandit DQN ($d = 1$)\n"
            "Utility incentive $\\mathcal{U}_{\\mathrm{inc}}(a)$  ·  Deterministic $\\mathcal{O}(1)$ inference",
            ha="center", va="center", fontsize=6.8, color="#1B5E20", zorder=4, linespacing=1.25)

    # Card 1: RS-DRL+
    draw_method_card(
        ax, g1x + 0.15, c1_y, g1w - 0.30, c1_h,
        title="1. RS-DRL+  (Full Two-Tier Architecture)",
        title_color="#0D47A1",
        lines=[
            "• Offline: MU-RS-DRL policy ($\\mathcal{M}(s,a) + \\mathcal{U}_{\\mathrm{inc}}$)",
            "• Online: 3-stage PG-ALR refinement (CA-EPV)",
            "• Checks Top-$m$ 1-hop $\\mathcal{N}(a_0)$ only if gate triggers",
        ],
        pill_left="0.49 ms (comp.) · 242 ms (Py)",
        pill_right="70.5% ($v_3$) | Gap −3.5",
        ec="#1565C0", lw=1.55,
        pill_bg="#E3F2FD", pill_ec="#64B5F6", pill_tc="#0D47A1",
        pill_right_bg="#C8E6C9", pill_right_ec="#2E7D32", pill_right_tc="#1B5E20",
    )

    # Card 2: MU-RS-DRL
    draw_method_card(
        ax, g1x + 0.15, c2_y, g1w - 0.30, c2_h,
        title="2. MU-RS-DRL  (Offline Margin + Utility)",
        title_color="#2E7D32",
        lines=[
            "• Recoverability margin $\\mathcal{M}(s,a)$ + utility $\\mathcal{U}_{\\mathrm{inc}}$",
            "• No online refinement · 0 runtime surrogate queries",
        ],
        pill_left="0.14 ms (comp.) · 0.18 ms (Py)",
        pill_right="70.0% ($v_3$) | Gap 0.0",
        ec="#2E7D32", lw=1.35,
        pill_bg="#E8F5E9", pill_ec="#81C784", pill_tc="#1B5E20",
        pill_right_bg="#E8F5E9", pill_right_ec="#43A047", pill_right_tc="#1B5E20",
    )

    # Card 3: CM-RS-DRL
    draw_method_card(
        ax, g1x + 0.15, c3_y, g1w - 0.30, c3_h,
        title="3. CM-RS-DRL  (Offline Confidence Buffer)",
        title_color="#00695C",
        lines=[
            "• Normalized cushion buffer $\\bar{\\mathcal{B}}(s,a)$ + $\\mathcal{U}_{\\mathrm{inc}}$",
            "• No online refinement · lowest utility std ($\\sigma = 0.087$)",
        ],
        pill_left="0.15 ms (compiled)",
        pill_right="67.5% ($v_3$) | Gap −3.0",
        ec="#00695C", lw=1.35,
        pill_bg="#E0F2F1", pill_ec="#4DB6AC", pill_tc="#004D40",
        pill_right_bg="#E0F2F1", pill_right_ec="#26A69A", pill_right_tc="#004D40",
    )

    ax.text(g1x + g1w / 2, note_y,
            "Intra-group delta: Online PG-ALR (1 only)  &  $\\mathcal{M}$ vs. $\\bar{\\mathcal{B}}$",
            ha="center", va="center", fontsize=6.65, fontweight="bold", color="#0D47A1", zorder=4)

    # ══════════════════════════════════════════════════════════════════════
    # GROUP 2: SHIELDED, STANDARD & OFFLINE SAFE RL
    # ══════════════════════════════════════════════════════════════════════
    g2x, g2w = 5.51, 4.98
    rbox(ax, g2x, col_y0, g2w, col_h, fc="#FAF5FC", ec="#6A1B9A", lw=1.8, radius=0.12, zorder=1)
    rbox(ax, g2x + 0.08, col_y0 + col_h - 0.50, g2w - 0.16, 0.42, fc="#6A1B9A", ec="#6A1B9A", lw=0.5, radius=0.08, zorder=2)
    ax.text(g2x + g2w / 2, col_y0 + col_h - 0.23, "GROUP 2 — Shielded, Standard & Offline Safe RL",
            ha="center", va="center", fontsize=8.95, fontweight="bold", color="#FFFFFF", zorder=3)
    ax.text(g2x + g2w / 2, col_y0 + col_h - 0.405, "RL Policies Without SG-OS Margin Shaping",
            ha="center", va="center", fontsize=6.9, color="#F3E5F5", zorder=3)

    # Shared Core (dashed green)
    rbox(ax, g2x + 0.15, core_y, g2w - 0.30, core_h, fc="#E8F5E9", ec="#2E7D32", lw=1.3, ls="--", radius=0.08, zorder=2)
    ax.text(g2x + g2w / 2, core_y + core_h - 0.15, "COMMON CORE WITHIN GROUP 2",
            ha="center", va="center", fontsize=7.1, fontweight="bold", color="#1B5E20", zorder=4)
    ax.text(g2x + g2w / 2, core_y + 0.21,
            "Learned Q-network policy trained on same 90.98% fail buffer\n"
            "Same $\\mathcal{O}(1)$ MLP size  ·  No SG-OS recoverability / buffer shaping",
            ha="center", va="center", fontsize=6.8, color="#1B5E20", zorder=4, linespacing=1.25)

    # Card 1: Shielded RS-DRL
    draw_method_card(
        ax, g2x + 0.15, c1_y, g2w - 0.30, c1_h,
        title="1. Shielded RS-DRL  (Full Runtime Shield)",
        title_color="#8E24AA",
        lines=[
            "• Base RS-DRL policy wrapped in safety shield",
            "• Queries ALL 60 actions on surrogates every step",
            "• Highest surrogate score (76.0%) → over-optimistic",
        ],
        pill_left="2.32 ms (comp.) · 133 ms (Py)",
        pill_right="65.0% ($v_3$) | Gap −11.0",
        ec="#8E24AA", lw=1.45,
        pill_bg="#F3E5F5", pill_ec="#BA68C8", pill_tc="#4A148C",
        pill_right_bg="#FFE0B2", pill_right_ec="#EF6C00", pill_right_tc="#E65100",
    )

    # Card 2: CPQ & COptiDICE
    draw_method_card(
        ax, g2x + 0.15, c2_y, g2w - 0.30, c2_h,
        title="2. CPQ & COptiDICE  (Offline Safe RL)",
        title_color="#5E35B1",
        lines=[
            "• Binary constraint-cost penalty / distribution corr.",
            "• No online surrogate check or utility incentive",
        ],
        pill_left="0.46–0.58 ms (PyTorch)",
        pill_right="69.5% ($v_3$) | −1.5 / +3.5",
        ec="#5E35B1", lw=1.3,
        pill_bg="#EDE7F6", pill_ec="#9575CD", pill_tc="#311B92",
        pill_right_bg="#EDE7F6", pill_right_ec="#7E57C2", pill_right_tc="#311B92",
    )

    # Card 3: RS-DRL & Baseline DQN
    draw_method_card(
        ax, g2x + 0.15, c3_y, g2w - 0.30, c3_h,
        title="3. RS-DRL & Baseline DQN",
        title_color="#546E7A",
        lines=[
            "• RS-DRL: uniform Bernoulli $\\rho=0.30$, fixed $r_{\\mathrm{opt}}=1.0$",
            "• DQN: unshaped ($\\rho=0.0$), bootstrapped ($d=0$)",
        ],
        pill_left="0.47–0.50 ms (PyTorch)",
        pill_right="67.5% / 66.0% ($v_3$)",
        ec="#607D8B", lw=1.3,
        pill_bg="#ECEFF1", pill_ec="#90A4AE", pill_tc="#263238",
        pill_right_bg="#ECEFF1", pill_right_ec="#90A4AE", pill_right_tc="#263238",
    )

    ax.text(g2x + g2w / 2, note_y,
            "Delta vs. G1: no SG-OS shaping; 60-action shield is 4.7× slower",
            ha="center", va="center", fontsize=6.6, fontweight="bold", color="#4A148C", zorder=4)

    # ══════════════════════════════════════════════════════════════════════
    # GROUP 3: SEARCH-BASED & XAI-GUIDED (SBSE)
    # ══════════════════════════════════════════════════════════════════════
    g3x, g3w = 10.72, 4.98
    rbox(ax, g3x, col_y0, g3w, col_h, fc="#FFF6F6", ec="#C62828", lw=1.8, radius=0.12, zorder=1)
    rbox(ax, g3x + 0.08, col_y0 + col_h - 0.50, g3w - 0.16, 0.42, fc="#C62828", ec="#C62828", lw=0.5, radius=0.08, zorder=2)
    ax.text(g3x + g3w / 2, col_y0 + col_h - 0.23, "GROUP 3 — Search-Based & XAI-Guided (SBSE)",
            ha="center", va="center", fontsize=8.95, fontweight="bold", color="#FFFFFF", zorder=3)
    ax.text(g3x + g3w / 2, col_y0 + col_h - 0.405, "Online Iterative Search (No Learned Policy)",
            ha="center", va="center", fontsize=6.9, color="#FFEBEE", zorder=3)

    # Shared Core (dashed orange)
    rbox(ax, g3x + 0.15, core_y, g3w - 0.30, core_h, fc="#FFF3E0", ec="#EF6C00", lw=1.3, ls="--", radius=0.08, zorder=2)
    ax.text(g3x + g3w / 2, core_y + core_h - 0.15, "COMMON CORE WITHIN GROUP 3",
            ha="center", va="center", fontsize=7.1, fontweight="bold", color="#E65100", zorder=4)
    ax.text(g3x + g3w / 2, core_y + 0.21,
            "NO learned RL policy  ·  Starts search from scratch each step\n"
            "Iteratively queries surrogate models $\\{M_k\\}$ online",
            ha="center", va="center", fontsize=6.8, color="#BF360C", zorder=4, linespacing=1.25)

    # Card 1: XDA-II & XDA (PDP)
    draw_method_card(
        ax, g3x + 0.15, c1_y, g3w - 0.30, c1_h,
        title="1. XDA-II (SHAP/PFI)  &  XDA (PDP)",
        title_color="#C62828",
        lines=[
            "• Hill-climbing on top-attributed control dimensions",
            "• XDA-II-SHAP prep takes 5,517 s (>1.53 h) offline",
            "• High reality gap: −20.0 pp (XDA-II), −10.0 pp (PDP)",
        ],
        pill_left="3.68–5.04 ms (comp.) · 513+ ms (Py)",
        pill_right="50.0% / 60.0% ($v_3$)",
        ec="#C62828", lw=1.45,
        pill_bg="#FFEBEE", pill_ec="#E57373", pill_tc="#B71C1C",
        pill_right_bg="#FFCDD2", pill_right_ec="#C62828", pill_right_tc="#B71C1C",
    )

    # Card 2: NSGA-III & FITEST
    draw_method_card(
        ax, g3x + 0.15, c2_y, g3w - 0.30, c2_h,
        title="2. NSGA-III  &  FITEST",
        title_color="#AD1457",
        lines=[
            "• Evolutionary / genetic search across 12 objectives",
            "• Unbounded per-step runtime violates 20–50 ms limit",
        ],
        pill_left=">100 s (NSGA-III) · 133.95 s (FITEST)",
        pill_right="55.0% / 50.0% ($v_3$)",
        ec="#AD1457", lw=1.35,
        pill_bg="#FCE4EC", pill_ec="#F06292", pill_tc="#880E4F",
        pill_right_bg="#FFCDD2", pill_right_ec="#D32F2F", pill_right_tc="#B71C1C",
    )

    # Paradigm Difference Callout Box
    rbox(ax, g3x + 0.15, c3_y, g3w - 0.30, c3_h, fc="#FFFFFF", ec="#D84315", lw=1.15, ls=":", radius=0.08, zorder=3)
    ax.text(g3x + g3w / 2, c3_y + c3_h - 0.17, "KEY PARADIGM DIFFERENCE vs. GROUPS 1 & 2",
            ha="center", va="center", fontsize=7.15, fontweight="bold", color="#BF360C", zorder=4)
    ax.text(g3x + g3w / 2, c3_y + 0.38,
            "• Zero amortized policy weights ($\\theta$): pays search cost every step\n"
            "• Surrogate-only optimization amplifies reality gap under $v_3$\n"
            "• In Python, XDA-II is 1,049× slower than compiled RS-DRL+",
            ha="center", va="center", fontsize=6.85, color="#37474F", zorder=4, linespacing=1.32)

    ax.text(g3x + g3w / 2, note_y,
            "Delta vs. G1–2: iterative search replaces $\\mathcal{O}(1)$ policy lookup",
            ha="center", va="center", fontsize=6.6, fontweight="bold", color="#B71C1C", zorder=4)

    # ══════════════════════════════════════════════════════════════════════
    # COMPACT COMPONENT COMPARISON MATRIX (7 AXES × 8 METHOD COLUMNS)
    # ══════════════════════════════════════════════════════════════════════
    mx0, my0 = 0.30, 0.88
    mw, mh = 15.40, 2.66
    rbox(ax, mx0, my0, mw, mh, fc="#FFFFFF", ec="#37474F", lw=1.4, radius=0.08, zorder=2)

    label_w = 3.00
    cols = [
        ("RS-DRL+",        "#1565C0"),
        ("MU-RS-DRL",      "#2E7D32"),
        ("CM-RS-DRL",      "#00695C"),
        ("Shielded\nRS-DRL", "#8E24AA"),
        ("CPQ /\nCOptiDICE", "#5E35B1"),
        ("RS-DRL /\nDQN",  "#546E7A"),
        ("XDA-II /\nXDA",  "#C62828"),
        ("NSGA-III /\nFITEST", "#AD1457"),
    ]
    cw = (mw - label_w) / len(cols)

    header_h = 0.50
    rows = [
        ("Learned $\\mathcal{O}(1)$ RL Policy",
         ["✓", "✓", "✓", "✓", "✓", "✓", "✗", "✗"]),
        ("Single-Step Bandit ($d = 1$)",
         ["✓", "✓", "✓", "✗ ($d$=0)", "◐ (Safe RL)", "✗ ($d$=0)", "—", "—"]),
        ("SG-OS Margin / Buffer Shaping",
         ["✓ ($\\mathcal{M}$)", "✓ ($\\mathcal{M}$)", "✓ ($\\bar{\\mathcal{B}}$)", "✗ ($\\rho$=0.3)", "✗ (cost)", "◐ / ✗", "—", "—"]),
        ("Online Safety Check / Search",
         ["1-hop (Top-$m$)", "None", "None", "All 60", "None", "None", "Hill-climb", "Population"]),
        ("Runtime Surrogate Queries",
         ["≤ 2m+1 (gated)", "0", "0", "60", "0", "0", "Iterative", "Iterative"]),
        ("Pre-Compiled (Numba + TS)",
         ["✓ (0.49 ms)", "✓ (0.14 ms)", "✓ (0.15 ms)", "✓ (2.32 ms)", "Py (0.46–0.58)", "Py (0.47–0.50)", "✓ (3.68–5.04)", "✗ (>100 s)"]),
        ("Meets 20–50 ms Hard Deadline",
         ["✓", "✓", "✓", "✓ (comp.)", "✓", "✓", "✓ (comp.)", "✗"]),
    ]
    row_h = (mh - header_h) / len(rows)

    # Matrix header background
    hy = my0 + mh - header_h
    rbox(ax, mx0, hy, label_w, header_h, fc="#263238", ec="#37474F", lw=0.6, radius=0.0, zorder=3)
    ax.text(mx0 + label_w / 2, hy + header_h / 2, "SIDE-BY-SIDE\nCOMPONENT MATRIX",
            ha="center", va="center", fontsize=7.6, fontweight="bold", color="#FFFFFF", zorder=4, linespacing=1.18)

    for j, (cname, ccol) in enumerate(cols):
        cx = mx0 + label_w + j * cw
        ax.add_patch(Rectangle((cx, hy), cw, header_h, facecolor=ccol, edgecolor="#FFFFFF", lw=0.8, zorder=3))
        ax.text(cx + cw / 2, hy + header_h / 2, cname,
                ha="center", va="center", fontsize=7.45, fontweight="bold", color="#FFFFFF", zorder=4, linespacing=1.12)

    def cell_color(val: str):
        if val.startswith("✓"):
            return "#1B5E20", "#E8F5E9"
        if val.startswith("✗"):
            return "#B71C1C", "#FFEBEE"
        if val.startswith("◐"):
            return "#E65100", "#FFF3E0"
        if val in ("None", "0", "—"):
            return "#546E7A", None
        if val in ("All 60", "60", "Iterative", "Hill-climb", "Population"):
            return "#BF360C", "#FFF8E1"
        if val.startswith("1-hop") or val.startswith("≤"):
            return "#0D47A1", "#E3F2FD"
        return "#37474F", None

    # Matrix rows
    for i, (rlabel, vals) in enumerate(rows):
        ry = hy - (i + 1) * row_h
        stripe = "#F7F9FB" if i % 2 == 0 else "#FFFFFF"
        ax.add_patch(Rectangle((mx0, ry), label_w, row_h, facecolor=stripe, edgecolor="#CFD8DC", lw=0.5, zorder=2))
        ax.text(mx0 + 0.14, ry + row_h / 2, rlabel, ha="left", va="center",
                fontsize=7.35, fontweight="bold", color="#263238", zorder=4)
        for j, val in enumerate(vals):
            cx = mx0 + label_w + j * cw
            tc, tint = cell_color(val)
            ax.add_patch(Rectangle((cx, ry), cw, row_h, facecolor=tint or stripe, edgecolor="#CFD8DC", lw=0.5, zorder=2))
            ax.text(cx + cw / 2, ry + row_h / 2, val, ha="center", va="center",
                    fontsize=7.1 if len(val) > 6 else 8.2,
                    fontweight="bold" if val.startswith(("✓", "✗", "◐")) or len(val) <= 2 else "normal",
                    color=tc, zorder=4)

    # Bold vertical group separators inside matrix (after col 3 and col 6)
    for sep_idx, scol in [(3, "#1565C0"), (6, "#6A1B9A")]:
        sx = mx0 + label_w + sep_idx * cw
        ax.plot([sx, sx], [my0, my0 + mh], color=scol, lw=2.0, zorder=5)

    # ── FOOTER: GROUP 4 BASELINES + COMPILATION NOTE (2 crisp lines) ──────
    rbox(ax, 0.30, 0.14, 15.40, 0.56, fc="#ECEFF1", ec="#78909C", lw=1.0, radius=0.07, zorder=2)
    ax.text(
        8.0, 0.52,
        "Group 4 — Control Baselines (reference floor):   Random Search (uniform sampling, 19.49 ms Py, 25.0% survival)   ·   "
        "Unadapted (static default, 0.00 ms, 9.0% survival)",
        ha="center", va="center", fontsize=7.25, fontweight="bold", color="#263238", zorder=4,
    )
    ax.text(
        8.0, 0.29,
        "Note: Pre-flight compilation (Numba + TorchScript) takes 3.14 s offline and is excluded from runtime ms values.   ·   "
        "Matrix Legend:   ✓ Included   ◐ Partial / Baseline   ✗ Absent   — Not applicable",
        ha="center", va="center", fontsize=6.95, color="#455A64", zorder=4,
    )

    out_dir.mkdir(parents=True, exist_ok=True)
    pdf_path = out_dir / "fig_dartsim_method_groups.pdf"
    png_path = out_dir / "fig_dartsim_method_groups.png"
    fig.savefig(pdf_path, bbox_inches="tight", pad_inches=0.08)
    fig.savefig(png_path, dpi=300, bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)
    print(f"Saved: {pdf_path} ({pdf_path.stat().st_size:,} bytes)")
    print(f"Saved: {png_path} ({png_path.stat().st_size:,} bytes)")


if __name__ == "__main__":
    build_figure(Path("figures"))
