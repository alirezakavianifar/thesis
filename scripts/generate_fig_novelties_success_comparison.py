"""Generate Figure 5-9 (fig_novelties_success_comparison.{pdf,png}) strictly aligned
with Tables 5-5 (tab:dartsim_novelty_ablation) and 5-6 (tab:dartsim_master_comparison)
in chapters/chapter5.tex.
"""

from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

OUT_DIR = Path(__file__).resolve().parent.parent / "figures"
OUT_PDF = OUT_DIR / "fig_novelties_success_comparison.pdf"
OUT_PNG = OUT_DIR / "fig_novelties_success_comparison.png"

# Exact data from Tables 5-5 & 5-6 (chapters/chapter5.tex lines 535-564)
methods = [
    "RS-DRL+\n(Full)",
    "MU-RS-DRL\n(SG-OS)",
    "CM-RS-DRL\n(SG-OS+Buf.)",
    "CPQ\n(Safe RL)",
    "COptiDICE\n(Safe RL)",
    "Shielded\nRS-DRL",
    "RS-DRL\n(ρ = 0.30)",
    "Baseline DQN\n(ρ = 0.00)",
    "XDA-II\n(SHAP / PFI)",
]

# Predicted Satisfaction (%) — mean over 3 seeds (42, 43, 44) where reported
predicted_mean = np.array([74.0, 70.0, 70.5, 71.0, 66.0, 76.0, 68.5, 71.0, 70.0])
predicted_sd = np.array([0.5, 0.5, 0.5, 0.5, 1.6, 0.0, 0.6, 0.8, 0.0])

# DARTSim Flight Success (%) on v3 (N = 200, seed 42)
flight_v3 = np.array([70.5, 70.0, 67.5, 69.5, 69.5, 65.0, 67.5, 66.0, 50.0])

# Prior literature reference on easy v1 (Table 5-6, col. "مرجع پیشین v1*", N=200)
REF_V1_VAL = 87.0
REF_V1_LABEL = "Ref. XDA (PDP) on $v_1^*$ (87.0%, $N=200$)"


def main() -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "axes.edgecolor": "#888888",
        "axes.linewidth": 0.9,
        "savefig.dpi": 300,
    })

    x = np.arange(len(methods))
    width = 0.37

    fig, ax = plt.subplots(figsize=(11.6, 5.2))

    # Horizontal grid behind bars
    ax.yaxis.grid(True, linestyle="--", linewidth=0.5, color="#cccccc", zorder=0)
    ax.xaxis.grid(True, linestyle="-", linewidth=0.6, color="#dddddd", zorder=0)
    ax.set_axisbelow(True)

    # Prior literature reference line
    ax.axhline(
        REF_V1_VAL,
        color="#8c8c8c",
        linestyle="--",
        linewidth=1.5,
        label=REF_V1_LABEL,
        zorder=2,
    )

    # Bars
    bars_pred = ax.bar(
        x - width / 2,
        predicted_mean,
        width,
        yerr=np.where(predicted_sd > 0, predicted_sd, np.nan),
        capsize=2.5,
        error_kw={"elinewidth": 0.9, "ecolor": "#1f2d3d"},
        color="#3b6998",
        edgecolor="#1a1a1a",
        linewidth=0.8,
        label="Predicted Satisfaction on $v_3$ (%, mean $\\pm$ SD, 3 seeds)",
        zorder=3,
    )
    bars_flight = ax.bar(
        x + width / 2,
        flight_v3,
        width,
        color="#e6a117",
        edgecolor="#1a1a1a",
        linewidth=0.8,
        label="DARTSim Flight Success on $v_3$ (%, $N=200$)",
        zorder=3,
    )

    # Value labels above bars (offset above error bars for predicted)
    for idx, bar in enumerate(bars_pred):
        h = bar.get_height()
        offset = max(predicted_sd[idx], 0.0) + 1.0
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + offset,
            f"{h:.1f}%",
            ha="center",
            va="bottom",
            fontsize=7.3,
            fontweight="bold",
            color="#111111",
        )

    for bar in bars_flight:
        h = bar.get_height()
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            h + 1.0,
            f"{h:.1f}%",
            ha="center",
            va="bottom",
            fontsize=7.3,
            fontweight="bold",
            color="#8b0000",
        )

    ax.set_ylabel("Success / Satisfaction Rate (%)", fontsize=10.5, fontweight="bold")
    ax.set_ylim(0, 103)
    ax.set_yticks(np.arange(0, 101, 20))
    ax.set_xticks(x)
    ax.set_xticklabels(methods, fontsize=8.1, fontweight="bold")
    ax.set_xlim(-0.6, len(methods) - 0.4)

    ax.legend(
        loc="upper center",
        bbox_to_anchor=(0.5, 1.15),
        ncol=2,
        frameon=True,
        edgecolor="#cccccc",
        facecolor="#ffffff",
        fontsize=8.6,
    )

    fig.tight_layout()
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT_PDF, bbox_inches="tight")
    fig.savefig(OUT_PNG, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved: {OUT_PDF}")
    print(f"Saved: {OUT_PNG}")


if __name__ == "__main__":
    main()
