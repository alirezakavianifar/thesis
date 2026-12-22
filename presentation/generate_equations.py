# -*- coding: utf-8 -*-
"""Compile dissertation LaTeX equations into 600-DPI transparent PNGs via XeLaTeX."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path
from PIL import Image
import numpy as np

OUT_DIR = Path(__file__).resolve().parent / "assets" / "equations"
TMP_DIR = Path(__file__).resolve().parent / "assets" / "_eq_tmp"

# (filename, latex_body, ink_rgb_tuple)
INK_DARK = (26, 36, 33)       # #1A2421
INK_EMERALD = (7, 59, 38)     # #073B26

EQUATIONS: list[tuple[str, str, tuple[int, int, int]]] = [
    (
        "eq_action_space.png",
        r"\mathcal{A} = \{a_1, a_2, \ldots, a_n\},\quad n \le 4096 \qquad;\qquad \mathcal{S} = \mathcal{CF} \times \mathcal{OF}",
        INK_DARK,
    ),
    (
        "eq_mdp_obj.png",
        r"\pi^* = \arg\max_{\pi} \; \mathbb{E}\!\left[\sum_{t=0}^{\infty} \gamma^t R(s_t, a_t)\right], \qquad \gamma \in [0, 1)",
        INK_EMERALD,
    ),
    (
        "eq_bellman.png",
        r"Q^*(s, a) = \mathbb{E}\!\left[\, R(s, a) + \gamma \max_{a' \in \mathcal{A}} Q^*(s', a') \;\middle|\; s, a \,\right]",
        INK_DARK,
    ),
    (
        "eq_rsdrl_mult.png",
        r"r(s, a) = r_{\text{env}}(s, a) \times r_{\text{smc}}(s, a)",
        INK_EMERALD,
    ),
    (
        "eq_bernoulli_shaping.png",
        r"\tilde{r}_t = \begin{cases} 1.0 & \text{with prob. } \rho \quad (\text{if } r_t = 0) \\ r_t & \text{with prob. } 1 - \rho \end{cases}",
        INK_DARK,
    ),
    (
        "eq_bellman_target.png",
        r"y_t = \tilde{r}_t + \gamma \max_{a' \in \mathcal{A}} Q(s_{t+1}, a'; \theta')",
        INK_DARK,
    ),
    (
        "eq_pctl_smc.png",
        r"\psi_{\text{safe}, j} = P_{\ge p_{\min, j}}\!\left[\Box_{\le T}\big(C_j(s) \le \tau_j\big)\right], \qquad r_{\text{smc}}(s,a) = \prod_{j=1}^{K} \mathbb{I}_{\text{SMC}}(\psi_{\text{safe}, j}; s, a)",
        INK_DARK,
    ),
    (
        "eq_chernoff.png",
        r"N_{\text{sim}} \ge \frac{\ln(2/\alpha)}{2\,\delta^2}",
        INK_EMERALD,
    ),
    (
        "eq_td_loss.png",
        r"\mathcal{L}(\theta) = \mathbb{E}_{(s,a,\tilde{r},s',d)\sim\mathcal{D}}\!\left[\Big(\tilde{r} + (1 - d)\gamma \max_{a' \in \mathcal{A}} Q(s', a'; \theta^-) - Q(s, a; \theta)\Big)^2\right]",
        INK_DARK,
    ),
    (
        "eq_mu_margin.png",
        r"\mathcal{M}(s, a) = \left(\frac{n_{\text{sat}}}{K}\right)^{\!\alpha} \exp\!\left(-\frac{\bar{\Delta}_{\text{def}}(s, a)}{\sigma_\Delta}\right)",
        INK_EMERALD,
    ),
    (
        "eq_mu_util.png",
        r"\mathcal{U}_{\text{inc}}(a) = \left(\frac{u(a)}{u^{\max}}\right)^{\!\beta}",
        INK_DARK,
    ),
    (
        "eq_mu_prob.png",
        r"P_{\text{reshape}}(s, a) = \rho_{\text{base}} \cdot \mathcal{M}(s, a) \cdot \big[(1 - \gamma_u) + \gamma_u\,\mathcal{U}_{\text{inc}}(a)\big]",
        INK_DARK,
    ),
    (
        "eq_mu_ropt.png",
        r"\tilde{r}_{\text{opt}}(s, a) = r_{\text{base}}^{\text{MU}} + \mu \cdot \mathcal{U}_{\text{inc}}(a)",
        INK_EMERALD,
    ),
    (
        "eq_cm_buffer.png",
        r"\begin{aligned} \bar{\mathcal{B}}(s, a) &= \frac{1}{K}\sum_{k=0}^{K-1}\frac{\max\big(0,\, M_k(s,a) - \tau_k\big)}{1 - \tau_k} \in [0, 1] \\[4pt] \tilde{r}_{\text{CM}}(s, a) &= r_{\text{base}}^{\text{CM}} + \lambda_{\text{margin}}\bar{\mathcal{B}}(s, a) + \lambda_{\text{util}}\mathcal{U}_{\text{inc}}(a) \end{aligned}",
        INK_DARK,
    ),
    (
        "eq_margin_gate.png",
        r"\Delta_{\min}(s, a_0) = \min_{k}\big(M_k(s, a_0) - \tau_k\big), \qquad \mathcal{E}(of) = \sum_{j=1}^{|\mathcal{OF}|} w_j \cdot \widetilde{of}_j",
        INK_DARK,
    ),
    (
        "eq_shap_importance.png",
        r"\mathcal{I}_{\text{XAI}}(j) = \frac{1}{K}\sum_{k=0}^{K-1} \mathbb{E}_{(s,a)\sim\mathcal{D}}\big[\,|\phi_j(M_k, (s, a))|\,\big]",
        INK_DARK,
    ),
    (
        "eq_prop1_bound.png",
        r"|\mathcal{N}(a_0)| \le 2m + 1 \;\;\Longrightarrow\;\; N_{\text{eval}} \le (2m + 1)\cdot K = \mathcal{O}(m \cdot K)",
        INK_EMERALD,
    ),
    (
        "eq_alr_selection.png",
        r"a^* = \begin{cases} \displaystyle\arg\max_{a \in \mathcal{N}_{\text{sat}}(s, a_0)} \mathcal{J}_{\text{gate}}(s, a), & \mathcal{N}_{\text{sat}}(s, a_0) \neq \emptyset \\[8pt] \displaystyle\arg\max_{a \in \mathcal{N}(a_0)} \sum_{k=0}^{K-1}\big(M_k(s, a) - \tau_k\big), & \text{otherwise} \end{cases}",
        INK_DARK,
    ),
    (
        "eq_prop2_main.png",
        r"\mathbb{I}_{\text{sat}}(s, a^*) \ge \mathbb{I}_{\text{sat}}(s, a_0) \qquad;\qquad \sup_{s, a, k}\big|M_k(s, a) - M^*_k(s, a)\big| \le \epsilon_{\max}",
        INK_EMERALD,
    ),
    (
        "eq_proof_steps.png",
        r"\begin{aligned} \Delta^*_{\min}(s, a^*) &\ge \Delta_{\min}(s, a^*) - \epsilon_{\max} \ge -\epsilon_{\max} \\[4pt] \Delta_{\min}(s, a_0) < -2\epsilon_{\max} &\implies \Delta^*_{\min}(s, a_0) < -\epsilon_{\max} \le \Delta^*_{\min}(s, a^*) \\[4pt] \mathcal{N}_{\text{sat}} = \emptyset &\implies \bar{\Delta}^*(s, a^*) \ge \bar{\Delta}^*(s, a_0) - 2\epsilon_{\max} \end{aligned}",
        INK_DARK,
    ),
    (
        "eq_subsumption.png",
        r"\lim_{\substack{\mathcal{M}\to 1,\;\mathcal{U}_{\text{inc}}\to 1 \\ \mathcal{E}(of) \le \epsilon_{\text{threshold}}}} \mathrm{RS\text{-}DRL}^+ \;=\; \mathrm{RS\text{-}DRL}",
        INK_EMERALD,
    ),
]


def build_tex_doc() -> str:
    pages = []
    for _, latex, _ in EQUATIONS:
        pages.append(
            "\\null\\vfill\n"
            "\\begin{center}\n"
            f"$\\displaystyle {latex}$\n"
            "\\end{center}\n"
            "\\vfill\\newpage\n"
        )
    return (
        "\\documentclass[12pt]{article}\n"
        "\\usepackage[paperwidth=14in,paperheight=4in,margin=0.2in]{geometry}\n"
        "\\usepackage{amsmath,amssymb,amsthm,mathtools}\n"
        "\\pagestyle{empty}\n"
        "\\setlength{\\parindent}{0pt}\n"
        "\\begin{document}\n"
        + "".join(pages)
        + "\\end{document}\n"
    )


def white_to_alpha_and_crop(png_path: Path, out_path: Path, ink_rgb: tuple[int, int, int], pad: int = 18) -> tuple[int, int]:
    im = Image.open(png_path).convert("L")
    arr = np.array(im, dtype=np.uint8)
    # Alpha is inverse of luminance (pure white -> 0, black ink -> 255)
    alpha = 255 - arr
    # Threshold out faint JPEG/AA noise below 6
    alpha[alpha < 6] = 0
    ys, xs = np.where(alpha > 0)
    if len(xs) == 0:
        raise RuntimeError(f"Empty equation render for {out_path.name}")
    x0 = max(0, int(xs.min()) - pad)
    x1 = min(arr.shape[1], int(xs.max()) + pad + 1)
    y0 = max(0, int(ys.min()) - pad)
    y1 = min(arr.shape[0], int(ys.max()) + pad + 1)

    a_crop = alpha[y0:y1, x0:x1]
    h, w = a_crop.shape
    rgba = np.zeros((h, w, 4), dtype=np.uint8)
    rgba[..., 0] = ink_rgb[0]
    rgba[..., 1] = ink_rgb[1]
    rgba[..., 2] = ink_rgb[2]
    rgba[..., 3] = a_crop
    Image.fromarray(rgba, mode="RGBA").save(out_path, optimize=True)
    return w, h


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    if TMP_DIR.exists():
        shutil.rmtree(TMP_DIR)
    TMP_DIR.mkdir(parents=True, exist_ok=True)

    tex_path = TMP_DIR / "equations.tex"
    tex_path.write_text(build_tex_doc(), encoding="utf-8")

    proc = subprocess.run(
        ["xelatex", "-interaction=nonstopmode", "-halt-on-error", "equations.tex"],
        cwd=str(TMP_DIR),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if proc.returncode != 0:
        print(proc.stdout[-2500:])
        print(proc.stderr[-1500:])
        raise RuntimeError("xelatex failed to compile equations.tex")

    pdf_path = TMP_DIR / "equations.pdf"
    if not pdf_path.exists():
        raise RuntimeError("equations.pdf not generated")

    subprocess.run(
        ["pdftoppm", "-png", "-r", "600", "-gray", str(pdf_path), str(TMP_DIR / "page")],
        check=True,
    )

    page_files = sorted(TMP_DIR.glob("page-*.png"))
    if len(page_files) != len(EQUATIONS):
        raise RuntimeError(f"Expected {len(EQUATIONS)} rendered pages, got {len(page_files)}")

    for (fname, _, ink), pfile in zip(EQUATIONS, page_files):
        out_path = OUT_DIR / fname
        w, h = white_to_alpha_and_crop(pfile, out_path, ink)
        print(f"OK  {fname:26s} {w:4d}x{h:4d}  ratio={w/h:.2f}")

    shutil.rmtree(TMP_DIR, ignore_errors=True)
    print(f"\nGenerated {len(EQUATIONS)} transparent 600-DPI equations in {OUT_DIR}")


if __name__ == "__main__":
    main()
