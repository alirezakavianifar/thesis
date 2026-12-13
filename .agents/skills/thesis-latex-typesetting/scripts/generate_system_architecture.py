"""
Generate Publication-Quality High-Level System Architecture Diagram (Figure 1)
==============================================================================
Illustrates the dual-tiered self-adaptation architecture tailored to RS-DRL+:
1. Top Tier: Managed Self-Adaptive System & Operational Environment
2. Online Tier (CA-EPV / PG-ALR): MAPE-K Feedback Loop (Monitor, Analyze,
   3-Stage Planner, Executor) + Shared Knowledge Base
3. Offline Tier (SG-OS): Experience Buffer, Guided Reward Reshaping Engine
   (MU-RS-DRL / CM-RS-DRL), and DQN Policy Learning
"""

import matplotlib.pyplot as plt
import matplotlib.patches as patches
from pathlib import Path


def generate_system_architecture_diagram():
    # Setup high-resolution figure (16x9.6 ratio, ideal for publication full-width figure*)
    plt.rcParams["font.sans-serif"] = "DejaVu Sans"
    fig, ax = plt.subplots(figsize=(16.0, 9.6), dpi=300)
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 100)
    ax.axis("off")

    # -------------------------------------------------------------------------
    # Colorblind-Safe Harmonious Academic Palette (Okabe-Ito harmonized)
    # -------------------------------------------------------------------------
    c_managed_fill = "#EBF2F7"   # Soft slate blue
    c_managed_edge = "#1B4F72"   # Deep navy
    c_env_fill = "#FDF3E7"       # Soft warm amber
    c_env_edge = "#B45309"       # Accessible amber-brown
    c_mapek_fill = "#F8F9FA"     # Neutral online container
    c_mapek_edge = "#64748B"     # Slate gray border

    c_mon_fill = "#E6F2FA"       # Light azure
    c_mon_edge = "#0072B2"       # Okabe-Ito blue
    c_ana_fill = "#E8F6F3"       # Light teal
    c_ana_edge = "#009E73"       # Okabe-Ito bluish-green
    c_kb_fill = "#ECEFF1"        # Light silver
    c_kb_edge = "#475569"        # Slate

    c_plan_fill = "#F3F6FA"      # Planner container
    c_plan_edge = "#1D4ED8"      # Strong cobalt blue

    c_drl_fill = "#DCEBFA"       # Stage 1
    c_drl_edge = "#1E40AF"
    c_gate_fill = "#FEF6D8"      # Stage 2
    c_gate_edge = "#A16207"
    c_ref_fill = "#E2F4EA"       # Stage 3
    c_ref_edge = "#047857"

    c_exec_fill = "#E8F6F3"      # Executor
    c_exec_edge = "#007958"

    c_offline_fill = "#F6F0FA"   # Offline SG-OS container
    c_offline_edge = "#6B21A8"   # Deep plum/purple
    c_reshape_fill = "#FCE8E6"   # Guided reshaping engine
    c_reshape_edge = "#B91C1C"   # Deep crimson

    # =========================================================================
    # 1. TOP TIER: Managed Self-Adaptive System & Operational Environment
    # =========================================================================
    box_managed = patches.FancyBboxPatch(
        (3.5, 83.5), 61.0, 13.5,
        boxstyle="round,pad=0.5", linewidth=1.8,
        edgecolor=c_managed_edge, facecolor=c_managed_fill,
    )
    ax.add_patch(box_managed)
    ax.text(
        34.0, 93.7,
        "Managed Self-Adaptive System (e.g., DARTSim UAV Fleet / DeltaIoT WSN)",
        fontsize=11.6, fontweight="bold", color=c_managed_edge, ha="center", va="center",
    )
    ax.text(
        34.0, 88.2,
        r"Closed-Loop Dynamics & QoS/Safety Evaluation under $K$ Requirements $\mathcal{R} = \{R_0, \dots, R_{K-1}\}$"
        "\n"
        r"Controllable Parameters $\mathcal{CF} = \{cf_0, \dots, cf_{D-1}\}$   |   Discrete Action Set $\mathcal{A} \subseteq \mathcal{CF}$",
        fontsize=8.8, color="#1E293B", ha="center", va="center", linespacing=1.45,
    )

    box_env = patches.FancyBboxPatch(
        (73.0, 83.5), 23.5, 13.5,
        boxstyle="round,pad=0.5", linewidth=1.8,
        edgecolor=c_env_edge, facecolor=c_env_fill,
    )
    ax.add_patch(box_env)
    ax.text(
        84.75, 93.7,
        "Operational Environment",
        fontsize=11.6, fontweight="bold", color=c_env_edge, ha="center", va="center",
    )
    ax.text(
        84.75, 88.0,
        r"Observable Factors $\mathcal{OF} = \{of_j\}$"
        "\n"
        "Environmental Stressors\n"
        "(e.g., weather/threats; wireless load)",
        fontsize=8.4, color="#78350F", ha="center", va="center", linespacing=1.38,
    )

    # Environment -> Managed System (clear 7.5-unit corridor between x=65.0 and x=72.5)
    ax.annotate(
        "", xy=(65.2, 87.6), xytext=(72.3, 87.6),
        arrowprops=dict(arrowstyle="->", lw=1.8, color=c_env_edge, ls="--"),
    )
    ax.text(
        68.75, 92.2, "Hazards &\nStressors",
        fontsize=7.9, fontweight="bold", color=c_env_edge,
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor=c_env_edge, lw=0.7),
        zorder=4,
    )

    # =========================================================================
    # 2. MIDDLE TIER: Online MAPE-K Self-Adaptive Managing System (y=32.0..78.2)
    # =========================================================================
    box_mapek = patches.FancyBboxPatch(
        (3.0, 32.0), 94.0, 46.2,
        boxstyle="round,pad=0.8", linewidth=1.5,
        edgecolor=c_mapek_edge, facecolor=c_mapek_fill, zorder=0,
    )
    ax.add_patch(box_mapek)
    ax.text(
        50.0, 76.2,
        "MANAGING SYSTEM (Online Runtime MAPE-K Feedback Loop)",
        fontsize=12.2, fontweight="bold", color="#334155", ha="center", va="center",
    )

    # 2.1 Monitor (x=4.5..20.3, center=12.4)
    box_mon = patches.FancyBboxPatch(
        (4.5, 58.2), 15.8, 13.3,
        boxstyle="round,pad=0.4", linewidth=1.5,
        edgecolor=c_mon_edge, facecolor=c_mon_fill,
    )
    ax.add_patch(box_mon)
    ax.text(12.4, 68.5, "1. MONITOR", fontsize=10.8, fontweight="bold", color=c_mon_edge, ha="center", va="center")
    ax.text(
        12.4, 62.9,
        "Telemetry & Context Ingestion\n"
        r"State Normalization: $s = (cf, of)$"
        "\n"
        r"$\mathcal{S} = \mathcal{CF} \times \mathcal{OF}$",
        fontsize=8.3, color="#0F172A", ha="center", va="center", linespacing=1.42,
    )

    # 2.2 Analyze (x=4.5..20.3, center=12.4)
    box_ana = patches.FancyBboxPatch(
        (4.5, 35.0), 15.8, 16.5,
        boxstyle="round,pad=0.4", linewidth=1.5,
        edgecolor=c_ana_edge, facecolor=c_ana_fill,
    )
    ax.add_patch(box_ana)
    ax.text(12.4, 48.5, "2. ANALYZE", fontsize=10.8, fontweight="bold", color=c_ana_edge, ha="center", va="center")
    ax.text(
        12.4, 41.3,
        "Surrogate Compliance Check\n"
        r"Query $M_k(s)\;\forall k \in \{0, \dots, K-1\}$"
        "\n"
        r"Thresholds $\{\tau_k\}$ ($\tau$ Nominal)"
        "\n"
        r"Trigger Plan if $\min_k M_k(s) < \tau_k$",
        fontsize=8.0, color="#064E3B", ha="center", va="center", linespacing=1.42,
    )

    # 2.3 Shared Knowledge Base (x=25.8..42.4, center=34.1)
    box_kb = patches.FancyBboxPatch(
        (25.8, 47.2), 16.6, 24.3,
        boxstyle="round,pad=0.4", linewidth=1.5,
        edgecolor=c_kb_edge, facecolor=c_kb_fill,
    )
    ax.add_patch(box_kb)

    cyl_x, cyl_y = 34.1, 68.4
    ax.add_patch(patches.Ellipse((cyl_x, cyl_y), 4.6, 1.4, edgecolor=c_kb_edge, facecolor="#CBD5E1", lw=1.2))
    ax.add_patch(patches.Rectangle((cyl_x - 2.3, cyl_y - 3.5), 4.6, 3.5, edgecolor=c_kb_edge, facecolor="#CBD5E1", lw=1.2))
    ax.add_patch(patches.Ellipse((cyl_x, cyl_y - 3.5), 4.6, 1.4, edgecolor=c_kb_edge, facecolor="#94A3B8", lw=1.2))

    ax.text(34.1, 61.9, "SHARED KNOWLEDGE BASE", fontsize=8.5, fontweight="bold", color="#1E293B", ha="center", va="center")
    ax.text(
        34.1, 53.6,
        r"• Pre-trained Surrogates $\{M_k\}_{k=0}^{K-1}$"
        "\n"
        r"• Converged Policy $Q_{\mathrm{MU}}(s, a; \theta)$"
        "\n"
        r"• Thresholds $\{\tau_k\}$, $\epsilon_{\mathrm{threshold}}$, $T_{\max}$"
        "\n"
        r"• Sensitivity Subspace $\mathcal{S}_{\mathrm{XAI}}$ ($\mathrm{Top}\text{-}m$)",
        fontsize=7.6, color="#334155", ha="center", va="center", linespacing=1.48,
    )

    # 2.4 Plan Module: CA-EPV / PG-ALR (x=48.3..77.2, center=62.75)
    box_plan = patches.FancyBboxPatch(
        (48.3, 33.8), 28.9, 38.0,
        boxstyle="round,pad=0.5", linewidth=1.8,
        edgecolor=c_plan_edge, facecolor=c_plan_fill,
    )
    ax.add_patch(box_plan)
    ax.text(
        62.75, 69.8,
        "3. PLAN (CA-EPV / PG-ALR Engine)",
        fontsize=9.8, fontweight="bold", color=c_plan_edge, ha="center", va="center",
    )

    # Stage 1 (x=49.5..76.0, y=59.2..67.4)
    box_st1 = patches.FancyBboxPatch(
        (49.5, 59.2), 26.5, 8.2,
        boxstyle="round,pad=0.25", linewidth=1.2,
        edgecolor=c_drl_edge, facecolor=c_drl_fill,
    )
    ax.add_patch(box_st1)
    ax.text(62.75, 65.4, "Stage 1: Learned Policy Proposal (SG-OS Policy)", fontsize=8.4, fontweight="bold", color=c_drl_edge, ha="center", va="center")
    ax.text(
        62.75, 61.6,
        r"Nominal Action: $a_0 = \arg\max_{a \in \mathcal{A}} Q_{\mathrm{MU}}(s, a)$"
        "\n"
        r"$\mathcal{O}(1)$ Inference (Independent of $|\mathcal{A}|, K$)",
        fontsize=7.9, color="#1E3A8A", ha="center", va="center", linespacing=1.36,
    )

    # Stage 2 (x=49.5..76.0, y=47.5..56.3, midpoint y=51.9)
    box_st2 = patches.FancyBboxPatch(
        (49.5, 47.5), 26.5, 8.8,
        boxstyle="round,pad=0.25", linewidth=1.2,
        edgecolor=c_gate_edge, facecolor=c_gate_fill,
    )
    ax.add_patch(box_st2)
    ax.text(62.75, 54.2, "Stage 2: Risk-Aware Margin Gate", fontsize=8.4, fontweight="bold", color=c_gate_edge, ha="center", va="center")
    ax.text(
        62.75, 50.2,
        r"$\Delta_{\min}(s, a_0) = \min_k(M_k(s, a_0) - \tau_k)$ and $\mathcal{E}(of) \leq \epsilon_{\mathrm{threshold}}$"
        "\n"
        r"Fast Path ($\mathcal{O}(K)$, $\mathcal{O}(1)$ in $|\mathcal{A}|$): Accept $a_0$ if Safe",
        fontsize=7.6, color="#713F12", ha="center", va="center", linespacing=1.36,
    )

    # Stage 3 (x=49.5..76.0, y=34.6..42.8, midpoint y=38.7)
    box_st3 = patches.FancyBboxPatch(
        (49.5, 34.6), 26.5, 8.2,
        boxstyle="round,pad=0.25", linewidth=1.2,
        edgecolor=c_ref_edge, facecolor=c_ref_fill,
    )
    ax.add_patch(box_st3)
    ax.text(62.75, 40.7, "Stage 3: Targeted One-Hop Refinement (PG-ALR)", fontsize=8.2, fontweight="bold", color=c_ref_edge, ha="center", va="center")
    ax.text(
        62.75, 37.0,
        r"Ordered 1-Hop Set $\mathcal{N}(a_0)$ via $\mathrm{Top}\text{-}m(\mathcal{I}_{\mathrm{XAI}})$ ($|\mathcal{N}| \leq 2m+1$)"
        "\n"
        r"Anytime Max-$\mathcal{J}_{\mathrm{gate}}$ Selection ($T_{\max}$, $\mathcal{O}(m \cdot K)$)",
        fontsize=7.6, color="#064E3B", ha="center", va="center", linespacing=1.36,
    )

    # Inter-stage arrows inside PLAN
    ax.annotate("", xy=(62.75, 56.6), xytext=(62.75, 58.95), arrowprops=dict(arrowstyle="->", lw=1.4, color="#334155"))
    ax.annotate("", xy=(62.75, 43.05), xytext=(62.75, 47.25), arrowprops=dict(arrowstyle="->", lw=1.5, color="#B91C1C"))
    ax.text(
        62.75, 45.15, "Violated / High Risk",
        fontsize=7.4, fontweight="bold", color="#B91C1C",
        ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.18", facecolor="#FEF2F2", edgecolor="#B91C1C", lw=0.7),
        zorder=4,
    )

    # 2.5 Executor (x=87.4..95.5, center=91.45, width=8.1)
    box_exe = patches.FancyBboxPatch(
        (87.4, 36.2), 8.1, 30.6,
        boxstyle="round,pad=0.4", linewidth=1.5,
        edgecolor=c_exec_edge, facecolor=c_exec_fill,
    )
    ax.add_patch(box_exe)
    ax.text(91.45, 62.6, "4. EXECUTOR", fontsize=9.6, fontweight="bold", color=c_exec_edge, ha="center", va="center")
    ax.text(
        91.45, 48.8,
        "Dispatches\nVerified\nAction\n"
        r"$a^* \in \mathcal{A}$"
        "\nto\nManaged\nSystem",
        fontsize=8.4, color="#064E3B", ha="center", va="center", linespacing=1.38,
    )

    # =========================================================================
    # 3. BOTTOM TIER: Offline Specification-Guided Synthesis Pipeline (SG-OS)
    # =========================================================================
    box_offline = patches.FancyBboxPatch(
        (3.0, 2.5), 94.0, 22.8,
        boxstyle="round,pad=0.8", linewidth=1.5,
        edgecolor=c_offline_edge, facecolor=c_offline_fill, zorder=0,
    )
    ax.add_patch(box_offline)
    ax.text(
        50.0, 23.3,
        "OFFLINE SPECIFICATION-GUIDED SYNTHESIS PIPELINE (SG-OS)",
        fontsize=11.8, fontweight="bold", color=c_offline_edge, ha="center", va="center",
    )

    # Sub-block 1: Pre-indexed Experience Buffer (x=4.5..24.5)
    box_buf = patches.FancyBboxPatch(
        (4.5, 4.6), 20.0, 15.8,
        boxstyle="round,pad=0.4", linewidth=1.2,
        edgecolor="#475569", facecolor="#ECEFF1",
    )
    ax.add_patch(box_buf)
    ax.text(14.5, 18.0, "Pre-indexed Experience Buffer", fontsize=9.2, fontweight="bold", color="#1E293B", ha="center", va="center")
    ax.text(
        14.5, 11.2,
        r"Transitions: $(s, a, r_{\mathrm{base}}, s', d) \in \mathcal{D}$"
        "\n"
        r"Metadata: $(n_{\mathrm{sat}}, \bar{\Delta}_{\mathrm{def}}, \bar{\mathcal{B}}, \mathcal{U}_{\mathrm{inc}})$"
        "\n"
        r"Failure-Imbalanced Regime ($n_{\mathrm{sat}} < K$)",
        fontsize=7.9, color="#334155", ha="center", va="center", linespacing=1.48,
    )

    # Sub-block 2: Guided Reward Reshaping Engine (x=28.0..70.0)
    box_res = patches.FancyBboxPatch(
        (28.0, 4.6), 42.0, 15.8,
        boxstyle="round,pad=0.4", linewidth=1.5,
        edgecolor=c_reshape_edge, facecolor=c_reshape_fill,
    )
    ax.add_patch(box_res)
    ax.text(
        49.0, 18.1,
        "Guided Reward Reshaping (MU-RS-DRL [Default] / CM-RS-DRL [Ablation])",
        fontsize=9.0, fontweight="bold", color=c_reshape_edge, ha="center", va="center",
    )
    ax.text(
        49.0, 11.1,
        r"• Near-Miss Recoverability Margin: $\mathcal{M}(s, a) = (n_{\mathrm{sat}}/K)^\alpha \exp(-\bar{\Delta}_{\mathrm{def}}/\sigma_\Delta)$"
        "\n"
        r"• Action Utility Incentive: $\mathcal{U}_{\mathrm{inc}}(a) = (u(a)/u^{\max})^\beta$"
        "\n"
        r"• Guided Reshaping Prob.: $P_{\mathrm{reshape}}(s, a) = \rho_{\mathrm{base}} \cdot \mathcal{M}(s, a) \cdot [(1 - \gamma_u) + \gamma_u \mathcal{U}_{\mathrm{inc}}(a)]$"
        "\n"
        r"• Targets — MU: $\tilde{r}_{\mathrm{opt}} = r_{\mathrm{base}}^{\mathrm{MU}} + \mu \cdot \mathcal{U}_{\mathrm{inc}}(a)$   |   CM: $\bar{\mathcal{B}}(s, a) \rightarrow r_{\mathrm{safe}}, \tilde{r}_{\mathrm{CM}}$",
        fontsize=7.8, color="#7F1D1D", ha="center", va="center", linespacing=1.45,
    )

    # Sub-block 3: DQN Policy Learning (x=73.5..95.5)
    box_dqn = patches.FancyBboxPatch(
        (73.5, 4.6), 22.0, 15.8,
        boxstyle="round,pad=0.4", linewidth=1.2,
        edgecolor=c_offline_edge, facecolor="#EDE9FE",
    )
    ax.add_patch(box_dqn)
    ax.text(84.5, 18.0, "DQN Policy Learning", fontsize=9.2, fontweight="bold", color=c_offline_edge, ha="center", va="center")
    ax.text(
        84.5, 11.2,
        r"Minimize TD / Bandit Loss $\mathcal{L}(\theta)$"
        "\n"
        r"over Reshaped Minibatches $B \sim \mathcal{D}$"
        "\n"
        r"Sync $\theta^- \leftarrow \theta$ (when $d = 0$)"
        "\n"
        r"$\rightarrow$ Deploy Converged $Q_{\mathrm{MU}}(s, a)$",
        fontsize=7.9, color="#4C1D95", ha="center", va="center", linespacing=1.44,
    )

    # Offline Pipeline Internal Arrows (clear 2.7-unit gaps)
    ax.annotate("", xy=(27.6, 12.5), xytext=(24.9, 12.5), arrowprops=dict(arrowstyle="->", lw=1.6, color="#334155"))
    ax.annotate("", xy=(73.1, 12.5), xytext=(70.4, 12.5), arrowprops=dict(arrowstyle="->", lw=1.6, color=c_reshape_edge))

    # =========================================================================
    # 4. INTER-MODULE ARROWS & CLEAN NON-OVERLAPPING DATA FLOW LABELS
    # =========================================================================
    # 4.1 Managed System -> Monitor (Telemetry; badge cleanly in [79.0, 83.0] corridor at y=81.0)
    ax.annotate("", xy=(12.4, 71.9), xytext=(12.4, 83.0), arrowprops=dict(arrowstyle="->", lw=1.8, color=c_mon_edge))
    ax.text(
        12.4, 80.9, r"Onboard Telemetry (State $s$)",
        fontsize=8.1, fontweight="bold", color=c_mon_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor=c_mon_edge, lw=0.8),
        zorder=4,
    )

    # 4.2 Monitor -> Analyze
    ax.annotate("", xy=(12.4, 51.9), xytext=(12.4, 57.8), arrowprops=dict(arrowstyle="->", lw=1.8, color=c_mon_edge))
    ax.text(
        12.4, 54.85, r"State $s$",
        fontsize=8.0, fontweight="bold", color=c_mon_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.18", facecolor="white", edgecolor="none"),
        zorder=4,
    )

    # 4.3 Analyze -> Plan (Adaptation Trigger horizontal along y=37.0; pill cleanly RIGHT of x=34.1)
    ax.annotate("", xy=(47.8, 37.0), xytext=(20.7, 37.0), arrowprops=dict(arrowstyle="->", lw=1.8, color=c_ana_edge, zorder=2))
    ax.text(
        41.1, 40.5, "Adaptation Trigger\n(Violation Detected)",
        fontsize=7.8, fontweight="bold", color=c_ana_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor=c_ana_edge, lw=0.7),
        zorder=4,
    )

    # 4.4 Knowledge Base Interactions (labels placed cleanly ABOVE arrow shafts in 4.7/5.0-unit gaps)
    ax.annotate("", xy=(25.4, 49.4), xytext=(20.7, 49.4), arrowprops=dict(arrowstyle="<->", lw=1.4, color=c_kb_edge, ls=":"))
    ax.text(
        23.05, 53.6, "Surrogate\nScores",
        fontsize=7.4, fontweight="bold", color=c_kb_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none"),
        zorder=4,
    )

    ax.annotate("", xy=(47.8, 62.5), xytext=(42.8, 62.5), arrowprops=dict(arrowstyle="<->", lw=1.4, color=c_kb_edge, ls=":"))
    ax.text(
        45.3, 66.8, "Weights &\nSurrogates",
        fontsize=7.3, fontweight="bold", color=c_kb_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.15", facecolor="white", edgecolor="none"),
        zorder=4,
    )

    # 4.5 Plan -> Executor Corridor (9.3-unit gap between x=77.7 and x=87.0)
    # Fast Path straight out of Stage 2 midpoint y=51.9
    ax.annotate("", xy=(87.0, 51.9), xytext=(76.25, 51.9), arrowprops=dict(arrowstyle="->", lw=1.8, color=c_ana_edge))
    ax.text(
        82.35, 56.2,
        "Fast Path\n" r"($\mathcal{O}(K)$, $\mathcal{O}(1)$ in $|\mathcal{A}|$)",
        fontsize=7.5, fontweight="bold", color=c_ana_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor=c_ana_edge, lw=0.7),
        zorder=4,
    )

    # Refined Path straight out of Stage 3 midpoint y=38.7
    ax.annotate("", xy=(87.0, 38.7), xytext=(76.25, 38.7), arrowprops=dict(arrowstyle="->", lw=1.8, color=c_ref_edge))
    ax.text(
        82.35, 42.5,
        r"Refined $a^*$" "\n(Defensive)",
        fontsize=7.6, fontweight="bold", color=c_ref_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor=c_ref_edge, lw=0.7),
        zorder=4,
    )

    # 4.6 Executor -> Managed System (routed cleanly at y=80.9 between containers)
    ax.add_artist(patches.ConnectionPatch(xyA=(91.45, 80.9), xyB=(91.45, 67.2), coordsA="data", coordsB="data", arrowstyle="-", lw=1.8, color=c_exec_edge))
    ax.add_artist(patches.ConnectionPatch(xyA=(54.0, 80.9), xyB=(91.45, 80.9), coordsA="data", coordsB="data", arrowstyle="-", lw=1.8, color=c_exec_edge))
    ax.annotate("", xy=(54.0, 83.0), xytext=(54.0, 80.9), arrowprops=dict(arrowstyle="->", lw=1.8, color=c_exec_edge))
    ax.text(
        73.5, 80.9, r"Actuation Control Commands ($\mathcal{CF}$)",
        fontsize=8.1, fontweight="bold", color=c_exec_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor=c_exec_edge, lw=0.8),
        zorder=4,
    )

    # 4.7 Offline Policy Deployment -> Knowledge Base (routed cleanly at y=28.6 between containers)
    ax.add_artist(patches.ConnectionPatch(xyA=(84.5, 28.6), xyB=(84.5, 20.8), coordsA="data", coordsB="data", arrowstyle="-", lw=1.6, color=c_offline_edge, ls="--"))
    ax.add_artist(patches.ConnectionPatch(xyA=(34.1, 28.6), xyB=(84.5, 28.6), coordsA="data", coordsB="data", arrowstyle="-", lw=1.6, color=c_offline_edge, ls="--"))

    # Clean bridge where vertical KB deployment crosses Analyze->Plan horizontal line at (34.1, 37.0)
    ax.add_patch(patches.Circle((34.1, 37.0), 0.9, facecolor=c_mapek_fill, edgecolor="none", zorder=2))
    ax.plot([33.1, 35.1], [37.0, 37.0], color=c_ana_edge, lw=1.8, zorder=3)

    ax.annotate("", xy=(34.1, 46.8), xytext=(34.1, 28.6), arrowprops=dict(arrowstyle="->", lw=1.6, color=c_offline_edge, ls="--"), zorder=1)
    ax.text(
        59.5, 28.6, r"Deploy Converged Policy $Q_{\mathrm{MU}}(s, a)$",
        fontsize=8.1, fontweight="bold", color=c_offline_edge, ha="center", va="center",
        bbox=dict(boxstyle="round,pad=0.24", facecolor="white", edgecolor=c_offline_edge, lw=0.8),
        zorder=4,
    )

    # Save outputs
    output_dir = Path(r"e:/projects/thesis/figures")
    output_dir.mkdir(parents=True, exist_ok=True)
    png_path = output_dir / "fig_system_architecture.png"
    pdf_path = output_dir / "fig_system_architecture.pdf"

    plt.savefig(png_path, dpi=300, bbox_inches="tight")
    plt.savefig(pdf_path, bbox_inches="tight")
    plt.close()
    print(f"Successfully generated architecture diagram:\n  - {png_path}\n  - {pdf_path}")


if __name__ == "__main__":
    generate_system_architecture_diagram()
