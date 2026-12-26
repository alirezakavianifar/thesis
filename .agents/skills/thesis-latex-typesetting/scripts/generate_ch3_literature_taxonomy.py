"""Generate a publication-grade, literature-only taxonomy tree for Chapter 3.

Strictly covers prior-art decision-making approaches in self-adaptive/autonomic
systems reviewed in Chapter 3, with ZERO mention of proposed thesis methods
(RS-DRL, RS-DRL+, SG-OS, CA-EPV, MU-RS-DRL, CM-RS-DRL, PG-ALR) and ZERO
Chapter 5 empirical benchmark numbers.

Outputs both PDF (vector, for XeLaTeX inclusion) and PNG (300 DPI preview).
"""

from pathlib import Path as FilePath
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.path import Path


def create_ch3_literature_taxonomy(out_pdf: str, out_png: str) -> None:
    plt.rcParams["mathtext.fontset"] = "cm"
    plt.rcParams["font.sans-serif"] = ["Arial", "Helvetica", "DejaVu Sans"]

    fig, ax = plt.subplots(figsize=(17.0, 10.6), dpi=300)
    ax.set_xlim(0, 22.0)
    ax.set_ylim(0, 13.6)
    ax.axis("off")

    # Palette (consistent with dissertation figures)
    c_slate_dark = "#0F172A"
    c_slate_mid = "#334155"
    c_slate_muted = "#475569"

    c_blue_border, c_blue_fill, c_blue_title = "#2563EB", "#EFF6FF", "#1E3A8A"
    c_teal_border, c_teal_fill, c_teal_title = "#0D9488", "#F0FDFA", "#115E59"
    c_rose_border, c_rose_fill, c_rose_title = "#E11D48", "#FFF1F2", "#881337"
    c_emerald_border, c_emerald_fill, c_emerald_title = "#059669", "#ECFDF5", "#065F46"
    c_indigo_border, c_indigo_fill, c_indigo_title = "#4F46E5", "#EEF2FF", "#312E81"
    c_purple_border, c_purple_fill, c_purple_title = "#7C3AED", "#F5F3FF", "#4C1D95"
    c_amber_border, c_amber_fill, c_amber_title = "#D97706", "#FEF3C7", "#78350F"

    def draw_card(cx, cy, w, h, fill, border, r=0.18, lw=1.4, ls="-"):
        box = patches.FancyBboxPatch(
            (cx - w / 2, cy - h / 2),
            w,
            h,
            boxstyle=f"round,pad=0,rounding_size={r}",
            facecolor=fill,
            edgecolor=border,
            linewidth=lw,
            linestyle=ls,
        )
        ax.add_patch(box)

    def draw_arrow(x0, y0, x1, y1, color, lw=1.25):
        ax.annotate(
            "",
            xy=(x1, y1),
            xytext=(x0, y0),
            arrowprops=dict(
                arrowstyle="-|>,head_length=0.55,head_width=0.35",
                color=color,
                lw=lw,
                shrinkA=0,
                shrinkB=0,
            ),
        )

    def draw_orthogonal_bus(x_top, y_top, y_bus, x_targets, y_targets, color, lw=1.4):
        ax.plot([x_top, x_top], [y_top, y_bus], color=color, lw=lw)
        ax.plot([min(x_targets), max(x_targets)], [y_bus, y_bus], color=color, lw=lw)
        for xt, yt in zip(x_targets, y_targets):
            draw_arrow(xt, y_bus, xt, yt, color=color, lw=lw)

    # =============================================================
    # 0. ROOT CARD
    # =============================================================
    draw_card(11.0, 12.45, 16.0, 1.35, "#FFFFFF", c_blue_border, r=0.25, lw=1.9)
    ax.text(
        11.0,
        12.82,
        "Decision-Making Approaches in Self-Adaptive & Autonomic Systems",
        ha="center",
        va="center",
        fontsize=13.0,
        fontweight="bold",
        color=c_blue_title,
    )
    ax.text(
        11.0,
        12.40,
        "Taxonomy of Prior-Art Methods Reviewed Across Five Evaluation Dimensions (Chapter 3)",
        ha="center",
        va="center",
        fontsize=8.6,
        fontweight="bold",
        color=c_slate_dark,
    )
    ax.text(
        11.0,
        12.00,
        "Adaptation Space Size  |  Non-Stationarity  |  Domain Independence  |  Real-Time Scalability  |  Escaping Local Optima",
        ha="center",
        va="center",
        fontsize=7.6,
        color=c_slate_muted,
    )

    # 4 Main Columns
    col_x = [2.95, 8.32, 13.68, 19.05]
    col_w = 4.90
    y_hdr = 10.55
    h_hdr = 1.02

    draw_orthogonal_bus(
        11.0,
        11.775,
        11.35,
        col_x,
        [y_hdr + h_hdr / 2] * 4,
        c_slate_mid,
        lw=1.55,
    )

    # =============================================================
    # COLUMN 1: SUPERVISED ML PRUNING (Section 3.3.1)
    # =============================================================
    x1 = col_x[0]
    draw_card(x1, y_hdr, col_w, h_hdr, c_teal_fill, c_teal_border, lw=1.6)
    ax.text(x1, y_hdr + 0.22, "1. Supervised ML Pruning", ha="center", va="center", fontsize=9.8, fontweight="bold", color=c_teal_title)
    ax.text(x1, y_hdr - 0.18, "Pre-Planning Space Reduction\n(Section 3.3.1)", ha="center", va="center", fontsize=7.4, color=c_teal_title, linespacing=1.2)

    draw_arrow(x1, y_hdr - h_hdr / 2, x1, 9.48, c_teal_border, lw=1.35)

    draw_card(x1, 8.58, col_w, 1.80, c_teal_fill, c_teal_border)
    ax.text(x1, 9.20, "ML4EAS (Quin et al., 2019/2022)", ha="center", va="center", fontsize=8.3, fontweight="bold", color=c_teal_title)
    ax.text(
        x1,
        8.36,
        "• Classifiers (Decision Tree, Random Forest)\n"
        "• Learns on historical design-time traces\n"
        "• Prunes low-QoS options before planning\n"
        "• Strength: Fast online filtering\n"
        "• Limit: Labeled-data & drift sensitivity",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x1, 7.68, x1, 7.20, c_teal_border, lw=1.3)

    draw_card(x1, 6.28, col_w, 1.84, c_teal_fill, c_teal_border)
    ax.text(x1, 6.92, "Hybrid ML Pruning\n(Kachi & Bouanaka, 2023)", ha="center", va="center", fontsize=8.1, fontweight="bold", color=c_teal_title, linespacing=1.15)
    ax.text(
        x1,
        6.00,
        "• Combines classification & regression\n"
        "• Cuts search space up to 60% (stable env.)\n"
        "• Strength: High space-reduction ratio\n"
        "• Limit: Severe degradation under drift",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x1, 5.36, x1, 4.88, c_teal_border, lw=1.3)

    draw_card(x1, 3.98, col_w, 1.80, "#F8FAFC", c_teal_border, ls="--")
    ax.text(x1, 4.60, "Concept-Drift Constraint\n(Gheibi & Weyns, 2024)", ha="center", va="center", fontsize=8.0, fontweight="bold", color=c_slate_dark, linespacing=1.15)
    ax.text(
        x1,
        3.72,
        "• Dynamic interference invalidates static models\n"
        "• Requires costly, risky online retraining\n"
        "• Core trade-off: Scalability vs. robustness",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_muted,
        linespacing=1.30,
    )

    # =============================================================
    # COLUMN 2: ONLINE SEARCH & METAHEURISTICS (Section 3.3.2)
    # =============================================================
    x2 = col_x[1]
    draw_card(x2, y_hdr, col_w, h_hdr, c_rose_fill, c_rose_border, lw=1.6)
    ax.text(x2, y_hdr + 0.22, "2. Online Search & Heuristics", ha="center", va="center", fontsize=9.8, fontweight="bold", color=c_rose_title)
    ax.text(x2, y_hdr - 0.18, "Model-Free Runtime Optimization\n(Section 3.3.2)", ha="center", va="center", fontsize=7.4, color=c_rose_title, linespacing=1.2)

    draw_arrow(x2, y_hdr - h_hdr / 2, x2, 9.48, c_rose_border, lw=1.35)

    draw_card(x2, 8.58, col_w, 1.80, c_rose_fill, c_rose_border)
    ax.text(x2, 9.20, "SASS / Hill Climbing\n(Coker, 2015)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=c_rose_title, linespacing=1.15)
    ax.text(
        x2,
        8.30,
        "• Randomized local neighborhood search\n"
        "• Zero offline training data required\n"
        "• Strength: Lightweight per-step updates\n"
        "• Limit: Easily trapped in local optima",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x2, 7.68, x2, 7.20, c_rose_border, lw=1.3)

    draw_card(x2, 6.28, col_w, 1.84, c_rose_fill, c_rose_border)
    ax.text(x2, 6.92, "Genetic Programming & EA\n(Kinneer et al., 2018–2021)", ha="center", va="center", fontsize=8.1, fontweight="bold", color=c_rose_title, linespacing=1.15)
    ax.text(
        x2,
        6.00,
        "• Evolves populations of adaptation plans\n"
        "• Strength: Better escape from local optima\n"
        "• Limit: High evaluation cost per cycle;\n"
        "  seconds-to-minutes latency (>1,000 options)",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x2, 5.36, x2, 4.88, c_rose_border, lw=1.3)

    draw_card(x2, 3.98, col_w, 1.80, c_rose_fill, c_rose_border)
    ax.text(x2, 4.60, "FEMOSAA / MOEA\n(Chen et al., 2018)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=c_rose_title, linespacing=1.15)
    ax.text(
        x2,
        3.70,
        "• Multi-objective Pareto optimization\n"
        "• Balances conflicting QoS (energy/latency)\n"
        "• Strength: Training-free Pareto coverage\n"
        "• Limit: Misses strict real-time deadlines",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    # =============================================================
    # COLUMN 3: RL & ADVANCED RL (Sections 3.3.3 & 3.4)
    # =============================================================
    x3 = col_x[2]
    draw_card(x3, y_hdr, col_w, h_hdr, c_emerald_fill, c_emerald_border, lw=1.6)
    ax.text(x3, y_hdr + 0.22, "3. Reinforcement Learning", ha="center", va="center", fontsize=9.8, fontweight="bold", color=c_emerald_title)
    ax.text(x3, y_hdr - 0.18, "Core RL & Advanced Techniques\n(Sections 3.3.3 & 3.4)", ha="center", va="center", fontsize=7.4, color=c_emerald_title, linespacing=1.2)

    draw_arrow(x3, y_hdr - h_hdr / 2, x3, 9.48, c_emerald_border, lw=1.35)

    draw_card(x3, 8.58, col_w, 1.80, c_emerald_fill, c_emerald_border)
    ax.text(x3, 9.20, "Tabular RL & Early Adaptive RL\n(Kim & Park; Metzger; Câmara)", ha="center", va="center", fontsize=8.0, fontweight="bold", color=c_emerald_title, linespacing=1.15)
    ax.text(
        x3,
        8.28,
        "• Q-Learning, SOA RL, and RLMC\n"
        "• Strength: Model-free online learning\n"
        "• Limit: Exponential table growth\n"
        "  (curse of dimensionality in large spaces)",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x3, 7.68, x3, 7.20, c_emerald_border, lw=1.3)

    draw_card(x3, 6.28, col_w, 1.84, c_emerald_fill, c_emerald_border)
    ax.text(x3, 6.92, "Deep RL & Exploration\n(DQN, ε-greedy, Boltzmann, UCB)", ha="center", va="center", fontsize=8.0, fontweight="bold", color=c_emerald_title, linespacing=1.15)
    ax.text(
        x3,
        5.98,
        "• Neural value approximation (Mnih; Du)\n"
        "• Strength: Fast online inference\n"
        "• Limit: Local optima under ε-greedy;\n"
        "  UCB uncertainty overhead at high |A|",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x3, 5.36, x3, 4.88, c_emerald_border, lw=1.3)

    draw_card(x3, 3.98, col_w, 1.80, c_indigo_fill, c_indigo_border)
    ax.text(x3, 4.60, "Hindsight & Reward Shaping\n(HER, Soft HER, PBRS)", ha="center", va="center", fontsize=8.0, fontweight="bold", color=c_indigo_title, linespacing=1.15)
    ax.text(
        x3,
        3.68,
        "• HER / Soft HER (Andrychowicz; He):\n"
        "  Goal-conditioned ≠ threshold-based SAS\n"
        "• PBRS (Ng et al., 1999): Guarantees policy\n"
        "  invariance, but relies on static Φ(s)",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    # =============================================================
    # COLUMN 4: RUNTIME FORMAL VERIFICATION (Section 3.5)
    # =============================================================
    x4 = col_x[3]
    draw_card(x4, y_hdr, col_w, h_hdr, c_purple_fill, c_purple_border, lw=1.6)
    ax.text(x4, y_hdr + 0.22, "4. Formal Verification", ha="center", va="center", fontsize=9.8, fontweight="bold", color=c_purple_title)
    ax.text(x4, y_hdr - 0.18, "Runtime Assurance & Hybrid Shields\n(Section 3.5)", ha="center", va="center", fontsize=7.4, color=c_purple_title, linespacing=1.2)

    draw_arrow(x4, y_hdr - h_hdr / 2, x4, 9.48, c_purple_border, lw=1.35)

    draw_card(x4, 8.58, col_w, 1.80, c_purple_fill, c_purple_border)
    ax.text(x4, 9.20, "QVR & ActivFORMS\n(Calinescu; Weyns et al.)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=c_purple_title, linespacing=1.15)
    ax.text(
        x4,
        8.28,
        "• DTMC / MDP models with PCTL properties\n"
        "• Active formal models inside MAPE-K\n"
        "• Strength: Strong mathematical guarantees\n"
        "• Limit: Exhaustive analysis is prohibitive",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x4, 7.68, x4, 7.20, c_purple_border, lw=1.3)

    draw_card(x4, 6.28, col_w, 1.84, c_purple_fill, c_purple_border)
    ax.text(x4, 6.92, "UPPAAL-SMC\n(David et al., 2015)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=c_purple_title, linespacing=1.15)
    ax.text(
        x4,
        5.98,
        "• Monte Carlo simulation + Wald SPRT\n"
        "• Bounded confidence levels (α, β)\n"
        "• Strength: Faster than exhaustive PMC\n"
        "• Limit: Hundreds of runs per candidate",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    draw_arrow(x4, 5.36, x4, 4.88, c_purple_border, lw=1.3)

    draw_card(x4, 3.98, col_w, 1.80, c_purple_fill, c_purple_border)
    ax.text(x4, 4.60, "Tandem RL + Safety Filter\n(Câmara et al., 2020)", ha="center", va="center", fontsize=8.2, fontweight="bold", color=c_purple_title, linespacing=1.15)
    ax.text(
        x4,
        3.68,
        "• Sequential RL policy + formal guard\n"
        "• Blocks unsafe actions before execution\n"
        "• Strength: Combines learning & safety\n"
        "• Limit: Blocking latency; binary feedback",
        ha="center",
        va="center",
        fontsize=7.0,
        color=c_slate_dark,
        linespacing=1.28,
    )

    # =============================================================
    # BOTTOM: SYNTHESIZED RESEARCH GAPS (Section 3.6.1)
    # =============================================================
    gap_y = 1.48
    gap_h = 1.72
    box_gaps = patches.FancyBboxPatch(
        (0.50, gap_y - gap_h / 2),
        21.0,
        gap_h,
        boxstyle="round,pad=0,rounding_size=0.28",
        facecolor="#FFFBEB",
        edgecolor=c_amber_border,
        linewidth=1.8,
        linestyle="--",
    )
    ax.add_patch(box_gaps)

    # Connectors from all 4 columns down to the gaps panel
    for xc in col_x:
        draw_arrow(xc, 3.08, xc, gap_y + gap_h / 2 + 0.02, c_amber_border, lw=1.3)

    ax.text(
        11.0,
        gap_y + 0.56,
        "IDENTIFIED TRIPARTITE RESEARCH GAP (SECTION 3.6.1)",
        ha="center",
        va="center",
        fontsize=9.4,
        fontweight="bold",
        color=c_amber_title,
    )

    gap_specs = [
        (
            4.10,
            "Gap 1: Scalability vs. Verification Latency",
            "Large discrete spaces (>1,000 options) cause blocking\nformal/evolutionary checks to violate real-time deadlines.",
        ),
        (
            11.00,
            "Gap 2: Goal-Threshold Mismatch",
            "HER / Soft HER assume point-goal targets, which\ninvalidate relabeling under threshold-based QoS limits.",
        ),
        (
            17.90,
            "Gap 3: Static-Dynamic Potential Gap",
            "Classical PBRS relies on static design-time potentials\nΦ(s) that become misleading under runtime concept drift.",
        ),
    ]
    for gx, gtitle, gbody in gap_specs:
        draw_card(gx, gap_y - 0.18, 6.20, 0.98, c_amber_fill, c_amber_border, r=0.14, lw=1.2)
        ax.text(gx, gap_y + 0.08, gtitle, ha="center", va="center", fontsize=8.0, fontweight="bold", color=c_amber_title)
        ax.text(gx, gap_y - 0.32, gbody, ha="center", va="center", fontsize=6.9, color=c_slate_dark, linespacing=1.25)

    # Save both PDF and PNG
    FilePath(out_pdf).parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(out_pdf, bbox_inches="tight")
    plt.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved: {out_pdf} and {out_png}")


if __name__ == "__main__":
    create_ch3_literature_taxonomy(
        "figures/fig_ch3_literature_taxonomy.pdf",
        "figures/fig_ch3_literature_taxonomy.png",
    )
