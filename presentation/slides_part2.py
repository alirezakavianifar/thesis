# -*- coding: utf-8 -*-
"""Slides 26-46: Ch. 5 Evaluation, Ch. 6 Discussion/Closing, and Backup B1-B6."""

from __future__ import annotations

from pathlib import Path
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from deck_helpers import (
    BLUE, BLUE_BORDER, BLUE_SOFT, BORDER, CANVAS, CONTENT_W, CRIMSON,
    CRIMSON_BORDER, CRIMSON_SOFT, EMERALD, EMERALD_MID, FOREST, GOLD,
    GOLD_BORDER, GOLD_LIGHT, GOLD_SOFT, INK, MARGIN_X, MUTED, MUTED_LIGHT,
    SAGE, SAGE_DEEP, SLIDE_H, SLIDE_W, WHITE,
    add_bullets, add_card, add_equation, add_fade_transition,
    add_image_contain, add_pill, add_rect, add_rtl_table,
    add_takeaway_strip, add_textbox, apply_content_chrome, fa_num, set_notes,
    set_slide_bg,
)
from slides_part1 import CORE_TOTAL, EQS, FIGS, IMGS, TOTAL_SLIDES, build_section_divider


def build_part2(prs) -> None:
    # =======================================================================
    # SLIDE 26 — SECTION DIVIDER 4 (CHAPTER 5)
    # =======================================================================
    build_section_divider(
        prs, 26, "04", "فصل پنجم",
        "ارزیابی تجربی و آزمون‌های آماری",
        "اعتبارسنجی دوگانه در `DeltaIoT` (تا `4,096` گزینه) و `2,000` پرواز `DARTSim`",
        [
            "مرحله ۱: عملکرد سطح اول `RS-DRL` و `UPPAAL-SMC` در `DeltaIoT` (`RQ1–RQ5`)",
            "مرحله ۲: مهار شکاف واقعیت و تأخیر بلادرنگ `RS-DRL+` در `DARTSim` (`RQ5–RQ6`)",
            "مرحله ۳ و ۴: انتقال به `DeltaIoTv2` و آزمون‌های فرضیه ناپارامتری",
        ],
        active_stage=4, timing="۰.۳ دقیقه | مجموع: ۳۲:۰۰",
        note_pts=["ورود به بخش اصلی دوم دفاع: نتایج تجربی و شواهد آماری فصل پنجم (حدود ۱۵.۵ دقیقه)."],
    )

    # =======================================================================
    # SLIDE 27 — 4-STAGE EVALUATION PROTOCOL & IMPLEMENTATION STACK
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پروتکل ارزیابی چهارمرحله‌ای و زیرساخت بازتولیدپذیر", "فصل پنجم  |  طراحی آزمایش‌ها", 27, CORE_TOTAL, TOTAL_SLIDES)

    stages = [
        ("مرحله ۱", "روش `RS-DRL` در `DeltaIoT`", "مقایسه با ۶ روش پایه (`DQN`، `HER`، `Soft HER`، `DLASER+`، `ML4EAS`، مرجع) در `v1/v1.1/v2`", "RQ1–RQ5", BLUE),
        ("مرحله ۲", "`RS-DRL+` در `DARTSim`", "`2,000` پرواز حلقه‌بسته `6-DOF` در ۲۰۰ سناریوی سخت `v3` + مقایسه با `9` روش رقیب", "RQ5–RQ6", EMERALD),
        ("مرحله ۳", "انتقال به `DeltaIoTv2`", "تأیید استفاده مجدد از `SG-OS` و `CA-EPV` بدون تغییر هسته در `4,096` گزینه", "RQ2, RQ3, RQ6", GOLD),
        ("مرحله ۴", "آزمون‌های آماری ناپارامتری", "ویلکاکسون، مک‌نمار، وارگا-دلانی (`Â₁₂`)، کوهن (`d`) و تصحیح هولم-بونفرونی", "RQ1–RQ6", FOREST),
    ]
    sw, sgap = Inches(2.86), Inches(0.264)
    sx0 = SLIDE_W - MARGIN_X - sw
    for i, (stag, stitle, sdesc, srq, col) in enumerate(stages):
        x = sx0 - i * (sw + sgap)
        add_card(s, x, Inches(1.36), sw, Inches(2.26), fill_color=WHITE, border_color=BORDER,
                 accent_color=col, accent_side="top", accent_thickness=0.08)
        add_pill(s, x + sw - Inches(1.05), Inches(1.56), Inches(0.88), Inches(0.30),
                 stag, fill_color=col, text_color=WHITE, size_pt=9.8, bold=True)
        add_pill(s, x + Inches(0.16), Inches(1.56), Inches(1.18), Inches(0.30),
                 srq, fill_color=SAGE, text_color=FOREST, size_pt=9.2, bold=True, rtl=False)
        add_textbox(s, x + Inches(0.16), Inches(1.98), sw - Inches(0.32), Inches(0.46),
                    stitle, size_pt=13, color=FOREST, bold=True, align=PP_ALIGN.RIGHT,
                    anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(s, x + Inches(0.16), Inches(2.50), sw - Inches(0.32), Inches(0.96),
                    sdesc, size_pt=10.8, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.28)

    # Compact Implementation Stack Table
    add_textbox(s, MARGIN_X, Inches(3.84), CONTENT_W, Inches(0.30),
                "**پشته پیاده‌سازی و زیرساخت آزمایش (`Docker` روی پردازنده `AMD Ryzen 9 5950X`):**",
                size_pt=11.8, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, MARGIN_X, Inches(4.18), CONTENT_W, Inches(1.98),
        headers=["لایه معماری", "زبان / چارچوب", "نقش فنی کلیدی"],
        rows=[
            ["آموزش سیاست و شکل‌دهی", "`Python`  |  `PyTorch`, `Stable-Baselines3`, `Gymnasium`", "آموزش `DQN` و شکل‌دهی پاداش در بافر بازپخش (`RS-DRL` و `SG-OS`)"],
            ["مسیر اجرای بلادرنگ و توضیح‌پذیری", "`TorchScript`, `Numba`, `SPSC`  |  `TreeSHAP`", "استنتاج زیر میلی‌ثانیه بدون قفل و رتبه‌بندی `Top-m` ابعاد حساس"],
            ["شبیه‌سازی و اعتبارسنجی صوری", "`Java` (`DeltaIoT`, `UPPAAL-SMC`), `C++` (`DARTSim 6-DOF`)", "تبادل حالت-عمل حلقه‌بسته و وارسی مدل آماری ناهمگام"],
            ["بازتولیدپذیری و تحلیل آماری", "`Docker` + اسکریپت‌های ناپارامتری (`SciPy`)", "اجرای مستقل با بذرهای کنترل‌شده و تصحیح چندگانه هولم-بونفرونی"],
        ],
        col_widths_frac=[0.26, 0.34, 0.40],
        header_size=10.6, body_size=10.1, header_height_in=0.40, row_height_in=0.39,
    )

    add_takeaway_strip(s, "**استاندارد مقایسه منصفانه:** تمامی روش‌های یادگیری تحت بودجه آموزشی هم‌سان، بیش از ۳۰ بذر مستقل در `DeltaIoT` و ۲۰۰ سناریوی مشترک در `DARTSim` ارزیابی شدند.",
                       top=Inches(6.34), height=Inches(0.52), size_pt=11.3)
    set_notes(s, "۱.۲ دقیقه | مجموع: ۳۳:۱۲", [
        "پیش از نمایش نمودارها، طراحی چهارمرحله‌ای آزمایش‌ها را مرور می‌کنیم.",
        "نسخه کامپایل‌شده (TorchScript + Numba) دقیقاً برای حذف سربار مفسر پایتون در حلقه‌های ۲۰ تا ۵۰ میلی‌ثانیه‌ای استفاده شده است؛ نتایج نسخه پایتون خالص نیز در اسلاید پشتیبان B4 موجود است.",
    ])

    # =======================================================================
    # SLIDE 28 — DELTAIOT TIER 1: CONVERGENCE & ESCAPE FROM LOCAL OPTIMA
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "نتایج `DeltaIoT` (سطح اول): خروج از بهینه محلی (`RQ1`)", "فصل پنجم  |  همگرایی روش RS-DRL", 28, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "multiobjective_deltaiotv1.png", MARGIN_X, Inches(1.28), Inches(7.45), Inches(4.80),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08)
    add_textbox(s, MARGIN_X, Inches(6.12), Inches(7.45), Inches(0.24),
                "شکل ۵-۲: منحنی‌های یادگیری چندهدفه در `DeltaIoTv1` (میانگین پاداش در برابر گام‌های آموزش)",
                size_pt=9.4, color=MUTED, align=PP_ALIGN.CENTER)

    # Right KPI + insights
    kx, kw = Inches(8.26), Inches(4.52)
    add_card(s, kx, Inches(1.28), kw, Inches(1.36), fill_color=SAGE_DEEP, border_color=EMERALD,
             accent_color=EMERALD, accent_side="top", accent_thickness=0.07)
    add_textbox(s, kx + Inches(0.14), Inches(1.42), kw - Inches(0.28), Inches(0.68),
                "0.9905", size_pt=34, color=FOREST, bold=True, align=PP_ALIGN.CENTER,
                anchor=MSO_ANCHOR.MIDDLE, rtl=False)
    add_textbox(s, kx + Inches(0.14), Inches(2.12), kw - Inches(0.28), Inches(0.42),
                "پاداش مجانبی چندهدفه در `DeltaIoTv1` (`2,266` گام تا آستانه)",
                size_pt=10.6, color=FOREST, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, kx, Inches(2.82), kw, Inches(3.30), fill_color=WHITE, border_color=BORDER,
             accent_color=BLUE, accent_side="top")
    add_textbox(s, kx + Inches(0.20), Inches(2.98), kw - Inches(0.40), Inches(0.36),
                "مقایسه پاداش مجانبی در `DeltaIoTv1` (۲۱۶ گزینه)",
                size_pt=12.4, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, kx + Inches(0.16), Inches(3.40), kw - Inches(0.32), Inches(1.78),
        headers=["روش", "چندهدفه", "انرژی", "اتلاف", "تأخیر"],
        rows=[
            ["**`RS-DRL`**", "**`0.9905`**", "**`0.9756`**", "**`0.9850`**", "**`0.9964`**"],
            ["`HER`", "`0.6120`", "`0.5810`", "`0.5230`", "`0.5940`"],
            ["`Soft HER`", "`0.4910`", "`0.3920`", "`0.4410`", "`0.4650`"],
            ["`DQN` پایه", "`0.4630`", "`0.4100`", "`0.3820`", "`0.4210`"],
        ],
        col_widths_frac=[0.28, 0.18, 0.18, 0.18, 0.18],
        highlight_rows=[0],
        header_size=9.6, body_size=9.4, header_height_in=0.36, row_height_in=0.35,
    )
    add_textbox(s, kx + Inches(0.16), Inches(5.30), kw - Inches(0.32), Inches(0.68),
                "همگرایی به آستانه چندهدفه در **`2,266` گام** (`v1`) و **`19,296` گام** در `v1.1` (`1,296` گزینه، پاداش `0.8983`). هیچ‌یک از رقبای پایه به آستانه نرسیدند.",
                size_pt=10.5, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.24, bold_color=EMERALD)

    add_takeaway_strip(s, "**پاسخ به `RQ1`:** تزریق کنترل‌شده پاداش خوش‌بینانه در بافر بازپخش، عامل را به‌طور پایدار از بهینه‌های محلی که `DQN` و `HER` در آن متوقف می‌شوند خارج می‌کند.",
                       top=Inches(6.42), height=Inches(0.46), size_pt=11.4)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۳۴:۴۲", [
        "شکل ۵-۲ منحنی یادگیری چندهدفه در DeltaIoTv1 است: تفاوت واضح پایداری همگرایی RS-DRL (پاداش مجانبی 0.9905 در 2,266 گام) با DQN پایه، HER و Soft HER کاملاً آشکار است.",
        "همچنین در داده‌های غیربرخط، بهبود مقدار Q نسبت به DQN پایه تا +286.7% گزارش شده است.",
        "جداول کامل اهداف کمینه‌سازی برای هر دو نسخه v1 و v1.1 در اسلاید پشتیبان B2 آمده است.",
    ])

    # =======================================================================
    # SLIDE 29 — DELTAIOT TT / TTS & SENSITIVITY TO RHO
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "نتایج `DeltaIoT`: اهداف آستانه‌ای `TTS` / `TT` و حساسیت به `ρ`", "فصل پنجم  |  پرسش‌های RQ2 و RQ4", 29, CORE_TOTAL, TOTAL_SLIDES)

    # Top row: TTS & TT tables side by side
    add_textbox(s, Inches(7.05), Inches(1.26), Inches(5.73), Inches(0.30),
                "**اهداف ترکیبی `TTS` در `DeltaIoTv1` (جدول ۵-۹):**", size_pt=11.6, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, Inches(7.05), Inches(1.60), Inches(5.73), Inches(1.66),
        headers=["روش", "اتلاف بسته (%↓)", "تأخیر (s↓)", "انرژی (C↓)"],
        rows=[
            ["**`RS-DRL`**", "**`10.578`**", "**`0.097`**", "**`12.882`**"],
            ["`DLASER+`", "`12.890`", "`0.840`", "`13.020`"],
            ["`Reference`", "`14.230`", "`0.100`", "`13.100`"],
        ],
        col_widths_frac=[0.28, 0.26, 0.23, 0.23],
        highlight_rows=[0],
        header_size=10.2, body_size=10.2, header_height_in=0.40, row_height_in=0.40,
    )
    add_pill(s, Inches(7.05), Inches(3.34), Inches(2.75), Inches(0.32),
             "`−17.94%` اتلاف بسته vs. `DLASER+`", fill_color=SAGE_DEEP, text_color=FOREST, size_pt=9.4, bold=True)
    add_pill(s, Inches(9.95), Inches(3.34), Inches(2.83), Inches(0.32),
             "`−88.45%` تأخیر vs. `DLASER+`", fill_color=BLUE_SOFT, text_color=BLUE, size_pt=9.4, bold=True)

    add_textbox(s, MARGIN_X, Inches(1.26), Inches(6.22), Inches(0.30),
                "**اهداف آستانه‌ای مطلق `TT` در `v1` و `v2` (جدول ۵-۱۰):**", size_pt=11.6, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, MARGIN_X, Inches(1.60), Inches(6.22), Inches(1.96),
        headers=["روش", "`v1` اتلاف%", "`v1` تأخیر", "`v2` اتلاف%", "`v2` تأخیر"],
        rows=[
            ["**`RS-DRL`**", "**`7.153`**", "**`0.098`**", "**`9.330`**", "`0.251`"],
            ["`DLASER+`", "`7.980`", "`0.840`", "`12.990`", "`0.470`"],
            ["`ML4EAS`", "`8.450`", "`0.320`", "`10.560`", "`0.350`"],
            ["`Reference`", "`7.100`", "`0.100`", "`8.950`", "**`0.100`**"],
        ],
        col_widths_frac=[0.24, 0.19, 0.19, 0.19, 0.19],
        highlight_rows=[0],
        header_size=9.8, body_size=9.8, header_height_in=0.40, row_height_in=0.38,
    )
    add_pill(s, MARGIN_X, Inches(3.64), Inches(3.30), Inches(0.30),
             "`−28.18%` اتلاف در `v2 TT` vs. `DLASER+`", fill_color=GOLD_SOFT, text_color=GOLD,
             border_color=GOLD_BORDER, size_pt=9.2, bold=True)

    # Bottom: canonical Ch. 5 Fig. 5-5 (ablation_rho.png) + compact callout
    add_image_contain(s, FIGS / "ablation_rho.png", MARGIN_X, Inches(4.00), Inches(7.90), Inches(2.28),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.05)

    add_card(s, Inches(8.68), Inches(4.02), Inches(4.10), Inches(2.24),
             fill_color=GOLD_SOFT, border_color=GOLD_BORDER, accent_color=GOLD, accent_side="right")
    add_textbox(s, Inches(8.84), Inches(4.14), Inches(3.74), Inches(0.32),
                "**تحلیل حساسیت ضریب `ρ` (`RQ2`):**", size_pt=12.0, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_bullets(s, Inches(8.80), Inches(4.48), Inches(3.80), Inches(1.70), [
        "**`ρ = 0.0`:** توقف کامل در بهینه محلی.",
        "**`ρ = 0.1`:** فرار کند؛ همگرایی طولانی.",
        "**`ρ = 0.3` (بهینه):** خروج سریع و پایدار.",
        "**`ρ ≥ 0.7`:** نوسان گرادیان و واگرایی.",
    ], size_pt=10.8, space_after_pt=6, line_spacing=1.18, bullet_color=GOLD)

    add_takeaway_strip(s, "**موازنه پارتو منطقی:** در `v2` (`TT`)، تأخیر `0.251 s` به‌دلیل انتخاب آگاهانه مسیرهای مطمئن‌تر برای کمینه‌سازی اتلاف بسته (`9.33%`) است.",
                       top=Inches(6.38), height=Inches(0.48), size_pt=11.4)
    set_notes(s, "۱.۶ دقیقه | مجموع: ۳۶:۱۸", [
        "نسبت به DLASER+، روش RS-DRL در DeltaIoTv1 (TTS) اتلاف بسته را ۱۷.۹۴٪ و تأخیر را ۸۸.۴۵٪ کاهش داد.",
        "در نسخه بزرگ‌مقیاس DeltaIoTv2 تحت هدف TT، اتلاف بسته ۲۸.۱۸٪ کاهش یافت و در اسلاید ۳۵ می‌بینیم که RS-DRL+ آن را به ۳۷.۸۸٪ بهبود می‌دهد.",
        "نمودار پایین حساسیت به ρ را نشان می‌دهد و انتخاب ρ=0.30 را توجیه تجربی می‌کند.",
    ])

    # =======================================================================
    # SLIDE 30 — DARTSIM: FLIGHT SAFETY & REALITY-GAP MITIGATION (RQ6)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "نتایج `DARTSim`: ایمنی پرواز فیزیکی و مهار شکاف واقعیت (`RQ6`)", "فصل پنجم  |  ۲,۰۰۰ پرواز حلقه‌بسته (سطح سخت v3)", 30, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "fig_novelties_success_comparison.png", MARGIN_X, Inches(1.26), Inches(6.95), Inches(4.56),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, MARGIN_X, Inches(5.86), Inches(6.95), Inches(0.32),
                "آبی: انطباق پیش‌بینی‌شده در مدل جانشین  |  طلایی: نرخ بقای واقعی در شبیه‌ساز `6-DOF` (`N = 200`)",
                size_pt=9.6, color=MUTED, align=PP_ALIGN.CENTER)

    add_rtl_table(
        s, Inches(7.72), Inches(1.26), Inches(5.06), Inches(4.92),
        headers=["روش", "جانشین %", "بقا `v3` %", "شکاف (`pp`)"],
        rows=[
            ["**`RS-DRL+` (دوسطحی)**", "**`74.0`**", "**`70.5`**", "`−3.5`"],
            ["`MU-RS-DRL` (غیربرخط)", "`70.0`", "`70.0`", "**`0.0`**"],
            ["`CPQ` (`Safe RL`)", "`71.0`", "`69.5`", "`−1.5`"],
            ["`COptiDICE` (`Safe RL`)", "`66.0`", "`69.5`", "`+3.5`"],
            ["`CM-RS-DRL` (با بافر)", "`70.5`", "`67.5`", "`−3.0`"],
            ["`RS-DRL` (سطح اول)", "`68.5`", "`67.5`", "`−1.0`"],
            ["`Baseline DQN`", "`71.0`", "`66.0`", "`−5.0`"],
            ["`Shielded RS-DRL`", "`76.0`", "`65.0`", "**`−11.0`**"],
            ["`XDA (PDP)`", "`70.0`", "`60.0`", "`−10.0`"],
            ["`NSGA-III` (`>100 s`)", "`70.0`", "`55.0`", "`−15.0`"],
            ["`XDA-II` (`SHAP`)", "`70.0`", "`50.0`", "**`−20.0`**"],
            ["`Unadapted` (ثابت)", "`9.0`", "`9.0`", "`0.0`"],
        ],
        col_widths_frac=[0.39, 0.20, 0.20, 0.21],
        highlight_rows=[0],
        warn_rows=[7, 10],
        header_size=9.8, body_size=9.2, header_height_in=0.38, row_height_in=0.365,
    )

    add_takeaway_strip(s, "**یافته محوری `RQ6`:** فیلتر ایمنی (`Shielded RS-DRL`) در جانشین بهترین است (`76.0%`) اما در پرواز **۱۱ واحد درصد** سقوط می‌کند؛ **`RS-DRL+` بالاترین بقای واقعی (`70.5%`) را کسب کرد.**",
                       top=Inches(6.32), height=Inches(0.54), fill=CRIMSON_SOFT, accent=CRIMSON, size_pt=11.1)
    set_notes(s, "۱.۸ دقیقه | مجموع: ۳۸:۰۶", [
        "این مهم‌ترین اسلاید تجربی کل رساله است: مقایسه پیش‌بینی مدل جانشین (آبی) در برابر بقای واقعی فیزیکی در DARTSim (طلایی).",
        "روش Shielded RS-DRL به علت اتکای صرف به مدل جانشین، ۱۱ واحد درصد سقوط کرد (۷۶٪ به ۶۵٪) و XDA-II حدود ۲۰ واحد درصد سقوط کرد (۷۰٪ به ۵۰٪).",
        "معماری دوسطحی RS-DRL+ با ۷۰.۵٪ (۱۴۱ پرواز موفق از ۲۰۰) بالاترین بقا را با شکاف محدود −۳.۵ واحد درصد به دست آورد.",
    ], qa_cue="در صورت پرسش درباره p=0.284 میان RS-DRL+ و Shielded RS-DRL: اختلاف ۵.۵ pp بقا در جهت برتری RS-DRL+ است و علاوه بر آن RS-DRL+ حدود ۴.۷ برابر سریع‌تر (0.489 vs 2.317 ms) و دارای مطلوبیت بالاتر (0.6073 vs 0.5791, p=1.84e-4) است!")

    # =======================================================================
    # SLIDE 31 — TELEMETRY EVIDENCE & CORRIDOR SEVERITY (v1, v2, v3)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "شواهد تله‌متری بادهای ناگهانی و پایداری در سطوح `v1` تا `v3`", "فصل پنجم  |  ریشه‌یابی شکاف واقعیت", 31, CORE_TOTAL, TOTAL_SLIDES)

    # Top wide telemetry figure (ratio 3.14)
    add_image_contain(s, FIGS / "fig_sim_to_real_telemetry.png", MARGIN_X, Inches(1.26), CONTENT_W, Inches(2.90),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    # Bottom dual split: corridor comparison plot + 3 insight bullets
    add_image_contain(s, FIGS / "fig_constraint_tolerance_comparison.png", MARGIN_X, Inches(4.30), Inches(5.65), Inches(1.94),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.05)

    add_card(s, Inches(6.46), Inches(4.30), Inches(6.32), Inches(1.94),
             fill_color=WHITE, border_color=BORDER, accent_color=EMERALD, accent_side="right")
    add_textbox(s, Inches(6.62), Inches(4.42), Inches(5.96), Inches(0.32),
                "**چرا `Shielded RS-DRL` و `XDA-II` در پرواز شکست می‌خورند؟**",
                size_pt=12.0, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_bullets(s, Inches(6.60), Inches(4.78), Inches(6.02), Inches(1.40), [
        "**۳ جهش سرعت تا `46.36 m/s`:** فیلتر ایمنی با تکیه به مدل جانشین، پهپاد را به مرز فیزیکی ناپایدار می‌راند.",
        "**تراکم رادارهای متخاصم (بخش ج):** نرخ بقای `RS-DRL+` پایدارتر از فیلترهای پسینی می‌ماند.",
        "**تنگ‌تر شدن دالان (`v1 → v2 → v3`):** در سطح آسان `v1`، `MU-RS-DRL` به **`90.0%`** و `RS-DRL+` به **`85.0%`** رسیدند؛ در `v3` رقبای جستجو به `50–55%` سقوط کردند.",
    ], size_pt=10.6, space_after_pt=6, line_spacing=1.20)

    add_takeaway_strip(s, "**تأیید تجربی گزاره ۲:** مهار انحرافات مرزی و اعمال دروازه تنش محیطی، از انتخاب پیکربندی‌های آسیب‌پذیر در برابر تلاطم باد جلوگیری می‌کند.",
                       top=Inches(6.38), height=Inches(0.48), size_pt=11.4)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۳۹:۳۶", [
        "نمودار بالا مدرک عینی شکاف واقعیت از تله‌متری شبیه‌ساز پرواز ۶ درجه آزادی است: در شرایط وزش باد ناگهانی، ۳ جهش سرعت تا ۴۶.۳۶ متر بر ثانیه در Shielded RS-DRL ثبت شده است.",
        "نمودار پایین چپ نشان می‌دهد با باریک‌تر شدن دالان پروازی از v1 به v3، پایداری RS-DRL+ چگونه از افت شدید الگوریتم‌های جستجومحور متمایز می‌شود.",
    ])

    # =======================================================================
    # SLIDE 32 — UTILITY, DISPERSION (-31%) & Q-VALUE COLLAPSE PREVENTION
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "مطلوبیت مأموریت، کاهش `31%` پراکندگی و مهار افت مقادیر `Q`", "فصل پنجم  |  اثر الگوی SG-OS", 32, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "figure_rq2_quality_boxplot.png", Inches(6.78), Inches(1.28), Inches(6.00), Inches(3.86),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, Inches(6.78), Inches(5.16), Inches(6.00), Inches(0.24),
                "نمودار جعبه‌ای مطلوبیت مأموریت (`d_norm`) در `200` سناریوی `v3`",
                size_pt=9.3, color=MUTED, align=PP_ALIGN.CENTER)

    add_image_contain(s, FIGS / "figure_ablation_convergence.png", MARGIN_X, Inches(1.28), Inches(6.00), Inches(3.86),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, MARGIN_X, Inches(5.16), Inches(6.00), Inches(0.24),
                "همگرایی تابع زیان `TD` و مهار افت شدید مقادیر `Q` تحت `90.98%` داده شکست",
                size_pt=9.3, color=MUTED, align=PP_ALIGN.CENTER)

    # Bottom 4 KPI comparison badges
    m_cards = [
        ("MU-RS-DRL", "0.6407", "آرایش متراکم `93.5%` | `σ = 0.0905`", EMERALD),
        ("CM-RS-DRL", "0.6422", "پایین‌ترین پراکندگی | `σ = 0.0870`", FOREST),
        ("RS-DRL+", "0.6073", "بالاترین بقا (`70.5%`) | پالایش ۱-گام", GOLD),
        ("CPQ / COptiDICE", "0.496 / 0.372", "`51–86%` آرایش پراکنده", CRIMSON),
    ]
    mw, mgap = Inches(2.89), Inches(0.224)
    mx0 = SLIDE_W - MARGIN_X - mw
    for i, (mt, mv, md, mc) in enumerate(m_cards):
        x = mx0 - i * (mw + mgap)
        add_card(s, x, Inches(5.48), mw, Inches(0.76), fill_color=WHITE, border_color=BORDER,
                 accent_color=mc, accent_side="right", accent_thickness=0.065)
        add_textbox(s, x + Inches(0.10), Inches(5.52), mw - Inches(0.26), Inches(0.24),
                    mt, size_pt=9.4, color=mc, bold=True, align=PP_ALIGN.RIGHT, rtl=False)
        add_textbox(s, x + Inches(0.10), Inches(5.74), mw - Inches(0.26), Inches(0.26),
                    f"**`{mv}`**  —  {md}", size_pt=9.0, color=INK, align=PP_ALIGN.RIGHT, bold_color=mc)

    add_takeaway_strip(s, "**مقایسه با `Safe RL`:** روش‌های `CPQ` و `COptiDICE` به پرواز پراکنده تن می‌دهند؛ `SG-OS` با **`31%` کاهش `σ`** از افت مقادیر `Q` جلوگیری می‌کند.",
                       top=Inches(6.38), height=Inches(0.50), size_pt=10.8)
    set_notes(s, "۱.۶ دقیقه | مجموع: ۴۱:۱۲", [
        "نمودار راست (جعبه‌ای) مقایسه مطلوبیت مأموریت d_norm است: MU-RS-DRL و CM-RS-DRL بسیار متراکم‌تر و بالاتر از CPQ و COptiDICE قرار دارند.",
        "انحراف معیار MU-RS-DRL (0.0905) نسبت به RS-DRL (0.1311) حدود ۳۱ درصد کاهش یافته است (در مقایسه با Baseline DQN برابر ۰.۱۶۵۳ کاهش حتی بیشتر است).",
        "نمودار چپ ثابت می‌کند که بدون SG-OS در حضور ۹۰.۹۸٪ داده‌های شکست، مقادیر Q دچار سقوط شدید می‌شوند.",
    ])

    # =======================================================================
    # SLIDE 33 — REAL-TIME LATENCY, MEMORY & COMPILED KPI STRIP (RQ5)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "تأخیر بلادرنگ، مصرف حافظه و رعایت قطعی مهلت پروازی (`RQ5`)", "فصل پنجم  |  کارایی کامپایل‌شده (Numba + TorchScript)", 33, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "figure_rq3_latency_comparison.png", MARGIN_X, Inches(1.26), CONTENT_W, Inches(3.26),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    # Compact native compiled latency table
    add_rtl_table(
        s, MARGIN_X, Inches(4.66), CONTENT_W, Inches(1.56),
        headers=["الگوریتم (کامپایل‌شده)", "میانه (ms↓)", "صدک ۹۵ (ms)", "بیشینه (ms)", "نسبت سرعت", "حافظه (MB)", "وضعیت مهلت `20 ms`"],
        rows=[
            ["`MU-RS-DRL` (`TorchScript`)", "**`0.139`**", "`0.282`", "`0.377`", "`1.0×` (مبنا)", "**`0.0017`**", "✓ رعایت کامل"],
            ["**`RS-DRL+` (کل خط لوله)**", "**`0.489`**", "**`0.677`**", "**`0.977`**", "`3.5×`", "`0.0042` (سقف `0.0085`)", "✓ **زیر `1 ms`**"],
            ["`Shielded RS-DRL` (کامل `60`)", "`2.317`", "`2.856`", "`3.453`", "`16.6×` (`4.7×` کندتر)", "`0.0150`", "✓ افت `11 pp`"],
            ["`XDA-II` / `XDA` (کامپایل‌شده)", "`3.68 / 5.04`", "`6.47 / 8.54`", "`8.92 / 11.8`", "`26–36×`", "`0.0150`", "✓ در `C`؛ `513 ms` پایتون"],
            ["`NSGA-III` / `FITEST`", "`>100,000 / 133,950`", "`>100k / 185k`", "`210,000`", "**`>717,000×`**", "`5.0–8.45`", "✗ **نقض قطعی مهلت**"],
        ],
        col_widths_frac=[0.24, 0.13, 0.12, 0.12, 0.14, 0.13, 0.12],
        highlight_rows=[1],
        warn_rows=[4],
        header_size=9.5, body_size=9.1, header_height_in=0.34, row_height_in=0.244,
    )

    add_takeaway_strip(s, "**مسیر سریع `RS-DRL+`:** میانه **`0.209 ms`** | **مرحله ۳ (`PG-ALR`):** میانه **`0.509 ms`** | **حاشیه ایمنی زمانی:** بیش از **۲۰ برابر** سریع‌تر از سخت‌ترین مهلت (`20 ms`)!",
                       top=Inches(6.36), height=Inches(0.50), fill=SAGE_DEEP, accent=EMERALD, size_pt=11.3)
    set_notes(s, "۱.۷ دقیقه | مجموع: ۴۲:۵۴", [
        "تمام اعداد جدول مستقیم از جدول ۵-۱۷ (کامپایل‌شده) و ۵-۱۸ (جستجومحور) رساله استخراج شده‌اند.",
        "RS-DRL+ با میانه ۰.۴۸۹ میلی‌ثانیه و بیشینه ۰.۹۷۷ میلی‌ثانیه حدود ۴.۷ برابر سریع‌تر از Shielded RS-DRL و صدها هزار برابر سریع‌تر از NSGA-III و FITEST است.",
        "مصرف حافظه فقط ۴.۲ تا ۸.۵ کیلوبایت است که استقرار آن را حتی روی پردازنده‌های نهفته پروازی کاملاً عملی می‌کند.",
    ])

    # =======================================================================
    # SLIDE 34 — ABLATION STUDY & TREESHAP SUBSPACE (m = 1, 2, 3)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "تحلیل حذف اجزا و حساسیت بُعد زیرفضای `TreeSHAP` (`m`)", "فصل پنجم  |  مطالعه حذفی و موازنه پارتو", 34, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "fig_novelties_pareto_frontier.png", MARGIN_X, Inches(1.28), Inches(5.78), Inches(4.84),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, MARGIN_X, Inches(6.14), Inches(5.78), Inches(0.24),
                "شکل ۵-۱۴: موازنه پارتو میان تأخیر تصمیم‌گیری و بقای پرواز در `DARTSim`",
                size_pt=9.3, color=MUTED, align=PP_ALIGN.CENTER)

    # Top-right: TreeSHAP ranking mini table
    rx, rw = Inches(6.58), Inches(6.20)
    add_textbox(s, rx, Inches(1.26), rw, Inches(0.28),
                "**۱. رتبه‌بندی ابعاد حساس فضای عمل با `TreeSHAP` (جدول ۵-۱۹):**", size_pt=11.2, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, rx, Inches(1.56), rw, Inches(1.62),
        headers=["رتبه", "متغیر کنترلی", "میانگین `TreeSHAP`", "اثر تجمعی"],
        rows=[
            ["۱", "شدت اخلال‌گر الکترونیکی (`ECM`)", "**`0.342`**", "`38.9%`"],
            ["۲", "آرایش پروازی (متراکم/پراکنده)", "**`0.218`**", "`63.8%`"],
            ["۳", "سرعت هوایی مطلوب", "**`0.165`**", "**`82.6%`**"],
        ],
        col_widths_frac=[0.14, 0.44, 0.22, 0.20],
        highlight_rows=[2],
        header_size=9.9, body_size=9.9, header_height_in=0.38, row_height_in=0.39,
    )

    # Middle-right: m ablation table (tab:m_ablation_summary)
    add_textbox(s, rx, Inches(3.32), rw, Inches(0.28),
                "**۲. اثر اندازه زیرفضا (`m`) در پالایش `PG-ALR` (جدول ۵-۲۰):**", size_pt=11.2, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, rx, Inches(3.62), rw, Inches(1.70),
        headers=["پیکربندی", "میانگین کاندیدا", "تأخیر کامپایل‌شده", "بقای پرواز `v3`"],
        rows=[
            ["`m = 1` (`ECM`)", "`2.0 ± 0.0`", "`1.15 ms` (پایتون)", "`68.5%` (`137/200`)"],
            ["`m = 2` (+ سرعت)", "`3.8 ± 0.4`", "`2.10 ms` (پایتون)", "`70.0%` (`140/200`)"],
            ["**`m = 3`* (پیشنهادی)**", "**`4.6 ± 0.5`**", "**`0.51 ms`** (`3.15` پایتون)", "**`70.5%` (`141/200`)**"],
            ["`Shield` کامل (`|A|=60`)", "`60.0 ± 0.0`", "`2.32 ms` (`133` پایتون)", "`65.0%` (`130/200`)"],
        ],
        col_widths_frac=[0.30, 0.20, 0.26, 0.24],
        highlight_rows=[2],
        header_size=9.6, body_size=9.5, header_height_in=0.36, row_height_in=0.33,
    )

    # Bottom-right: 3-component ablation summary strip
    add_card(s, rx, Inches(5.44), rw, Inches(0.76), fill_color=GOLD_SOFT, border_color=GOLD_BORDER,
             accent_color=GOLD, accent_side="right")
    add_textbox(s, rx + Inches(0.14), Inches(5.48), rw - Inches(0.32), Inches(0.68),
                "**حذف اجزای `SG-OS`:**  حذف `M(s,a)` ← بازگشت تزریق به شکست فاجعه‌بار  |  حذف `U_inc` ← تمایل به پرواز کند و افت `d_norm`  |  حذف `λ_margin` در `CM` ← افزایش پراکندگی در مرزهای ایمنی.",
                size_pt=9.7, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.22, bold_color=GOLD)

    add_takeaway_strip(s, "**انتخاب بهینه `m = 3`:** تنها **۳ متغیر** کنترلی (`ECM`، آرایش، سرعت)، **`82.6%`** اثر نقض قیود را توضیح داده و نقطه بهینه پارتو را با **`4.6` کاندیدا** می‌سازند.",
                       top=Inches(6.38), height=Inches(0.48), size_pt=11.3)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۴۴:۲۴", [
        "سه متغیر اول رتبه‌بندی‌شده توسط TreeSHAP به تنهایی ۸۲.۶ درصد از اثر تجمعی نقض قیود پروازی را پوشش می‌دهند.",
        "در مطالعه حذفی m، افزایش از m=1 به m=3 نرخ بقا را از ۶۸.۵٪ به ۷۰.۵٪ می‌رساند؛ در حالی که جستجوی کامل ۶۰ گزینه‌ای در Shielded RS-DRL نه‌تنها کندتر است بلکه به علت بیش‌برازش به مدل جانشین، بقای کمتری (۶۵٪) دارد.",
    ])

    # =======================================================================
    # SLIDE 35 — CROSS-EXEMPLAR TRANSFER TO DELTAIOTV2 (4,096 OPTIONS)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "انتقال معماری `RS-DRL+` به `DeltaIoTv2` (`4,096` گزینه؛ `RQ2, RQ3`)", "فصل پنجم  |  تأیید اصل شمول و مقیاس‌پذیری", 35, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "fig_deltaiot_scalability_latency.png", Inches(6.76), Inches(1.24), Inches(6.02), Inches(3.16),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, Inches(6.76), Inches(4.42), Inches(6.02), Inches(0.26),
                "شکل ۵-۱۸: تأخیر تصمیم‌گیری در `v1` (`216`) و `v2` (`4,096`) در برابر `DLASER+` و `PRISM`",
                size_pt=8.9, color=MUTED, align=PP_ALIGN.CENTER)
    add_image_contain(s, FIGS / "fig_deltaiot_pareto_frontier.png", MARGIN_X, Inches(1.24), Inches(6.02), Inches(3.16),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, MARGIN_X, Inches(4.42), Inches(6.02), Inches(0.26),
                "شکل ۵-۱۷: موازنه پارتو در `DeltaIoTv1` تحت تداخل شدید (`44%` چرخه؛ میانگین اتلاف `16.95%`)",
                size_pt=8.9, color=MUTED, align=PP_ALIGN.CENTER)

    # Bottom crisp scalability table (tab:scalability)
    add_rtl_table(
        s, MARGIN_X, Inches(4.80), CONTENT_W, Inches(1.44),
        headers=["پیکربندی و نسخه `DeltaIoT`", "گره‌ها", "گزینه‌های وفقی", "گام تا آستانه (↓)", "پاداش مجانبی (↑)", "دستاورد کلیدی"],
        rows=[
            ["`v1` — روش `RS-DRL` (سطح ۱)", "`15`", "`216`", "`2,266`", "`0.9905`", "همگرایی پایدار بدون بازآموزی"],
            ["**`v1` — معماری `RS-DRL+`**", "`15`", "`216`", "**`1,710`** (`−24.5%`)", "**`0.9950`**", "همگرایی سریع‌تر و مرز پارتوی بهتر"],
            ["`v2` — روش `RS-DRL` (بدون هدایت)", "`37`", "`4,096`", "—", "واگرایی (زیر `0.40`)", "نیاز به هدایت `SG-OS` در `4,096`"],
            ["**`v2` — معماری `RS-DRL+`**", "`37`", "**`4,096`**", "**`18,450`**", "**`0.9912`**", "**اتلاف `8.07%` (`−37.88%` vs. `DLASER+`)، تأخیر `0.22 ms`**"],
        ],
        col_widths_frac=[0.27, 0.08, 0.12, 0.15, 0.14, 0.24],
        highlight_rows=[1, 3],
        warn_rows=[2],
        header_size=9.8, body_size=9.5, header_height_in=0.34, row_height_in=0.27,
    )

    add_takeaway_strip(s, "**تأیید تجربی اصل شمول و مقیاس‌پذیری:** صفر خط بازنویسی در هسته الگوها  |  تأخیر `0.12–0.22 ms` (**`300,000×` سریع‌تر از `PRISM`**).",
                       top=Inches(6.36), height=Inches(0.50), fill=SAGE_DEEP, accent=EMERALD, size_pt=11.4)
    set_notes(s, "۱.۶ دقیقه | مجموع: ۴۶:۰۰", [
        "این اسلاید نشان می‌دهد الگوهای طراحی‌شده برای پهپاد (DARTSim)، بدون تغییر هسته در شبکه حسگر بی‌سیم ۴۰۹۶ گزینه‌ای نیز کارایی فوق‌العاده‌ای دارند.",
        "در مقیاس ۴۰۹۶ گزینه‌ای، RS-DRL سطح اول به تنهایی در هدف چندهدفه همگرا نمی‌شود، اما معماری دوسطحی RS-DRL+ در ۱۸۴۵۰ گام به پاداش ۰.۹۹۱۲ و اتلاف بسته ۸.۰۷ درصد (۳۷.۸۸٪ کمتر از DLASER+) می‌رسد.",
    ])

    # =======================================================================
    # SLIDE 36 — NON-PARAMETRIC STATISTICAL VALIDATION (RQ1-RQ6)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "آزمون‌های فرضیه آماری ناپارامتری و اندازه‌های اثر", "فصل پنجم  |  تصحیح هولم-بونفرونی (FWER)", 36, CORE_TOTAL, TOTAL_SLIDES)

    add_rtl_table(
        s, MARGIN_X, Inches(1.32), CONTENT_W, Inches(4.02),
        headers=["بستر", "معیار ارزیابی", "مقایسه زوجی", "مقدار `p` (تصحیح‌شده)", "اندازه اثر", "نتیجه آماری"],
        rows=[
            ["`DeltaIoTv1`", "اتلاف بسته (`TT`)", "`RS-DRL vs. DLASER+`", "**`< 0.001`**", "کوهن `d = 2.84`", "✓ معنادار (بزرگ)"],
            ["`DeltaIoTv1`", "تأخیر ارتباطی (`TT`)", "`RS-DRL vs. DLASER+`", "**`< 0.001`**", "کوهن `d = 3.12`", "✓ معنادار (بزرگ)"],
            ["`DeltaIoTv1`", "مطلوبیت چندهدفه", "`RS-DRL vs. Soft HER`", "**`< 0.001`**", "کوهن `d = 2.45`", "✓ معنادار (بزرگ)"],
            ["`DeltaIoTv2`", "اتلاف بسته (`4,096`)", "`RS-DRL+ vs. RS-DRL`", "**`3.90 × 10⁻¹⁸`**", "کوهن `d = 1.96`", "✓ معنادار (بزرگ)"],
            ["`DARTSim`", "مطلوبیت `d_norm` (`N=200`)", "`RS-DRL+ vs. RS-DRL`", "**`5.03 × 10⁻⁶`**", "`Â₁₂ = 0.730` | `d = 1.82`", "✓ معنادار (بزرگ)"],
            ["`DARTSim`", "مطلوبیت `d_norm` (`N=200`)", "`RS-DRL+ vs. COptiDICE`", "**`9.17 × 10⁻²⁷`**", "`Â₁₂ = 0.852` (بزرگ)", "✓ معنادار (بزرگ)"],
            ["`DARTSim`", "مطلوبیت `d_norm` (`N=200`)", "`RS-DRL+ vs. FITEST`", "**`1.05 × 10⁻²⁸`**", "`Â₁₂ = 0.837` (بزرگ)", "✓ معنادار (بزرگ)"],
            ["`DARTSim`", "مقدار `Q` غیربرخط (`N=5`)", "`MU-RS-DRL vs. DQN`", "**`0.0397`**", "کوهن `d = 3.75`", "✓ مهار افت مقادیر `Q`"],
            ["`DARTSim`", "موفقیت پرواز (`N=200`)", "`RS-DRL+ vs. Shielded`", "`0.284` (`d_norm: 1.8e-4`)", "`d = 0.24` (`4.7×` سریع‌تر)", "برابری آماری + `+5.5 pp` بقا"],
        ],
        col_widths_frac=[0.13, 0.20, 0.22, 0.16, 0.15, 0.14],
        highlight_rows=[3, 4, 8],
        header_size=9.9, body_size=9.5, header_height_in=0.42, row_height_in=0.395,
    )

    # Bottom methodology cards
    c_specs = [
        ("ویلکاکسون زوجی", "مقایسه توزیع مطلوبیت `d_norm` بدون فرض نرمال‌بودن", BLUE),
        ("مک‌نمار دقیق / مجانبی", "سنجش زوجی نرخ موفقیت و انطباق دودویی (`N = 200`)", EMERALD),
        ("وارگا-دلانی و کوهن", "اندازه اثر عملی (`Â₁₂` و کوهن `d`)", GOLD),
        ("هولم-بونفرونی", "کنترل نرخ خطای کلی (`FWER`) در مقایسه‌های چندگانه", FOREST),
    ]
    cw, cgap = Inches(2.89), Inches(0.224)
    cx0 = SLIDE_W - MARGIN_X - cw
    for i, (ct, cd, col) in enumerate(c_specs):
        x = cx0 - i * (cw + cgap)
        add_card(s, x, Inches(5.52), cw, Inches(0.70), fill_color=SAGE, border_color=BORDER,
                 accent_color=col, accent_side="right", accent_thickness=0.065)
        add_textbox(s, x + Inches(0.10), Inches(5.56), cw - Inches(0.24), Inches(0.62),
                    f"**{ct}:**  {cd}", size_pt=9.6, color=INK, align=PP_ALIGN.RIGHT,
                    anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.18, bold_color=col)

    add_takeaway_strip(s, "**شفافیت علمی کامل:** ماتریس کامل مقایسات زوجی و فواصل اطمینان ۹۵٪ بوت‌استرپ در **اسلاید پشتیبان B5** در دسترس است.",
                       top=Inches(6.38), height=Inches(0.48), size_pt=11.3)
    set_notes(s, "۱.۲ دقیقه | مجموع: ۴۷:۱۲", [
        "تمام ادعاهای آماری با آزمون‌های ناپارامتری (ویلکاکسون، مک‌نمار) و تصحیح هولم-بونفرونی پشتیبانی می‌شوند.",
        "در مورد ردیف آخر، با صداقت علمی گزارش می‌کنیم که اختلاف بقای ۷۰.۵٪ در برابر ۶۵.۰٪ (مک‌نمار p=0.284) تحت N=200 معنادار نیست، اما در مطلوبیت مأموریت (p=1.84e-4) و سرعت (۴.۷ برابر سریع‌تر) برتری معنادار است.",
    ])

    # =======================================================================
    # SLIDE 37 — SECTION DIVIDER 5 (CHAPTER 6)
    # =======================================================================
    build_section_divider(
        prs, 37, "05", "فصل ششم",
        "بحث، نتیجه‌گیری و پیشنهادها",
        "تلفیق یافته‌ها، پاسخ به `RQ1–RQ6`، تهدیدات اعتبار و افق‌های آتی",
        [
            "ماتریس جامع پاسخ به پرسش‌های شش‌گانه و نوآوری‌های اصلی رساله",
            "تحلیل شفاف تهدیدات اعتبار داخلی، خارجی و سازه",
            "انتشارات علمی (`ACM TAAS 2026`) و سه مسیر پژوهش‌های آینده",
        ],
        active_stage=5, timing="۰.۳ دقیقه | مجموع: ۴۷:۳۰",
        note_pts=["ورود به جمع‌بندی نهایی دفاع (حدود ۵ دقیقه)."],
    )

    # =======================================================================
    # SLIDE 38 — SYNTHESIS MATRIX: RQ1-RQ6 & 6 CORE INNOVATIONS
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "تلفیق یافته‌ها: پاسخ به `RQ1–RQ6` و نوآوری‌های شش‌گانه", "فصل ششم  |  ماتریس جمع‌بندی دستاوردها", 38, CORE_TOTAL, TOTAL_SLIDES)

    add_rtl_table(
        s, MARGIN_X, Inches(1.30), CONTENT_W, Inches(4.78),
        headers=["پرسش", "نوآوری متناظر", "راهکار تحلیلی / معماری", "شاهد تجربی شاخص"],
        rows=[
            ["**`RQ1`**", "نوآوری ۱: `RS-DRL`", "تزریق خوش‌بینی برنولی (`ρ = 0.30`) در بافر بازپخش", "`0.9905` در `DeltaIoTv1`؛ `+286.7%` مقدار `Q` غیربرخط"],
            ["**`RQ2`**", "نوآوری ۲ و ۴: تفکیک زمانی", "هم‌افزایی `r_env × r_smc` + عدم نیاز به بازآموزی در رانش", "ثبات در تداخل `44%` چرخه‌ها؛ انتقال بدون بازنویسی به `v2`"],
            ["**`RQ3`**", "نوآوری ۳: مقیاس `4,096`", "استنتاج `O(1)` جدا از یادگیری و `SG-OS` در مقیاس بالا", "`18,450` گام، پاداش `0.9912`، تأخیر **`0.22 ms`** (`−37.88%` اتلاف)"],
            ["**`RQ4`**", "یکپارچه‌سازی `UPPAAL-SMC`", "وارسی مدل آماری ناهمگام با کران چرنوف (`N_sim = 4,612`)", "`DeltaIoTv1` `TTS`: **`−17.94%`** اتلاف و **`−88.45%`** تأخیر (`p < 0.001`)"],
            ["**`RQ5`**", "نوآوری ۶: `CA-EPV` (`PG-ALR`)", "گزاره ۱ (`|N(a₀)| ≤ 2m+1`) + `TreeSHAP` + کامپایل `Numba`", "میانه **`0.489 ms`**، سقف **`0.977 ms`** (زیر `8.5 KB`)؛ `4.7×` سریع‌تر از `Shield`"],
            ["**`RQ6`**", "نوآوری ۵: `SG-OS` + گزاره ۲", "حاشیه بازیابی `M(s,a)` + `U_inc` + دروازه تنش محیطی", "`70.5%` بقا در `2,000` پرواز (vs. `65.0%` `Shield`)؛ کاهش **`31%`** پراکندگی"],
        ],
        col_widths_frac=[0.09, 0.22, 0.34, 0.35],
        highlight_rows=[4, 5],
        header_size=10.6, body_size=10.0, header_height_in=0.46, row_height_in=0.72,
    )

    add_takeaway_strip(s, "**درس‌آموخته اصلی مهندسی نرم‌افزار:** پیوند صوری **سنتز غیربرخط سیاست** با **اعتبارسنجی هرزمانی محدودشده به زیرفضای توضیح‌پذیر**، راه‌حل عملی سه‌گانه بلادرنگ است.",
                       top=Inches(6.28), height=Inches(0.56), fill=GOLD_SOFT, accent=GOLD, size_pt=11.4)
    set_notes(s, "۱.۸ دقیقه | مجموع: ۴۹:۱۸", [
        "این ماتریس تک‌نگاه تمام پرسش‌های پژوهش را به نوآوری، سازوکار و شاهد آماری متصل می‌کند.",
        "همه شش هدف فرعی و هر سه ضلع سه‌گانه برنامه‌ریزی بلادرنگ به‌صورت کامل و مستند پوشش داده شده‌اند.",
    ])

    # =======================================================================
    # SLIDE 39 — THREATS TO VALIDITY & FUTURE RESEARCH DIRECTIONS
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "تهدیدات اعتبار و سه مسیر پژوهشی آتی", "فصل ششم  |  محدودیت‌ها و چشم‌انداز آینده", 39, CORE_TOTAL, TOTAL_SLIDES)

    # Right column: Threats to Validity
    add_card(s, Inches(6.82), Inches(1.32), Inches(5.96), Inches(4.84),
             fill_color=WHITE, border_color=BORDER, accent_color=CRIMSON, accent_side="top")
    add_textbox(s, Inches(7.04), Inches(1.48), Inches(5.52), Inches(0.38),
                "محدودیت‌ها و تهدیدات اعتبار (`Threats to Validity`)",
                size_pt=14.5, color=CRIMSON, bold=True, align=PP_ALIGN.RIGHT)

    threats = [
        ("اعتبار داخلی", "حساسیت جزئی به فراپارامترهایی نظیر `σ_Δ` و `λ_tie` و تصادفی‌بودن باد/نویز ← مهارشده با `+30` اجرا، `2,000` پرواز و فواصل اطمینان `95%` بوت‌استرپ.", CRIMSON_SOFT, CRIMSON),
        ("اعتبار خارجی", "تمرکز بر فضاهای عمل گسسته (`DQN`) و حلقه تک‌عاملی ← ارزیابی دوگانه روی دو بستر کاملاً ناهمگون؛ تعمیم به هزاران گره نیازمند آزمون مستقل است.", GOLD_SOFT, GOLD),
        ("اعتبار سازه", "اندازه‌گیری بقای فیزیکی در شبیه‌ساز `6-DOF` (`DARTSim`) و نه پرواز سخت‌افزاری واقعی ← گام بعدی نیازمند آزمون روی پهپاد فیزیکی است.", BLUE_SOFT, BLUE),
    ]
    ty = Inches(2.00)
    for tname, tdesc, fc, ac in threats:
        add_card(s, Inches(7.04), ty, Inches(5.52), Inches(1.20), fill_color=fc,
                 border_color=BORDER, accent_color=ac, accent_side="right", accent_thickness=0.075)
        add_textbox(s, Inches(7.18), ty + Inches(0.08), Inches(5.20), Inches(0.28),
                    tname, size_pt=12.2, color=ac, bold=True, align=PP_ALIGN.RIGHT)
        add_textbox(s, Inches(7.18), ty + Inches(0.38), Inches(5.20), Inches(0.72),
                    tdesc, size_pt=10.6, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.24)
        ty += Inches(1.34)

    # Left column: 3 Future Horizons
    add_card(s, MARGIN_X, Inches(1.32), Inches(5.96), Inches(4.84),
             fill_color=WHITE, border_color=BORDER, accent_color=EMERALD, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.22), Inches(1.48), Inches(5.52), Inches(0.38),
                "سه مسیر پژوهشی آتی",
                size_pt=14.5, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)

    horizons = [
        ("۱. یادگیری تقویتی چندعاملی توزیع‌شده (`MAPPO`)", "گسترش `SG-OS` و `CA-EPV` به ناوگان‌های بزرگ و شبکه‌های ناهمگن با آموزش متمرکز و اجرای غیرمتمرکز برای حذف گلوگاه ارتباطی.", SAGE),
        ("۲. فضاهای عمل پیوسته با گواهی ایمنی (`SAC + CBF`)", "ترکیب الگوریتم‌های آکتور-کریتیک پیوسته با توابع مانع کنترلی هرزمانی (`Anytime CBF`) برای کنترل پیوسته سرعت، ارتفاع و زاویه پرواز.", SAGE),
        ("۳. یادگیری مادام‌العمر در پرواز (`Lifelong Learning`)", "بافر بازپخش وفقی برای مقابله با فراموشی فاجعه‌بار هنگام تغییر طولانی‌مدت شرایط جوی و تاکتیک‌های متخاصم در حین مأموریت.", SAGE),
    ]
    hy = Inches(2.00)
    for hname, hdesc, fc in horizons:
        add_card(s, MARGIN_X + Inches(0.22), hy, Inches(5.52), Inches(1.20), fill_color=fc,
                 border_color=BORDER, accent_color=EMERALD, accent_side="right", accent_thickness=0.075)
        add_textbox(s, MARGIN_X + Inches(0.36), hy + Inches(0.08), Inches(5.20), Inches(0.28),
                    hname, size_pt=11.9, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
        add_textbox(s, MARGIN_X + Inches(0.36), hy + Inches(0.38), Inches(5.20), Inches(0.72),
                    hdesc, size_pt=10.6, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.24)
        hy += Inches(1.34)

    add_takeaway_strip(s, "**ارزیابی واقع‌گرایانه:** شناسایی شفاف تهدیدات اعتبار، چارچوب معتبری برای استقرار صنعتی و پژوهش‌های آتی فراهم می‌کند.",
                       top=Inches(6.34), height=Inches(0.52), size_pt=11.5)
    set_notes(s, "۱.۴ دقیقه | مجموع: ۵۰:۴۲", [
        "سه دسته تهدیدات اعتبار (داخلی، خارجی و سازه) را با صداقت علمی مرور می‌کنیم تا مرز تعمیم‌پذیری نتایج روشن باشد.",
        "در ادامه سه افق توسعه کاملاً مشخص و عملیاتی (MAPPO، SAC+CBF و یادگیری مادام‌العمر) معرفی شده‌اند.",
    ])

    # =======================================================================
    # SLIDE 40 — PUBLICATIONS, FINAL TAKEAWAYS & THANK YOU / Q&A
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s, FOREST)
    add_rect(s, SLIDE_W - Inches(0.22), 0, Inches(0.22), SLIDE_H, fill_color=GOLD)
    add_rect(s, 0, 0, Inches(3.35), SLIDE_H, fill_color=EMERALD)
    add_rect(s, Inches(3.35), 0, Inches(0.035), SLIDE_H, fill_color=GOLD_LIGHT)

    # Left panel: TMU logo & thanks
    add_rect(s, Inches(0.62), Inches(1.85), Inches(2.10), Inches(2.42),
             fill_color=WHITE, line_color=GOLD_LIGHT, line_pt=1.3, rounded=True, radius=0.06)
    add_image_contain(s, IMGS / "logo.jpg", Inches(0.70), Inches(1.93), Inches(1.94), Inches(2.26), frame=False)
    add_textbox(s, Inches(0.35), Inches(4.55), Inches(2.65), Inches(1.2),
                "دانشگاه تربیت مدرس\nدانشکده مهندسی برق و کامپیوتر\n\n**علیرضا کاویانی‌فر**\nبهمن ۱۴۰۵",
                size_pt=12, color=WHITE, align=PP_ALIGN.CENTER, line_spacing=1.38, bold_color=GOLD_LIGHT)

    # Right main closing content
    add_pill(s, Inches(9.50), Inches(0.88), Inches(3.05), Inches(0.40),
             "جمع‌بندی نهایی و انتشارات", fill_color=EMERALD, text_color=GOLD_LIGHT,
             border_color=GOLD_LIGHT, size_pt=11.5, bold=True)

    # Publication card (Persian heading + separate strict-LTR English citation!)
    add_card(s, Inches(4.05), Inches(1.42), Inches(8.50), Inches(1.56),
             fill_color=EMERALD,
             border_color=GOLD_LIGHT, accent_color=GOLD, accent_side="right", accent_thickness=0.09, line_pt=1.1)
    add_textbox(s, Inches(4.28), Inches(1.52), Inches(8.02), Inches(0.36),
                "**مقاله پژوهشی منتشرشده در مجله بین‌المللی (`ACM / Q1`):**",
                size_pt=12.0, color=GOLD_LIGHT, bold=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    add_textbox(s, Inches(4.28), Inches(1.90), Inches(8.02), Inches(0.96),
                "A. Kavianifar and S. Jalili, **\"RS-DRL: Managing Uncertainty in Self-Adaptive Systems Based on a Novel Continuous Deep Reinforcement Learning Method\"**\nACM Transactions on Autonomous and Adaptive Systems (TAAS), Vol. 21, No. 3, pp. 1–35, **2026**.",
                size_pt=11.2, color=WHITE, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.34, rtl=False, bold_color=GOLD_LIGHT)

    # 3 crisp closing takeaways
    add_bullets(s, Inches(4.15), Inches(3.18), Inches(8.40), Inches(1.92), [
        "**خروج خودکار از بهینه محلی** با شکل‌دهی تصادفی پاداش (`RS-DRL`) و `UPPAAL-SMC` ناهمگام.",
        "**مهار `90.98%` داده شکست و شکاف واقعیت:** **`70.5%` بقا** در `2,000` پرواز `DARTSim` (vs. `65.0%` فیلتر).",
        "**رعایت قطعی مهلت سخت:** میانه **`0.489 ms`** (سقف `0.977 ms`)، `O(m·K)` و کاهش **`37.88%`** اتلاف در `DeltaIoTv2`.",
    ], size_pt=12.8, color=MUTED_LIGHT, bullet_char="✓", bullet_color=GOLD_LIGHT,
                space_after_pt=10, line_spacing=1.28, bold_color=WHITE)

    add_rect(s, Inches(7.70), Inches(5.26), Inches(4.85), Inches(0.03), fill_color=GOLD)

    add_textbox(s, Inches(4.05), Inches(5.42), Inches(8.50), Inches(0.88),
                "با سپاس از توجه و همراهی شما",
                size_pt=34, color=WHITE, bold=True, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    add_textbox(s, Inches(4.05), Inches(6.28), Inches(8.50), Inches(0.42),
                "آماده شنیدن پرسش‌ها، نقدها و دیدگاه‌های ارزشمند هیأت محترم داوران هستم  |  **اسلایدهای پشتیبان: `B1` تا `B6`**",
                size_pt=12.5, color=GOLD_LIGHT, align=PP_ALIGN.RIGHT, bold_color=WHITE)

    add_rect(s, 0, SLIDE_H - Inches(0.055), SLIDE_W, Inches(0.055), fill_color=GOLD)
    add_fade_transition(s)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۵۲:۱۲", [
        "مرور کوتاه انتشار اصلی رساله در مجله ACM TAAS سال ۲۰۲۶ و سه دستاورد ماندگار.",
        "سپاس از استاد راهنما، استادان مشاور و هیأت محترم داوران؛ اعلام آمادگی برای جلسه پرسش و پاسخ.",
        "پس از این اسلاید، ۶ اسلاید پشتیبان (B1 تا B6) برای پاسخ دقیق به پرسش‌های فنی آماده است.",
    ])

    # =======================================================================
    # BACKUP B1 (SLIDE 41) — HYPERPARAMETER CATALOG
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پیوست `B1`: فهرست کامل فراپارامترهای آموزش و الگوها", "اسلاید پشتیبان پرسش و پاسخ  |  جداول ۵-۵ و ۵-۶", 41, CORE_TOTAL, TOTAL_SLIDES, is_backup=True)

    add_textbox(s, Inches(7.00), Inches(1.26), Inches(5.78), Inches(0.28),
                "**شبکه‌های پایه `DQN` (جدول ۵-۵):**", size_pt=11.5, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, Inches(7.00), Inches(1.58), Inches(5.78), Inches(4.56),
        headers=["فراپارامتر", "`DARTSim`", "`DeltaIoT`"],
        rows=[
            ["ساختار شبکه", "`MLP 2×64, ReLU`", "`MLP 2×128, ReLU`"],
            ["بهینه‌ساز / نرخ یادگیری", "`Adam, η = 10⁻³`", "`Adam, η = 10⁻³`"],
            ["کاهش `ε-greedy`", "`1.0 → 0.05` (۲۰٪ اول)", "`1.0 → 0.05` (۲۰٪ اول)"],
            ["ضریب تنزیل (`γ`)", "`0.99`", "`0.99`"],
            ["اندازه دسته داده (`B`)", "`64` (تا `256` هم‌روندی)", "`64`"],
            ["همگام‌سازی شبکه هدف", "هر `500` گام", "هر `200` گام"],
            ["ظرفیت بافر بازپخش", "`30,000` گذار", "`20,000` گذار"],
        ],
        col_widths_frac=[0.38, 0.31, 0.31],
        header_size=10.4, body_size=10.0, header_height_in=0.44, row_height_in=0.58,
    )

    add_textbox(s, MARGIN_X, Inches(1.26), Inches(6.22), Inches(0.28),
                "**الگوهای `MU-RS-DRL`، `CM-RS-DRL` و `PG-ALR` (جدول ۵-۶):**", size_pt=11.5, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, MARGIN_X, Inches(1.58), Inches(6.22), Inches(4.56),
        headers=["فراپارامتر", "مقدار", "نقش فنی"],
        rows=[
            ["`ρ_base / ρ`", "`0.65 / 0.30`", "بیشینه احتمال شکل‌دهی"],
            ["`α / σ_Δ`", "`2.0 / 0.05`", "توان نقض و مقیاس انحراف"],
            ["`β / γ_u`", "`1.0 / 0.40`", "مشوق مطلوبیت و وزن موازنه"],
            ["`r_base^MU / μ`", "`0.30 / 0.40`", "پاداش پویا `∈ [0.30, 0.70]`"],
            ["`τ / 1−τ`", "`0.80 / 0.20`", "آستانه انطباق و نرمال‌سازی"],
            ["`λ_margin / λ_util`", "`0.30 / 0.30`", "ضرایب بافر اطمینان `CM`"],
            ["`Top-m / δ`", "`m = 3, δ ≤ 1`", "ابعاد `TreeSHAP` و همسایگی"],
            ["`λ_tie / ε_threshold`", "`0.05 / 0.60`", "رفع تساوی و آستانه دروازه تنش"],
        ],
        col_widths_frac=[0.30, 0.24, 0.46],
        header_size=10.2, body_size=9.7, header_height_in=0.44, row_height_in=0.51,
    )

    add_takeaway_strip(s, "همه آزمایش‌ها روی مقادیر ثابت جدول بالا و بدون تنظیم ویژه به ازای هر سناریوی تکی اجرا شده‌اند.", top=Inches(6.34), height=Inches(0.50), size_pt=11.0)
    set_notes(s, "اسلاید پشتیبان", ["مرجع کامل فراپارامترهای شبکه‌های عصبی و الگوهای SG-OS و CA-EPV برای پاسخ به پرسش‌های بازتولیدپذیری."])

    # =======================================================================
    # BACKUP B2 (SLIDE 42) — FULL DELTAIOTV1 & V1.1 MINIMIZATION TABLES
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پیوست `B2`: نتایج کامل کمینه‌سازی `DeltaIoTv1` و `DeltaIoTv1.1`", "اسلاید پشتیبان پرسش و پاسخ  |  جداول ۵-۷ و ۵-۸", 42, CORE_TOTAL, TOTAL_SLIDES, is_backup=True)

    add_textbox(s, MARGIN_X, Inches(1.26), CONTENT_W, Inches(0.28),
                "**۱. `DeltaIoTv1` (`15` گره، `216` گزینه) — پاداش مجانبی (↑) / گام تا آستانه (↓):**", size_pt=11.4, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, MARGIN_X, Inches(1.58), CONTENT_W, Inches(1.94),
        headers=["روش", "چندهدفه (مجانبی / گام)", "مصرف انرژی (مجانبی / گام)", "اتلاف بسته (مجانبی / گام)", "تأخیر (مجانبی / گام)"],
        rows=[
            ["**`RS-DRL`**", "**`0.9905 / 2,266`**", "**`0.9756 / 2,310`**", "**`0.9850 / 2,290`**", "**`0.9964 / 2,280`**"],
            ["`RS-DRL-HER`", "`0.6120 / —`", "`0.5810 / —`", "`0.5230 / —`", "`0.5940 / —`"],
            ["`RS-DRL-SoftHER`", "`0.4910 / —`", "`0.3920 / —`", "`0.4410 / —`", "`0.4650 / —`"],
            ["`DQN` پایه", "`0.4630 / —`", "`0.4100 / —`", "`0.3820 / —`", "`0.4210 / —`"],
        ],
        col_widths_frac=[0.20, 0.20, 0.20, 0.20, 0.20],
        highlight_rows=[0],
        header_size=10.0, body_size=9.9, header_height_in=0.40, row_height_in=0.38,
    )

    add_textbox(s, MARGIN_X, Inches(3.84), CONTENT_W, Inches(0.28),
                "**۲. `DeltaIoTv1.1` (`16` گره، `1,296` گزینه — `6×` بزرگ‌تر) — پاداش مجانبی (↑) / گام تا آستانه (↓):**", size_pt=11.4, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_rtl_table(
        s, MARGIN_X, Inches(4.16), CONTENT_W, Inches(1.94),
        headers=["روش", "چندهدفه (مجانبی / گام)", "مصرف انرژی (مجانبی / گام)", "اتلاف بسته (مجانبی / گام)", "تأخیر (مجانبی / گام)"],
        rows=[
            ["**`RS-DRL`**", "**`0.8983 / 19,296`**", "**`0.9301 / 19,450`**", "**`0.9129 / 19,380`**", "**`0.9021 / 19,410`**"],
            ["`RS-DRL-HER`", "`0.5410 / —`", "`0.5120 / —`", "`0.4810 / —`", "`0.5030 / —`"],
            ["`RS-DRL-SoftHER`", "`0.4520 / —`", "`0.3610 / —`", "`0.4020 / —`", "`0.4110 / —`"],
            ["`DQN` پایه", "`0.4200 / —`", "`0.3800 / —`", "`0.3510 / —`", "`0.3720 / —`"],
        ],
        col_widths_frac=[0.20, 0.20, 0.20, 0.20, 0.20],
        highlight_rows=[0],
        header_size=10.0, body_size=9.9, header_height_in=0.40, row_height_in=0.38,
    )

    add_takeaway_strip(s, "افزایش ۶ برابری فضا (`216 → 1,296`)، پایداری همگرایی را حفظ می‌کند و فقط تعداد گام‌ها را به‌طور زیرخطی/چندجمله‌ای افزایش می‌دهد.", top=Inches(6.34), height=Inches(0.50), size_pt=11.0)
    set_notes(s, "اسلاید پشتیبان", ["جداول کامل ۵-۷ و ۵-۸ رساله برای مقایسه دقیق در اهداف چهارگانه."])

    # =======================================================================
    # BACKUP B3 (SLIDE 43) — PROOF SKETCH: PROP. 1 & PROP. 2 INEQUALITIES
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پیوست `B3`: خلاصه اثبات ریاضی گزاره‌های ۱ و ۲", "اسلاید پشتیبان پرسش و پاسخ  |  بخش ۴-۷-۲ و ۴-۷-۳", 43, CORE_TOTAL, TOTAL_SLIDES, is_backup=True)

    add_card(s, MARGIN_X, Inches(1.30), CONTENT_W, Inches(2.00), fill_color=WHITE, border_color=BORDER,
             accent_color=EMERALD, accent_side="right", accent_thickness=0.08)
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(6.05), Inches(1.42), Inches(5.75), Inches(1.76),
                "**خلاصه اثبات گزاره ۱ (`|N(a₀)| ≤ 2m + 1`):**\n• تنها `m` بعد `j ∈ Top-m(I_XAI)` اجازه تغییر دارند؛ سایر ابعاد ثابت می‌مانند.\n• شرط نُرم `L₁` (`Σ |[a]_j − [a₀]_j| ≤ 1`) حداکثر یک تغییر `±1` در هر بعد مجاز می‌گذارد.\n• بنابراین تعداد کاندیداها = `1` (خود `a₀`) + حداکثر `2` همسایه به ازای هر بعد = **`2m + 1`**.\n• با `K` قید، شمار ارزیابی‌ها `≤ (2m+1)·K = O(m·K)` (مستقل از `d_A`).",
                size_pt=11.2, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.28, bold_color=FOREST)
    add_equation(s, EQS / "eq_shap_importance.png", MARGIN_X + Inches(0.24), Inches(1.46), Inches(5.75), Inches(0.76), max_scale_h_in=0.66)
    add_equation(s, EQS / "eq_prop1_bound.png", MARGIN_X + Inches(0.24), Inches(2.32), Inches(5.75), Inches(0.76), max_scale_h_in=0.66)

    add_card(s, MARGIN_X, Inches(3.50), CONTENT_W, Inches(2.68), fill_color=GOLD_SOFT, border_color=GOLD,
             accent_color=GOLD, accent_side="right", accent_thickness=0.08)
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(5.65), Inches(3.64), Inches(5.35), Inches(2.40),
                "**خلاصه اثبات گزاره ۲ (۴ گام کلیدی):**\n**۱. لم شمول:** با قرار دادن گام صفر، همیشه `a₀ ∈ N(a₀)`.\n**۲. عدم تضعیف جانشین:** اگر `I_sat(s, a₀) = 1` آنگاه `a₀ ∈ N_sat ≠ ∅`؛ پس `argmax` روی `N_sat` همواره `I_sat(s, a*) = 1` و `J_gate(a*) ≥ J_gate(a₀)` دارد.\n**۳. کران فیزیکی (خطای `ε_max`):** با `|M_k − M*_k| ≤ ε_max`، خطای بدترین حالت در شاخه سازگار دقیقاً `−ε_max` است.\n**۴. انحراف شدید و شاخه پشتیبان:** برای `Δ_min(a₀) < −2ε_max` بهبود اکید قطعی است و در `N_sat = ∅` میانگین افت حداکثر `2ε_max` است.",
                size_pt=10.9, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.28, bold_color=FOREST)
    add_equation(s, EQS / "eq_proof_steps.png", MARGIN_X + Inches(0.24), Inches(3.72), Inches(6.15), Inches(2.24), max_scale_h_in=2.10)

    add_takeaway_strip(s, "تمام نامساوی‌ها با `sup |M_k(s,a) − M*_k(s,a)| ≤ ε_max` برقرار بوده و به فرض توزیع خاص خطای مدل جانشین وابسته نیستند.", top=Inches(6.36), height=Inches(0.50), size_pt=11.0)
    set_notes(s, "اسلاید پشتیبان", ["مراحل اصلی اثبات گزاره‌های ۱ و ۲ در صورت پرسش‌های نظری از سوی داوران ریاضی/الگوریتم."])

    # =======================================================================
    # BACKUP B4 (SLIDE 44) — UNCOMPILED PYTHON VS COMPILED & BREAK-EVEN
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پیوست `B4`: مقایسه نسخه پایتون بدون کامپایل و تحلیل نقطه سربه‌سر", "اسلاید پشتیبان پرسش و پاسخ  |  جدول ۵-۱۸ و شکل ۵-۱۵", 44, CORE_TOTAL, TOTAL_SLIDES, is_backup=True)

    add_image_contain(s, FIGS / "figure_rq4_overhead_tradeoff.png", MARGIN_X, Inches(1.28), Inches(6.25), Inches(4.84),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    add_rtl_table(
        s, Inches(7.04), Inches(1.28), Inches(5.74), Inches(4.84),
        headers=["روش (پایتون / بدون کامپایل)", "میانه (ms)", "صدک ۹۵ (ms)", "نسبت به مبنا"],
        rows=[
            ["`MU-RS-DRL` (`PyTorch`)", "`0.175`", "`0.348`", "`1.3×`"],
            ["چهار روش `PyTorch` پایه", "`0.46–0.58`", "`0.87–0.89`", "`3.3–4.2×`"],
            ["`Random Search` (پایتون)", "`19.49`", "`32.02`", "`140×`"],
            ["`Shielded RS-DRL` (پایتون)", "`133.21`", "`151.15`", "`956×`"],
            ["`RS-DRL+` کامل (پایتون)", "`241.74`", "`265.22`", "`1,734×`"],
            ["`XDA-II` (پایتون)", "`512.77`", "`1,076.2`", "`3,678×`"],
            ["`NSGA-III`", "`>100,000`", "`>100,000`", "`>717,000×`"],
            ["`FITEST`", "`133,950`", "`185,400`", "`960,904×`"],
        ],
        col_widths_frac=[0.39, 0.20, 0.20, 0.21],
        highlight_rows=[0],
        warn_rows=[6, 7],
        header_size=9.7, body_size=9.6, header_height_in=0.42, row_height_in=0.55,
    )

    add_takeaway_strip(s, "**نقش کلیدی کامپایل (`Numba + TorchScript`):** حذف سربار حلقه پایتون، تأخیر `RS-DRL+` را حدود **۵۰۰ برابر** کاهش داد (`241.7 ms → 0.489 ms`).", top=Inches(6.34), height=Inches(0.50), size_pt=11.0)
    set_notes(s, "اسلاید پشتیبان", ["در نسخه پایتون بدون کامپایل، سربار فراخوانی تکی مدل‌های درختی scikit-learn گلوگاه بود؛ کامپایل با Numba و TorchScript آن را به ۰.۴۸۹ میلی‌ثانیه رساند."])

    # =======================================================================
    # BACKUP B5 (SLIDE 45) — FULL PAIRWISE STATISTICAL MATRIX
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پیوست `B5`: ماتریس کامل آزمون‌های مک‌نمار و ویلکاکسون (`DARTSim`)", "اسلاید پشتیبان پرسش و پاسخ  |  جدول ۵-۲۱ (`N = 200`)", 45, CORE_TOTAL, TOTAL_SLIDES, is_backup=True)

    add_rtl_table(
        s, MARGIN_X, Inches(1.32), CONTENT_W, Inches(4.82),
        headers=["مقایسه زوجی (`N = 200`، `v3`)", "`p` مک‌نمار (انطباق جانشین)", "`Â₁₂` (انطباق)", "`p` ویلکاکسون (`d_norm`)", "`Â₁₂` (`d_norm`)"],
        rows=[
            ["`RS-DRL+ vs. MU-RS-DRL`", "`7.81 × 10⁻³`", "`0.520`", "`0.0469`", "`0.507`"],
            ["`RS-DRL+ vs. RS-DRL`", "**`9.77 × 10⁻⁴`**", "`0.527`", "**`5.03 × 10⁻⁶`**", "**`0.730`** (متوسط-بزرگ)"],
            ["`RS-DRL+ vs. Baseline DQN`", "`0.0313`", "`0.515`", "**`7.59 × 10⁻⁶`**", "`0.606` (کوچک)"],
            ["`RS-DRL+ vs. CPQ`", "`0.0313`", "`0.515`", "**`8.70 × 10⁻¹⁶`**", "**`0.719`** (متوسط-بزرگ)"],
            ["`RS-DRL+ vs. COptiDICE`", "**`3.05 × 10⁻⁵`**", "`0.540`", "**`9.17 × 10⁻²⁷`**", "**`0.852`** (بزرگ)"],
            ["`RS-DRL+ vs. Shielded RS-DRL`", "`0.1250`", "`0.490`", "**`1.84 × 10⁻⁴`**", "`0.576` (کوچک)"],
            ["`RS-DRL+ vs. FITEST`", "**`2.15 × 10⁻³³`**", "**`0.863`** (بزرگ)", "**`1.05 × 10⁻²⁸`**", "**`0.837`** (بزرگ)"],
            ["`RS-DRL+ vs. Random Search`", "**`1.30 × 10⁻³³`**", "**`0.865`** (بزرگ)", "**`5.96 × 10⁻⁹`**", "**`0.701`** (متوسط)"],
            ["`MU-RS-DRL vs. RS-DRL`", "`0.3173`", "`0.508`", "**`2.37 × 10⁻¹⁰`**", "**`0.690`** (متوسط)"],
        ],
        col_widths_frac=[0.28, 0.19, 0.15, 0.19, 0.19],
        highlight_rows=[1, 4, 6],
        header_size=10.1, body_size=9.7, header_height_in=0.44, row_height_in=0.48,
    )

    add_takeaway_strip(s, "تمامی مقادیر `p` در `RQ6` و `RQ2` با تصحیح هولم-بونفرونی در سطح معناداری `α = 0.05` بررسی و مستند شده‌اند.", top=Inches(6.34), height=Inches(0.50), size_pt=11.0)
    set_notes(s, "اسلاید پشتیبان", ["ماتریس کامل جدول ۵-۲۱ رساله برای بررسی دقیق هر جفت الگوریتم."])

    # =======================================================================
    # BACKUP B6 (SLIDE 46) — DARTSIM SCENARIO MAPS & DOCKER REPRODUCTION
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پیوست `B6`: نقشه‌های سناریوی `DARTSim` و پکیج بازتولید `Docker`", "اسلاید پشتیبان پرسش و پاسخ  |  شکل ۲-۵ و پیوست د", 46, CORE_TOTAL, TOTAL_SLIDES, is_backup=True)

    add_image_contain(s, FIGS / "dartsim_scenarios.png", MARGIN_X, Inches(1.28), CONTENT_W, Inches(3.26),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    modules = [
        ("هسته الگوریتمی", "پیاده‌سازی ماژولار `RS-DRL`، `MU-RS-DRL`، `CM-RS-DRL` و `PG-ALR` در `PyTorch` + `Numba`", EMERALD),
        ("اتصال `DeltaIoT`", "واسط سوکت و مدل صوری `UPPAAL-SMC` برای نسخه‌های `v1`، `v1.1` و `v2` (`4,096`)", BLUE),
        ("اتصال `DARTSim`", "آداپتور `OfflineDARTSimEnv` + اجرای حلقه‌بسته `C++ 6-DOF` در ۲۰۰ سناریو", GOLD),
        ("تحلیل آماری و `Docker`", "کانتینر مستقل با اسکریپت‌های آزمون ویلکاکسون، مک‌نمار و رسم خودکار نمودارها", FOREST),
    ]
    mw, mgap = Inches(2.89), Inches(0.224)
    mx0 = SLIDE_W - MARGIN_X - mw
    for i, (mt, md, col) in enumerate(modules):
        x = mx0 - i * (mw + mgap)
        add_card(s, x, Inches(4.78), mw, Inches(1.38), fill_color=WHITE, border_color=BORDER,
                 accent_color=col, accent_side="top", accent_thickness=0.07)
        add_textbox(s, x + Inches(0.14), Inches(4.92), mw - Inches(0.28), Inches(0.32),
                    mt, size_pt=12.0, color=col, bold=True, align=PP_ALIGN.RIGHT)
        add_textbox(s, x + Inches(0.14), Inches(5.26), mw - Inches(0.28), Inches(0.80),
                    md, size_pt=10.2, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.24)

    add_takeaway_strip(s, "تمامی آزمایش‌ها، وزن‌های مدل و اسکریپت‌های آزمون آماری در یک پکیج بازتولید مبتنی بر `Docker` بسته‌بندی شده‌اند (پیوست د رساله).", top=Inches(6.34), height=Inches(0.50), size_pt=11.0)
    set_notes(s, "اسلاید پشتیبان", ["مقایسه سه سناریوی پایه، متوسط و سخت DARTSim از نظر تراکم تهدید و پیچیدگی مسیر، همراه با ساختار مخزن بازتولید."])
