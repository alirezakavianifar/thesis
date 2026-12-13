"""
Generate Online Decision Hierarchy Flowchart for RS-DRL+
=========================================================
Creates a publication-quality, domain-general flowchart illustrating the
3-stage runtime decision hierarchy, asymptotic complexities, fast-path gating,
anytime budget guard (T_max, a_best), and 1-hop importance-ranked refinement.
"""

from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Polygon


def draw_flowchart() -> None:
    """Draw and export fig_decision_hierarchy_flowchart.{png,pdf}."""
    fig, ax = plt.subplots(figsize=(9.6, 7.0), dpi=300)
    ax.set_xlim(0, 112)
    ax.set_ylim(0, 88)
    ax.axis("off")

    c_blue_box = "#EBF5FB"
    c_blue_edge = "#2980B9"
    c_green_box = "#E8F8F5"
    c_green_edge = "#27AE60"
    c_amber_box = "#FEF9E7"
    c_amber_edge = "#E67E22"
    c_diamond = "#F8F9F9"
    c_diamond_edge = "#34495E"
    c_purple_box = "#F5EEF8"
    c_purple_edge = "#8E44AD"

    def draw_box(
        x: float,
        y: float,
        w: float,
        h: float,
        title: str,
        subtitle: str,
        badge: str,
        fc: str,
        ec: str,
        title_size: float = 10.6,
        sub_size: float = 9.0,
        title_dy: float | None = None,
        sub_dy: float | None = None,
    ) -> None:
        rect = FancyBboxPatch(
            (x - w / 2, y - h / 2),
            w,
            h,
            boxstyle="round,pad=0.3,rounding_size=0.8",
            linewidth=1.6,
            edgecolor=ec,
            facecolor=fc,
        )
        ax.add_patch(rect)
        if badge:
            ax.text(
                x + w / 2 - 1.0,
                y + h / 2 - 1.25,
                badge,
                fontsize=8.4,
                fontweight="bold",
                ha="right",
                va="center",
                color="#7B241C",
                bbox=dict(boxstyle="round,pad=0.22", facecolor="#FADBD8", edgecolor="#E74C3C", lw=0.7),
            )

        t_dy = title_dy if title_dy is not None else (0.7 if badge else (2.0 if "\n" in subtitle else 1.3))
        s_dy = sub_dy if sub_dy is not None else (-2.1 if badge else (-1.3 if "\n" in subtitle else -1.5))

        ax.text(x, y + t_dy, title, fontsize=title_size, fontweight="bold", ha="center", va="center", color="#1A252F")
        if subtitle:
            ax.text(
                x,
                y + s_dy,
                subtitle,
                fontsize=sub_size,
                ha="center",
                va="center",
                color="#4A235A" if fc == c_purple_box else "#2C3E50",
                linespacing=1.22,
            )

    def draw_diamond(
        x: float,
        y: float,
        w: float,
        h: float,
        text_l1: str,
        text_l2: str,
        fc: str,
        ec: str,
        l1_size: float = 9.6,
        l2_size: float = 8.4,
        l1_dy: float = 1.5,
        l2_dy: float = -1.4,
    ) -> None:
        diamond_pts = [[x, y + h / 2], [x + w / 2, y], [x, y - h / 2], [x - w / 2, y]]
        poly = Polygon(diamond_pts, linewidth=1.6, edgecolor=ec, facecolor=fc)
        ax.add_patch(poly)
        ax.text(x, y + l1_dy, text_l1, fontsize=l1_size, fontweight="bold", ha="center", va="center", color="#1A252F")
        ax.text(x, y + l2_dy, text_l2, fontsize=l2_size, ha="center", va="center", color="#2C3E50", linespacing=1.2)

    # 1. State Telemetry Input
    draw_box(
        44,
        81,
        74,
        7.2,
        r"Runtime State Telemetry: $s = (cf, of)$",
        r"Analyze triggers Planner when $\min_k M_k(s) < \tau$",
        "",
        c_blue_box,
        c_blue_edge,
        title_size=11.0,
        sub_size=9.4,
        title_dy=1.2,
        sub_dy=-1.5,
    )

    # 2. Stage 1: Nominal Policy Selection (SG-OS)
    draw_box(
        44,
        69,
        74,
        8.5,
        r"Stage 1: Nominal Policy Selection (SG-OS)",
        r"Single forward pass: $a_0 = \arg\max_{a \in \mathcal{A}} Q_{\mathrm{MU}}(s, a)$",
        r"$\mathcal{O}(1)$ in $|\mathcal{A}|, K$",
        c_purple_box,
        c_purple_edge,
        title_size=10.6,
        sub_size=9.4,
        title_dy=0.7,
        sub_dy=-1.9,
    )

    # 3. Stage 2: Margin & Risk Gate Diamond
    draw_diamond(
        44,
        55,
        60,
        11.0,
        "Stage 2: Margin & Risk Gate",
        r"Evaluate $\{M_k(s, a_0)\}_{k=0}^{K-1}$:" + "\n"
        + r"$\Delta_{\min}(s, a_0) \geq 0 \;\wedge\; \mathcal{E}(of) \leq \epsilon_{\mathrm{threshold}}$ ?",
        c_diamond,
        c_diamond_edge,
        l1_size=9.4,
        l2_size=8.2,
        l1_dy=1.6,
        l2_dy=-1.4,
    )

    # Fast-Path (Right Branch from Stage 2)
    draw_box(
        92.5,
        40.8,
        30,
        11.4,
        "Fast-Path Execution",
        "Direct acceptance: $a^* = a_0$\n(Stage 1 + Stage 2)",
        r"$\mathcal{O}(K)$ total",
        c_green_box,
        c_green_edge,
        title_size=10.2,
        sub_size=8.8,
        title_dy=0.7,
        sub_dy=-2.1,
    )

    # 4. Stage 3: Policy-Guided Anytime Local Refinement (PG-ALR)
    draw_box(
        35.5,
        40.8,
        58,
        11.8,
        "Stage 3: Policy-Guided Anytime Local Refinement (PG-ALR)",
        r"Evaluates $\leq 2m+1$ importance-ranked neighbors $\mathcal{N}(a_0)$ across $K$ models"
        + "\n"
        + r"Tracks $a_{\mathrm{best}}$ over $\mathcal{N}_t$; early stop if elapsed time $\geq T_{\max}$",
        r"$\mathcal{O}(m \cdot K)$ total",
        c_amber_box,
        c_amber_edge,
        title_size=9.6,
        sub_size=8.4,
        title_dy=0.65,
        sub_dy=-2.3,
    )

    # 5. Stage 3 Predicted Satisfaction Check Diamond
    draw_diamond(
        35.5,
        26.5,
        52,
        10.2,
        "Predicted Satisfaction Check",
        r"Any $a \in \mathcal{N}_t$ with" + "\n" + r"$\min_k (M_k(s, a) - \tau_k) \geq 0$ ?",
        c_diamond,
        c_diamond_edge,
        l1_size=9.4,
        l2_size=8.2,
        l1_dy=1.4,
        l2_dy=-1.4,
    )

    # Branch A: Optimal Action (Left)
    draw_box(
        19.0,
        15.0,
        30.0,
        8.8,
        "Select Optimal Action",
        r"$a^* = \arg\max_{a \in \mathcal{N}_{\mathrm{sat}}(s, a_0)} \mathcal{J}_{\mathrm{gate}}(s, a)$"
        + "\n"
        + r"(Margin-first if $\mathcal{E}(of) > \epsilon_{\mathrm{threshold}} \wedge a_0 \in \mathcal{N}_{\mathrm{sat}}$)",
        "",
        c_green_box,
        c_green_edge,
        title_size=9.6,
        sub_size=7.6,
        title_dy=2.65,
        sub_dy=-1.35,
    )

    # Branch B: Margin-Maximizing Fallback (Right)
    draw_box(
        53.0,
        15.0,
        30.0,
        8.8,
        "Margin-Maximizing Fallback",
        "Maximize cumulative margin:\n"
        + r"$a^* = \arg\max_{a \in \mathcal{N}_t} \;\; \sum_{k=0}^{K-1} (M_k(s, a) - \tau_k)$",
        "",
        c_blue_box,
        c_blue_edge,
        title_size=9.6,
        sub_size=8.0,
        title_dy=2.65,
        sub_dy=-1.35,
    )

    # 6. Final Execution Box (Bottom)
    draw_box(
        55.5,
        5.3,
        101,
        6.8,
        r"Executor: Dispatch Verified Action $a^*$ to Managed System",
        "Applies updated controllable parameters within the adaptation cycle deadline",
        "Anytime Bounded",
        c_green_box,
        c_green_edge,
        title_size=10.8,
        sub_size=9.2,
        title_dy=0.75,
        sub_dy=-1.65,
    )

    # Arrows & Connectors
    arr = dict(arrowstyle="->", lw=1.7, color="#2C3E50")
    arr_green = dict(arrowstyle="->", lw=1.8, color="#27AE60")
    arr_red = dict(arrowstyle="->", lw=1.8, color="#C0392B")

    ax.annotate("", xy=(44, 73.5), xytext=(44, 77.1), arrowprops=arr)
    ax.annotate("", xy=(44, 60.8), xytext=(44, 64.5), arrowprops=arr)

    # Stage 2 -> Fast Path (YES)
    ax.plot([74, 92.5, 92.5], [55, 55, 47.0], color="#27AE60", lw=1.8)
    ax.annotate("", xy=(92.5, 46.7), xytext=(92.5, 47.3), arrowprops=arr_green)
    ax.text(83.2, 56.5, "YES (Nominal Safe)", fontsize=9.2, fontweight="bold", color="#1E8449", ha="center")

    # Stage 2 -> Stage 3 (NO)
    ax.plot([14, 3.0, 3.0, 35.5], [55, 55, 49.0, 49.0], color="#C0392B", lw=1.8)
    ax.annotate("", xy=(35.5, 46.9), xytext=(35.5, 49.0), arrowprops=arr_red)
    ax.text(10.0, 56.5, "NO (Risk / Margin Alert)", fontsize=9.0, fontweight="bold", color="#922B21", ha="center")

    # Fast Path -> Executor
    ax.plot([92.5, 92.5, 88, 88], [34.8, 12.0, 12.0, 9.4], color="#27AE60", lw=1.8)
    ax.annotate("", xy=(88, 9.1), xytext=(88, 11.4), arrowprops=arr_green)

    # Stage 3 -> Satisfaction Check
    ax.annotate("", xy=(35.5, 31.8), xytext=(35.5, 34.7), arrowprops=arr)

    # Satisfaction -> Select Optimal Action (YES)
    ax.plot([9.5, 2.5, 2.5, 19.0], [26.5, 26.5, 21.0, 21.0], color="#27AE60", lw=1.8)
    ax.annotate("", xy=(19.0, 19.6), xytext=(19.0, 21.0), arrowprops=arr_green)
    ax.text(6.0, 27.7, "YES", fontsize=9.4, fontweight="bold", color="#1E8449", ha="center")

    # Satisfaction -> Fallback (NO)
    ax.plot([61.5, 70.0, 70.0, 53.0], [26.5, 26.5, 21.0, 21.0], color="#C0392B", lw=1.8)
    ax.annotate("", xy=(53.0, 19.6), xytext=(53.0, 21.0), arrowprops=arr_red)
    ax.text(65.5, 27.7, "NO", fontsize=9.4, fontweight="bold", color="#922B21", ha="center")

    # Branch A -> Executor
    ax.plot([19.0, 19.0], [10.4, 9.4], color="#27AE60", lw=1.8)
    ax.annotate("", xy=(19.0, 9.1), xytext=(19.0, 10.4), arrowprops=arr_green)

    # Branch B -> Executor
    ax.plot([53.0, 53.0], [10.4, 9.4], color="#2C3E50", lw=1.7)
    ax.annotate("", xy=(53.0, 9.1), xytext=(53.0, 10.4), arrowprops=arr)

    output_dir = Path(r"e:/projects/thesis/figures")
    png_path = output_dir / "fig_decision_hierarchy_flowchart.png"
    pdf_path = output_dir / "fig_decision_hierarchy_flowchart.pdf"

    plt.tight_layout()
    plt.savefig(png_path, dpi=300, bbox_inches="tight")
    plt.savefig(pdf_path, bbox_inches="tight")
    plt.close()
    print(f"Flowchart successfully generated and saved to {png_path} and {pdf_path}!")


if __name__ == "__main__":
    draw_flowchart()
