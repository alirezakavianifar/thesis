from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns


def create_failure_selection(output_path: str = "e:/projects/thesis/figures/fig_failure_selection_mechanism.png"):
    """
    Plots the guided failure reshaping probability surface vs. uniform Bernoulli baseline
    and linear utility-scaled optimistic target r_opt in [0.30, 0.70], synced with IST.
    """
    plt.style.use('seaborn-v0_8-whitegrid' if 'seaborn-v0_8-whitegrid' in plt.style.available else 'default')
    plt.rcParams.update({
        'font.size': 12,
        'axes.labelsize': 14,
        'axes.titlesize': 14,
        'xtick.labelsize': 12,
        'ytick.labelsize': 12,
        'legend.fontsize': 11,
        'figure.titlesize': 16,
        'font.family': 'sans-serif',
    })

    # Failing transitions strictly satisfy 0 <= n_sat <= K - 1 = 11
    n_sat_vals = np.arange(0, 12)
    deficits = [0.002, 0.01, 0.05, 0.15, 0.35]
    alpha = 2.0
    sigma_delta = 0.05
    rho_base = 0.65
    fixed_utility = 1.0
    colors = sns.color_palette("viridis", len(deficits))

    def _draw_panel_a(ax):
        for idx, delta in enumerate(deficits):
            n_sat_frac = n_sat_vals / 12.0
            recov = (n_sat_frac ** alpha) * np.exp(-delta / sigma_delta)
            p_reshape = np.clip(rho_base * recov * fixed_utility, 0.0, rho_base)
            ax.plot(
                n_sat_vals,
                p_reshape,
                marker="o",
                linewidth=2.2,
                markersize=5.2,
                color=colors[idx],
                label=rf"Mean Deficit $\bar{{\Delta}}_{{\mathrm{{def}}}} = {delta}$",
            )
        ax.axhline(
            y=0.30,
            color="#D55E00",
            linestyle="--",
            linewidth=2.2,
            label=r"RS-DRL ($\rho = 0.30$)",
        )
        ax.axhline(
            y=rho_base,
            color="#0072B2",
            linestyle=":",
            linewidth=1.9,
            label=r"Ceiling $\rho_{\mathrm{base}} = 0.65$",
        )
        ax.set_xlabel(r"Satisfied Constraints $n_{\mathrm{sat}}$ (out of 12, failing $< 12$)", fontsize=10.5, fontweight="bold")
        ax.set_ylabel(r"Failure Reshaping Probability $P_{\mathrm{reshape}}(s, a)$", fontsize=10.5, fontweight="bold")
        ax.set_xlim(-0.35, 11.45)
        ax.set_ylim(-0.02, 0.84)
        ax.set_xticks([0, 2, 4, 6, 8, 10, 11])
        ax.tick_params(axis="both", labelsize=9.2)
        ax.legend(loc="upper left", frameon=True, framealpha=0.94, fontsize=8.0)
        ax.annotate(
            "Unrecoverable Failures\n(Strictly Filtered: $P_{\\mathrm{reshape}} \\to 0$)",
            xy=(2.0, 0.014),
            xytext=(0.15, 0.19),
            arrowprops=dict(arrowstyle="->", color="#922B21", lw=1.4),
            fontsize=8.6,
            fontweight="bold",
            color="#922B21",
        )
        ax.annotate(
            "Recoverable Near-Misses\n(Approach ceiling $\\rho_{\\mathrm{base}} = 0.65$)",
            xy=(10.9, 0.528),
            xytext=(5.7, 0.70),
            arrowprops=dict(arrowstyle="->", color="#005282", lw=1.4),
            fontsize=8.6,
            fontweight="bold",
            color="#005282",
        )

    def _draw_panel_b(ax):
        u_vals = np.linspace(0.0, 1.0, 100)
        r_dyn = 0.30 + 0.40 * u_vals
        ax.plot(
            u_vals,
            r_dyn,
            color="#009E73",
            linewidth=2.8,
            label=r"MU-RS-DRL Adaptive Target $\tilde{r}_{\mathrm{opt}}$",
        )
        ax.axhline(
            y=1.0,
            color="#D55E00",
            linestyle="--",
            linewidth=2.3,
            label=r"RS-DRL (Fixed $r_{\mathrm{opt}} = 1.0$)",
        )
        ax.set_xlabel(r"Action Utility Incentive $\mathcal{U}_{\mathrm{inc}}(a)$", fontsize=10.5, fontweight="bold")
        ax.set_ylabel(r"Optimistic Target Reward $\tilde{r}_{\mathrm{opt}}$", fontsize=10.5, fontweight="bold")
        ax.set_xlim(-0.04, 1.04)
        ax.set_ylim(0.0, 1.12)
        ax.set_yticks([0.0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.tick_params(axis="both", labelsize=9.2)
        ax.legend(
            loc="upper left",
            bbox_to_anchor=(0.02, 0.88),
            frameon=True,
            framealpha=0.94,
            fontsize=8.4,
        )
        ax.text(
            0.52,
            0.22,
            r"$\tilde{r}_{\mathrm{opt}} \in [0.30, 0.70] < 1.0$" + "\n(Strictly below compliant reward)",
            ha="center",
            va="center",
            fontsize=8.4,
            fontweight="bold",
            color="#006B4E",
            bbox=dict(boxstyle="round,pad=0.25", fc="white", ec="#009E73", lw=0.7, alpha=0.90),
        )

    fig, axes = plt.subplots(1, 2, figsize=(12.4, 4.6), dpi=300)
    _draw_panel_a(axes[0])
    _draw_panel_b(axes[1])
    plt.tight_layout()

    out_png = Path(output_path)
    out_pdf = out_png.with_suffix(".pdf")
    plt.savefig(out_png, dpi=300, bbox_inches="tight")
    plt.savefig(out_pdf, bbox_inches="tight")
    plt.close()
    print(f"Saved failure selection mechanism plot to {out_png} and {out_pdf}")


if __name__ == "__main__":
    create_failure_selection()
