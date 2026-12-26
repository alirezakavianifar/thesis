# -*- coding: utf-8 -*-
"""Slides 1-25: Opening, Ch. 1, Ch. 2, Ch. 3, and Ch. 4 (Theory & Architecture)."""

from __future__ import annotations

from pathlib import Path
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches

from deck_helpers import (
    BLUE, BLUE_BORDER, BLUE_SOFT, BORDER, CANVAS, CONTENT_W, CRIMSON,
    CRIMSON_BORDER, CRIMSON_SOFT, EMERALD, EMERALD_MID, FOREST, GOLD,
    GOLD_BORDER, GOLD_LIGHT, GOLD_SOFT, INK, MARGIN_X, MUTED, MUTED_LIGHT,
    SAGE, SAGE_DEEP, SLIDE_H, SLIDE_W, WHITE,
    add_bullets, add_card, add_equation, add_fade_transition,
    add_image_contain, add_ooxml_fade_sequence, add_pill, add_rect, add_rtl_table,
    add_takeaway_strip, add_textbox, add_video_contain, apply_content_chrome, fa_num, set_notes,
    set_slide_bg,
)

ROOT = Path(__file__).resolve().parent.parent
FIGS = ROOT / "figures"
IMGS = ROOT / "Images"
EQS = Path(__file__).resolve().parent / "assets" / "equations"
ANIMS = Path(__file__).resolve().parent / "assets" / "animations"

CORE_TOTAL = 40
TOTAL_SLIDES = 46


def build_section_divider(prs, slide_idx: int, act_num: str, chapter_label: str,
                          title: str, subtitle: str, bullets: list[str],
                          active_stage: int, timing: str, note_pts: list[str]):
    """Dark forest emerald section divider with chapter watermark & roadmap strip."""
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(slide, FOREST)

    # Subtle right vertical gold spine & architectural geometric accent
    add_rect(slide, SLIDE_W - Inches(0.18), 0, Inches(0.18), SLIDE_H, fill_color=GOLD)
    add_rect(slide, 0, 0, Inches(3.25), SLIDE_H, fill_color=EMERALD)
    # Subtle thin gold seam between emerald panel and forest canvas
    add_rect(slide, Inches(3.25), 0, Inches(0.03), SLIDE_H, fill_color=GOLD_LIGHT)

    # Giant subtle section watermark inside left emerald panel
    add_textbox(slide, Inches(0.25), Inches(1.55), Inches(2.75), Inches(2.6),
                act_num, size_pt=120, color=GOLD_LIGHT, bold=True,
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=0.95, rtl=False)
    add_textbox(slide, Inches(0.35), Inches(4.15), Inches(2.55), Inches(0.8),
                chapter_label, size_pt=15, color=MUTED_LIGHT, bold=True,
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.TOP, line_spacing=1.2)

    # Right main heading block
    add_pill(slide, Inches(9.55), Inches(1.65), Inches(2.75), Inches(0.40),
             chapter_label, fill_color=EMERALD, text_color=GOLD_LIGHT,
             border_color=GOLD_LIGHT, size_pt=11.5, bold=True)
    add_textbox(slide, Inches(3.85), Inches(2.25), Inches(8.45), Inches(1.25),
                title, size_pt=34, color=WHITE, bold=True,
                align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.18)
    add_textbox(slide, Inches(3.85), Inches(3.52), Inches(8.45), Inches(0.65),
                subtitle, size_pt=16, color=GOLD_LIGHT, bold=False,
                align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.TOP, line_spacing=1.25)
    add_rect(slide, Inches(8.25), Inches(4.28), Inches(4.05), Inches(0.03), fill_color=GOLD)

    add_bullets(slide, Inches(4.25), Inches(4.52), Inches(8.05), Inches(1.75),
                bullets, size_pt=14, color=MUTED_LIGHT, bullet_char="◆",
                bullet_color=GOLD_LIGHT, space_after_pt=8, line_spacing=1.25,
                bold_color=WHITE)

    # Stage progress strip at bottom (5 acts, right-to-left)
    stages = ["کلیات", "فصل ۲: مبانی", "فصل ۳: پیشینه", "فصل ۴: روش و معماری", "فصل ۵: ارزیابی", "فصل ۶: جمع‌بندی"]
    sw = Inches(1.38)
    gap = Inches(0.08)
    start_x = Inches(12.30) - sw
    for i, lbl in enumerate(stages):
        x = start_x - i * (sw + gap)
        is_cur = (i == active_stage)
        is_done = (i < active_stage)
        fill = GOLD if is_cur else (EMERALD_MID if is_done else EMERALD)
        tc = FOREST if is_cur else (WHITE if is_done else MUTED_LIGHT)
        add_pill(slide, x, Inches(6.62), sw, Inches(0.36), lbl,
                 fill_color=fill, text_color=tc,
                 border_color=GOLD_LIGHT if is_cur else None,
                 size_pt=9.5, bold=is_cur)

    # Progress bar on very bottom
    add_rect(slide, 0, SLIDE_H - Inches(0.055), SLIDE_W, Inches(0.055), fill_color=EMERALD)
    bar_w = int(SLIDE_W * (slide_idx / CORE_TOTAL))
    add_rect(slide, SLIDE_W - bar_w, SLIDE_H - Inches(0.055), bar_w, Inches(0.055), fill_color=GOLD)
    add_fade_transition(slide)
    set_notes(slide, timing, note_pts)
    return slide


def build_part1(prs, anim_mode: str = "static", autoplay: bool = False) -> None:
    use_anim = anim_mode != "static"
    use_extended = anim_mode == "extended"
    # =======================================================================
    # SLIDE 1 — HERO COVER SLIDE
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_bg(s, FOREST)

    # Architectural accent bands
    add_rect(s, SLIDE_W - Inches(0.22), 0, Inches(0.22), SLIDE_H, fill_color=GOLD)
    add_rect(s, 0, 0, Inches(3.55), SLIDE_H, fill_color=EMERALD)
    add_rect(s, Inches(3.55), 0, Inches(0.035), SLIDE_H, fill_color=GOLD_LIGHT)

    # Subtle decorative geometric rings/rects in left emerald panel
    add_rect(s, Inches(0.35), Inches(0.35), Inches(2.85), Inches(6.80),
             fill_color=None, line_color=EMERALD_MID, line_pt=1.0, rounded=True, radius=0.04)

    # TMU Logo on crisp white rounded badge
    add_rect(s, Inches(0.68), Inches(1.50), Inches(2.20), Inches(2.55),
             fill_color=WHITE, line_color=GOLD_LIGHT, line_pt=1.4, rounded=True, radius=0.06)
    add_image_contain(s, IMGS / "logo.jpg", Inches(0.76), Inches(1.58), Inches(2.04), Inches(2.39), frame=False)

    add_textbox(s, Inches(0.45), Inches(4.32), Inches(2.65), Inches(0.85),
                "دانشگاه تربیت مدرس\nدانشکده مهندسی برق و کامپیوتر\nگروه هوش مصنوعی و رباتیکز",
                size_pt=12.5, color=WHITE, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.38)
    add_rect(s, Inches(1.05), Inches(5.36), Inches(1.45), Inches(0.025), fill_color=GOLD_LIGHT)
    add_textbox(s, Inches(0.45), Inches(5.54), Inches(2.65), Inches(0.80),
                "مهندسی کامپیوتر\nگرایش مهندسی نرم‌افزار\n**بهمن ۱۴۰۵**",
                size_pt=12, color=MUTED_LIGHT, align=PP_ALIGN.CENTER, line_spacing=1.38,
                bold_color=GOLD_LIGHT)

    # Right main title block
    add_pill(s, Inches(9.45), Inches(1.12), Inches(3.15), Inches(0.42),
             "جلسه دفاع از رساله دکتری",
             fill_color=EMERALD, text_color=GOLD_LIGHT, border_color=GOLD_LIGHT,
             size_pt=12.5, bold=True)

    add_textbox(s, Inches(4.15), Inches(1.78), Inches(8.45), Inches(1.90),
                "یادگیری تقویتی عمیق با شکل‌دهی تصادفی پاداش\nبرای مدیریت عدم قطعیت\nدر سیستم‌های خودوفق",
                size_pt=30, color=WHITE, bold=True, align=PP_ALIGN.RIGHT,
                anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.26)

    add_rect(s, Inches(8.35), Inches(3.84), Inches(4.25), Inches(0.038), fill_color=GOLD)

    add_textbox(s, Inches(4.15), Inches(4.04), Inches(8.45), Inches(0.75),
                "Randomized Reward-Shaped Deep Reinforcement Learning\nfor Managing Uncertainty in Self-Adaptive Systems",
                size_pt=13.5, color=GOLD_LIGHT, bold=False, italic=True,
                align=PP_ALIGN.RIGHT, line_spacing=1.28, rtl=False)

    # Metadata block (Candidate, Supervisor, Advisors)
    meta_top = Inches(5.12)
    add_rect(s, Inches(4.15), meta_top, Inches(8.45), Inches(1.72),
             fill_color=EMERALD, line_color=EMERALD_MID, line_pt=1.0, rounded=True, radius=0.04)
    add_rect(s, Inches(12.52), meta_top, Inches(0.08), Inches(1.72), fill_color=GOLD)

    add_textbox(s, Inches(8.55), meta_top + Inches(0.20), Inches(3.80), Inches(1.30),
                "**پژوهشگر:**  علیرضا کاویانی‌فر\n**استاد راهنما:**  دکتر سعید جلیلی\n**تاریخ دفاع:**  بهمن ۱۴۰۵  (`Feb 2027`)",
                size_pt=13.5, color=WHITE, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.55, bold_color=GOLD_LIGHT)
    add_rect(s, Inches(8.32), meta_top + Inches(0.26), Inches(0.015), Inches(1.20), fill_color=EMERALD_MID)
    add_textbox(s, Inches(4.35), meta_top + Inches(0.20), Inches(3.82), Inches(1.30),
                "**استادان مشاور:**\nدکتر فواد قادری\nدکتر نصراله مقدم چرکری",
                size_pt=13, color=MUTED_LIGHT, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.52, bold_color=GOLD_LIGHT)

    add_fade_transition(s)
    set_notes(s, "۰.۵ دقیقه | مجموع: ۰۰:۳۰", [
        "با سلام و احترام خدمت اعضای محترم هیأت داوران، استاد راهنما جناب آقای دکتر جلیلی و استادان مشاور گرامی.",
        "این رساله چارچوبی دوسطحی مبتنی بر یادگیری تقویتی عمیق (روش RS-DRL و معماری دوسطحی RS-DRL+) برای مدیریت عدم قطعیت در سیستم‌های خودوفق ارائه می‌دهد.",
        "زمان کل ارائه حدود ۵۰ تا ۵۲ دقیقه است و اسلایدهای پشتیبان نیز در انتهای فایل برای جلسه پرسش و پاسخ آماده شده‌اند.",
    ])

    # =======================================================================
    # SLIDE 2 — DEFENSE ROADMAP & TIME BUDGET
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "نقشه راه دفاع و زمان‌بندی ارائه (حدود ۵۲ دقیقه)", "ساختار ارائه  |  مرور کلان", 2, CORE_TOTAL, TOTAL_SLIDES)

    acts = [
        ("۱", "کلیات و بیان مسئله", "فصل ۱  |  ۶.۵ دقیقه",
         ["انگیزه و حلقه `MAPE-K`", "سه‌گانه برنامه‌ریزی بلادرنگ", "پرسش‌های `RQ1–RQ6`"], FOREST, GOLD),
        ("۲", "مبانی نظری و بسترها", "فصل ۲  |  ۶.۰ دقیقه",
         ["فرمول‌بندی `MDP` و ان‌پی-سختی", "بستر `DeltaIoT` (تا `4,096`)", "بستر `DARTSim` (`6-DOF`)"], EMERALD, GOLD),
        ("۳", "پیشینه و شکاف پژوهشی", "فصل ۳  |  ۳.۵ دقیقه",
         ["رده‌بندی پنج محور پیشینه", "مقایسه تطبیقی روش‌ها", "شکاف پژوهشی سه‌گانه"], BLUE, BLUE),
        ("۴", "روش و معماری دوسطحی", "فصل ۴  |  ۱۵.۵ دقیقه",
         ["سطح ۱: `RS-DRL` و `UPPAAL-SMC`", "سطح ۲: `SG-OS` و `CA-EPV`", "اثبات گزاره‌های ۱ و ۲"], FOREST, GOLD),
        ("۵", "ارزیابی تجربی و آمار", "فصل ۵  |  ۱۵.۵ دقیقه",
         ["نتایج `DeltaIoT` و `2,000` پرواز", "مهار شکاف واقعیت و تأخیر", "آزمون‌های ناپارامتری"], EMERALD_MID, GOLD),
        ("۶", "بحث و نتیجه‌گیری", "فصل ۶  |  ۵.۰ دقیقه",
         ["پاسخ تلفیقی به `RQ1–RQ6`", "تهدیدات اعتبار و کارهای آتی", "مقاله `ACM TAAS 2026`"], GOLD, FOREST),
    ]

    # Horizontal spine connecting 6 cards (RIGHT to LEFT: Act 1 on right!)
    add_rect(s, MARGIN_X + Inches(0.4), Inches(2.60), CONTENT_W - Inches(0.8), Inches(0.05), fill_color=GOLD_BORDER)

    cw = Inches(1.88)
    gap = Inches(0.19)
    start_x = SLIDE_W - MARGIN_X - cw

    for i, (num, title_a, sub_a, pts, badge_c, acc_c) in enumerate(acts):
        x = start_x - i * (cw + gap)
        # Circular/pill step badge on spine
        add_pill(s, x + cw / 2 - Inches(0.30), Inches(2.33), Inches(0.60), Inches(0.60),
                 fa_num(num), fill_color=badge_c, text_color=WHITE,
                 border_color=WHITE, size_pt=18, bold=True, rtl=False)
        # Time bar proportional visually on top
        card_top = Inches(3.04)
        add_card(s, x, card_top, cw, Inches(2.90), fill_color=WHITE,
                 border_color=BORDER, accent_color=badge_c, accent_side="top", accent_thickness=0.07)
        add_textbox(s, x + Inches(0.08), card_top + Inches(0.18), cw - Inches(0.16), Inches(0.56),
                    title_a, size_pt=12.8, color=FOREST, bold=True, align=PP_ALIGN.CENTER,
                    anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.14)
        add_pill(s, x + Inches(0.12), card_top + Inches(0.80), cw - Inches(0.24), Inches(0.30),
                 sub_a, fill_color=SAGE, text_color=EMERALD, size_pt=9.2, bold=True)
        add_bullets(s, x + Inches(0.08), card_top + Inches(1.22), cw - Inches(0.16), Inches(1.56),
                    pts, size_pt=9.9, color=INK, bullet_char="▪", bullet_color=GOLD,
                    space_after_pt=6, line_spacing=1.18)

    # Highlight strip showing time allocation bar (4 + 5 dominate!)
    bar_y = Inches(1.55)
    bar_h = Inches(0.46)
    mins = [6.5, 6.0, 3.5, 15.5, 15.5, 5.0]
    labels_b = ["فصل ۱", "فصل ۲", "فصل ۳", "فصل ۴ (۲۹٪)", "فصل ۵ (۲۹٪)", "فصل ۶"]
    colors_b = [FOREST, EMERALD, BLUE, FOREST, EMERALD_MID, GOLD]
    tot_m = sum(mins)
    cur_right = SLIDE_W - MARGIN_X
    for m, lb, col in zip(mins, labels_b, colors_b):
        w = int(CONTENT_W * (m / tot_m)) - Inches(0.03)
        cur_right -= (w + Inches(0.03))
        add_rect(s, cur_right + Inches(0.015), bar_y, w, bar_h, fill_color=col, rounded=True, radius=0.06)
        add_textbox(s, cur_right + Inches(0.03), bar_y, w - Inches(0.03), bar_h,
                    lb, size_pt=10.5 if m >= 6 else 9.2, color=WHITE, bold=True,
                    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    add_textbox(s, MARGIN_X, Inches(1.24), CONTENT_W, Inches(0.26),
                "سهم زمانی تقریبی فصول (مجموع: حدود ۵۲ دقیقه  +  ۶ اسلاید پشتیبان پرسش و پاسخ)",
                size_pt=11, color=MUTED, bold=True, align=PP_ALIGN.RIGHT, line_spacing=1.0)

    add_takeaway_strip(s, "**تمرکز اصلی دفاع:** نزدیک به ۶۰ درصد زمان به **فصل چهارم** (روش، معماری دوسطحی و اثبات گزاره‌ها) و **فصل پنجم** (ارزیابی دوگانه و آمار) اختصاص دارد.",
                       top=Inches(6.18), height=Inches(0.58))
    set_notes(s, "۱.۰ دقیقه | مجموع: ۰۱:۳۰", [
        "ارائه در ۶ بخش سازمان‌دهی شده است: بخش عمده زمان (حدود ۳۱ دقیقه) به طراحی معماری دوسطحی، اثبات‌های صوری و ارزیابی‌های تجربی اختصاص می‌یابد.",
        "در صورت محدودیت زمانی ۴۵ دقیقه‌ای، اسلایدهای ۱۷، ۲۲ و ۳۱ را می‌توان فشرده‌تر مرور کرد؛ برای پرسش‌های فنی، ۶ اسلاید پشتیبان (B1 تا B6) آماده است.",
    ])

    # =======================================================================
    # SLIDE 3 — DISSERTATION AT A GLANCE (KPI HERO STRIP)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "چکیده دستاوردهای رساله در یک نگاه", "نمای کلان  |  شاخص‌های اصلی", 3, CORE_TOTAL, TOTAL_SLIDES)

    add_textbox(s, MARGIN_X, Inches(1.30), CONTENT_W, Inches(0.68),
                "این رساله یک **چارچوب دوسطحی** (`RS-DRL` و `RS-DRL+`) را برای غلبه هم‌زمان بر بهینه‌های محلی، غلبه داده‌های شکست، مهلت‌های سخت بلادرنگ و شکاف واقعیت ارائه و اعتبارسنجی می‌کند.",
                size_pt=15, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.3,
                bold_color=EMERALD)

    kpis = [
        ("4,096", "گزینه وفقی", "فضای بزرگ `DeltaIoTv2`\nکاهش `37.88%` اتلاف vs. `DLASER+`", FOREST, GOLD),
        ("2,000", "پرواز حلقه‌بسته", "شبیه‌ساز `DARTSim`\n۲۰۰ سناریوی `v3` (`6-DOF`)", EMERALD, GOLD),
        ("70.5%", "بقای پرواز فیزیکی", "در برابر فیلتر ایمنی (`65.0%`)\nشکاف: `3.5` در برابر `11` واحد درصد", BLUE, BLUE),
        ("0.489 ms", "میانه تأخیر کل", "پایه `0.139 ms` | سقف `0.977 ms`\nحافظه زیر `8.5 KB` (`20–50 ms` مهلت)", EMERALD_MID, GOLD),
        ("O(m·K)", "پیچیدگی کران‌دار", "گزاره ۱: `|N(a₀)| ≤ 2m+1`\nگزاره ۲: کران خطای `±εₘₐₓ`", GOLD, FOREST),
    ]
    kw = Inches(2.26)
    kgap = Inches(0.233)
    kx0 = SLIDE_W - MARGIN_X - kw
    ky = Inches(2.18)
    kh = Inches(2.74)
    for i, (num, label, desc, c_top, c_num) in enumerate(kpis):
        x = kx0 - i * (kw + kgap)
        add_card(s, x, ky, kw, kh, fill_color=WHITE, border_color=BORDER,
                 accent_color=c_top, accent_side="top", accent_thickness=0.09)
        add_textbox(s, x + Inches(0.08), ky + Inches(0.28), kw - Inches(0.16), Inches(0.86),
                    num, size_pt=28 if len(num) <= 6 else 23.5, color=c_top, bold=True,
                    align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, rtl=False, line_spacing=1.0)
        add_textbox(s, x + Inches(0.08), ky + Inches(1.18), kw - Inches(0.16), Inches(0.38),
                    label, size_pt=13.0, color=FOREST, bold=True, align=PP_ALIGN.CENTER,
                    anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.1)
        add_rect(s, x + Inches(0.45), ky + Inches(1.62), kw - Inches(0.90), Inches(0.018), fill_color=GOLD_BORDER)
        add_textbox(s, x + Inches(0.08), ky + Inches(1.76), kw - Inches(0.16), Inches(0.84),
                    desc, size_pt=10.0, color=MUTED, align=PP_ALIGN.CENTER,
                    anchor=MSO_ANCHOR.TOP, line_spacing=1.32)

    # Bottom dual-card: 2 Tiers + Publication Badge
    by = Inches(5.18)
    bh = Inches(1.08)
    add_card(s, SLIDE_W - MARGIN_X - Inches(4.55), by, Inches(4.55), bh,
             fill_color=BLUE_SOFT, border_color=BLUE_BORDER, accent_color=BLUE, accent_side="right")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(4.38), by + Inches(0.10), Inches(4.15), Inches(0.88),
                "**سطح اول — روش `RS-DRL`**\nشکل‌دهی تصادفی پاداش + `UPPAAL-SMC` ناهمگام\nبرای سیستم‌های با زمان‌بندی نرم کیفیت خدمات (`DeltaIoT`)",
                size_pt=11.5, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.28, bold_color=BLUE)

    add_card(s, MARGIN_X + Inches(3.25), by, Inches(4.20), bh,
             fill_color=SAGE, border_color=BORDER, accent_color=EMERALD, accent_side="right")
    add_textbox(s, MARGIN_X + Inches(3.42), by + Inches(0.10), Inches(3.82), Inches(0.88),
                "**سطح دوم — معماری دوسطحی `RS-DRL+`**\nالگوهای `SG-OS` و `CA-EPV` (`PG-ALR`)\nبرای سیستم‌های فیزیکی-سایبری بلادرنگ (`DARTSim`)",
                size_pt=11.5, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.28, bold_color=FOREST)

    add_card(s, MARGIN_X, by, Inches(3.02), bh,
             fill_color=GOLD_SOFT, border_color=GOLD_BORDER, accent_color=GOLD, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.12), by + Inches(0.14), Inches(2.78), Inches(0.84),
                "**انتشار علمی مستخرج**\n`ACM TAAS` (مجله بین‌المللی)\nجلد ۲۱، شماره ۳، ص `1–35` (`2026`)",
                size_pt=11.2, color=FOREST, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.30, bold_color=GOLD)

    add_takeaway_strip(s, "**پیام اصلی رساله:** پیوند **یادگیری غیربرخط هدایت‌شده با مشخصه‌ها** و **اعتبارسنجی هرزمانی زیر میلی‌ثانیه**، تضمین ایمنی و سرعت را هم‌زمان ممکن می‌کند.",
                       top=Inches(6.42), height=Inches(0.48), size_pt=11.8)
    set_notes(s, "۱.۰ دقیقه | مجموع: ۰۲:۳۰", [
        "قبل از ورود به جزئیات فنی، نتیجه نهایی پژوهش در پنج شاخص کلیدی خلاصه شده است.",
        "توجه شود تأخیر گزارش‌شده (`0.489 ms`) میانه کل خط لوله کامپایل‌شده در جدول ۵-۱۷ است و حتی در بدترین حالت زیر ۱ میلی‌ثانیه باقی می‌ماند.",
        "بخش عمده روش و نتایج در مجله ACM Transactions on Autonomous and Adaptive Systems (TAAS) سال ۲۰۲۶ منتشر شده است.",
    ])

    # =======================================================================
    # SLIDE 4 — MOTIVATION & AUTONOMIC MAPE-K LOOP
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "چرا سیستم‌های خودوفق به تصمیم‌گیری هوشمند نیاز دارند؟", "فصل اول  |  انگیزه و زمینه پژوهش", 4, CORE_TOTAL, TOTAL_SLIDES)

    # Right column: Motivation bullets
    add_card(s, Inches(7.20), Inches(1.30), Inches(5.58), Inches(4.85),
             fill_color=WHITE, border_color=BORDER, accent_color=EMERALD, accent_side="top")
    add_textbox(s, Inches(7.45), Inches(1.48), Inches(5.05), Inches(0.42),
                "شکست قواعد ایستا در محیط‌های عملیاتی پویا",
                size_pt=16, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_bullets(s, Inches(7.42), Inches(2.00), Inches(5.12), Inches(3.00), [
        "**هزینه بالای خرابی:** هر دقیقه توقف در زیرساخت‌های ابری در مقیاس بزرگ، هزاران دلار زیان ایجاد می‌کند.",
        "**رانش مفهومی (`Concept Drift`):** نویز کانال، ترافیک غیرقابل‌پیش‌بینی و تلاطم جوی، فرضیات زمان طراحی را نقض می‌کنند.",
        "**ناتوانی قواعد ثابت:** دستورات شرطی «اگر-آنگاه» در شرایط پیش‌بینی‌نشده باعث افت عملکرد یا شکست کامل می‌شوند.",
        "**دو رده عملیاتی هدف:** شبکه‌های با زمان‌بندی نرم (`DeltaIoT`، چند دقیقه) و سیستم‌های فیزیکی-سایبری بلادرنگ (`DARTSim`، `20–50 ms`).",
    ], size_pt=13, space_after_pt=12, line_spacing=1.28)

    add_rect(s, Inches(7.45), Inches(5.16), Inches(5.05), Inches(0.76),
             fill_color=SAGE, line_color=BORDER, line_pt=0.6, rounded=True, radius=0.08)
    add_textbox(s, Inches(7.58), Inches(5.20), Inches(4.80), Inches(0.68),
                "«مدیریت عدم قطعیت مسئله‌ای صرفاً نظری نیست؛ یک **نیاز عملی و فوری** در مهندسی نرم‌افزار مدرن است.»",
                size_pt=11.8, color=FOREST, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.25, bold_color=EMERALD)

    # Left column: Crisp native vector MAPE-K diagram (Managing + Managed + Knowledge)
    add_card(s, MARGIN_X, Inches(1.30), Inches(6.35), Inches(4.85),
             fill_color=WHITE, border_color=BORDER, accent_color=GOLD, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.20), Inches(1.46), Inches(5.95), Inches(0.38),
                "حلقه بازخورد خودمختار `MAPE-K` (کیفارت و چس، ۲۰۰۳)",
                size_pt=13.5, color=FOREST, bold=True, align=PP_ALIGN.CENTER)

    # 4 MAPE units arranged in clean symmetric diamond/grid around K
    mx = MARGIN_X + Inches(0.45)
    bw, bh = Inches(2.22), Inches(0.92)
    # Top row: Monitor (right) -> Analyze (left)
    add_card(s, mx + Inches(3.22), Inches(2.05), bw, bh, fill_color=BLUE_SOFT,
             border_color=BLUE_BORDER, accent_color=BLUE, accent_side="top", accent_thickness=0.06)
    add_textbox(s, mx + Inches(3.30), Inches(2.14), bw - Inches(0.16), Inches(0.74),
                "**۱. واحد پایش**\n`Monitor`\nبردار حالت `s = (cf, of)`",
                size_pt=11.2, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.18, bold_color=BLUE)

    add_card(s, mx, Inches(2.05), bw, bh, fill_color=BLUE_SOFT,
             border_color=BLUE_BORDER, accent_color=BLUE, accent_side="top", accent_thickness=0.06)
    add_textbox(s, mx + Inches(0.08), Inches(2.14), bw - Inches(0.16), Inches(0.74),
                "**۲. واحد تحلیل**\n`Analyze`\nتشخیص نقض قیود `Mₖ`",
                size_pt=11.2, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.18, bold_color=BLUE)

    # Center Knowledge Base K
    add_card(s, mx + Inches(1.58), Inches(3.14), Inches(2.28), Inches(0.82), fill_color=GOLD_SOFT,
             border_color=GOLD, accent_color=GOLD, accent_side="bottom", accent_thickness=0.06, line_pt=1.2)
    add_textbox(s, mx + Inches(1.66), Inches(3.18), Inches(2.12), Inches(0.72),
                "**مخزن دانش مشترک (`K`)**\nسیاست `Q`، مدل‌های جانشین،\nآستانه‌ها و `TreeSHAP`",
                size_pt=10.5, color=FOREST, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.16, bold_color=GOLD)

    # Bottom row: Plan (left — highlighted!) -> Execute (right)
    add_card(s, mx, Inches(4.12), bw, bh, fill_color=SAGE_DEEP,
             border_color=EMERALD, accent_color=EMERALD, accent_side="top", accent_thickness=0.08, line_pt=1.5)
    add_textbox(s, mx + Inches(0.08), Inches(4.20), bw - Inches(0.16), Inches(0.74),
                "**۳. واحد برنامه‌ریزی ★**\n`Plan` — تمرکز رساله\n`RS-DRL / CA-EPV`",
                size_pt=11.2, color=FOREST, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.18, bold_color=FOREST)

    add_card(s, mx + Inches(3.22), Inches(4.12), bw, bh, fill_color=SAGE,
             border_color=BORDER, accent_color=EMERALD_MID, accent_side="top", accent_thickness=0.06)
    add_textbox(s, mx + Inches(3.30), Inches(4.20), bw - Inches(0.16), Inches(0.74),
                "**۴. واحد اجرا**\n`Execute`\nاعمال فرمان `a* ∈ A`",
                size_pt=11.2, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.18, bold_color=EMERALD)

    # Directional arrows between MAPE nodes
    ar_top = s.shapes.add_shape(MSO_SHAPE.LEFT_ARROW, mx + Inches(2.33), Inches(2.38), Inches(0.78), Inches(0.24))
    ar_top.fill.solid(); ar_top.fill.fore_color.rgb = BLUE; ar_top.line.fill.background()
    ar_left = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, mx + Inches(0.95), Inches(3.07), Inches(0.24), Inches(0.94))
    ar_left.fill.solid(); ar_left.fill.fore_color.rgb = EMERALD; ar_left.line.fill.background()
    ar_bot = s.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, mx + Inches(2.33), Inches(4.47), Inches(0.78), Inches(0.24))
    ar_bot.fill.solid(); ar_bot.fill.fore_color.rgb = EMERALD; ar_bot.line.fill.background()

    # Managed system bar below
    add_rect(s, mx, Inches(5.26), Inches(5.44), Inches(0.68), fill_color=FOREST, rounded=True, radius=0.06)
    add_textbox(s, mx + Inches(0.12), Inches(5.30), Inches(5.20), Inches(0.60),
                "**سیستم مدیریت‌شونده + محیط عملیاتی** (`DeltaIoT WSN` / ناوگان `DARTSim`)",
                size_pt=11.5, color=WHITE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                bold_color=GOLD_LIGHT)

    # Up/Down connectors to Managed System
    ar_up = s.shapes.add_shape(MSO_SHAPE.UP_ARROW, mx + Inches(4.20), Inches(5.04), Inches(0.24), Inches(0.22))
    ar_up.fill.solid(); ar_up.fill.fore_color.rgb = GOLD; ar_up.line.fill.background()
    ar_dn = s.shapes.add_shape(MSO_SHAPE.DOWN_ARROW, mx + Inches(4.65), Inches(5.04), Inches(0.24), Inches(0.22))
    ar_dn.fill.solid(); ar_dn.fill.fore_color.rgb = GOLD; ar_dn.line.fill.background()

    add_takeaway_strip(s, "**گلوگاه اصلی:** پیچیدگی و عدم قطعیت در **واحد برنامه‌ریزی (`Plan`)** متمرکز می‌شود؛ جایی که انتخاب اقدام بهینه باید هم دقیق، هم ایمن و هم سریع باشد.",
                       top=Inches(6.34), height=Inches(0.54))
    set_notes(s, "۱.۵ دقیقه | مجموع: ۰۴:۰۰", [
        "شروع بحث با چرایی سیستم‌های خودوفق: قواعد ایستا با رانش مفهومی و اختلالات پیش‌بینی‌نشده سازگار نیستند.",
        "حلقه کنترلی MAPE-K چهار واحد پایش، تحلیل، برنامه‌ریزی و اجرا را حول دانش مشترک سازمان‌دهی می‌کند.",
        "تمرکز نوآوری‌های این رساله دقیقاً بر واحد برنامه‌ریزی و تعامل آن با مخزن دانش و اعتبارسنجی صوری است.",
    ])

    # =======================================================================
    # SLIDE 5 — THE REAL-TIME PLANNING TRILEMMA (3-PILLAR CARDS)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "سه‌گانه تصمیم‌گیری و برنامه‌ریزی بلادرنگ", "فصل اول  |  بیان مسئله (مسائل فرعی ۱ تا ۳)", 5, CORE_TOTAL, TOTAL_SLIDES)

    add_textbox(s, MARGIN_X, Inches(1.24), CONTENT_W, Inches(0.52),
                "در سیستم‌های خودوفق فیزیکی-سایبری، تحقق هم‌زمان هر سه ضلع زیر با رویکردهای پیشین عملی نبوده است:",
                size_pt=14.5, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)

    pillars = [
        ("مسئله فرعی ۱", "مهلت‌های زمانی سخت\nدر فضاهای وفقی بزرگ", "20–50 ms",
         [
             "تصمیم انطباق باید در `20–50 ms` قطعی شود.",
             "جستجوی برخط (`NSGA-III`، `FITEST`) بیش از `100 s` زمان می‌برد.",
             "حتی `XDA-II` (میانگین `62.6 ms` در مقاله مرجع) از مهلت عبور می‌کند.",
         ],
         "**پاسخ:** `CA-EPV` (`PG-ALR`) — میانه `0.489 ms`", EMERALD, BLUE),
        ("مسئله فرعی ۲", "غلبه شدید داده‌های شکست\nو اهداف متعارض", "> 90.98%",
         [
             "در سوابق عملیاتی `DARTSim`، بیش از `90.98%` گذارها قید نقض می‌کنند.",
             "یادگیری تقویتی پایه دچار افت شدید مقادیر `Q` یا سیاست انفعالی می‌شود.",
             "شکل‌دهی یکنواخت، سقوط فاجعه‌بار و نقض جزئی را یکسان امتیاز می‌دهد.",
         ],
         "**پاسخ:** `SG-OS` (`MU` و `CM-RS-DRL`)", GOLD, GOLD),
        ("مسئله فرعی ۳", "شکاف واقعیت میان مدل جانشین\nو دینامیک فیزیکی", "−11 pp",
         [
             "مدل‌های جانشین، تلاطم باد و تأخیر محرک‌ها را نادیده می‌گیرند.",
             "فیلتر ایمنی صرفاً متکی به مدل جانشین دچار خطای زمان اجرا می‌شود.",
             "`Shielded RS-DRL` از `76.0%` در جانشین به `65.0%` در پرواز سقوط کرد.",
         ],
         "**پاسخ:** گزاره ۲ + دروازه تنش (`70.5%` بقا)", CRIMSON, CRIMSON),
    ]

    pw = Inches(3.88)
    pgap = Inches(0.295)
    px0 = SLIDE_W - MARGIN_X - pw
    py = Inches(1.94)
    ph = Inches(4.18)

    for i, (sub, heading, stat, pts, sol, acc_c, stat_c) in enumerate(pillars):
        x = px0 - i * (pw + pgap)
        add_card(s, x, py, pw, ph, fill_color=WHITE, border_color=BORDER,
                 accent_color=acc_c, accent_side="top", accent_thickness=0.085)
        add_pill(s, x + pw - Inches(1.45), py + Inches(0.20), Inches(1.25), Inches(0.32),
                 sub, fill_color=SAGE if i == 0 else (GOLD_SOFT if i == 1 else CRIMSON_SOFT),
                 text_color=EMERALD if i == 0 else (GOLD if i == 1 else CRIMSON), size_pt=10.2, bold=True)
        add_textbox(s, x + Inches(0.20), py + Inches(0.18), Inches(1.95), Inches(0.54),
                    stat, size_pt=22, color=stat_c, bold=True, align=PP_ALIGN.LEFT,
                    anchor=MSO_ANCHOR.MIDDLE, rtl=False, line_spacing=1.0)
        add_textbox(s, x + Inches(0.20), py + Inches(0.76), pw - Inches(0.40), Inches(0.72),
                    heading, size_pt=16, color=FOREST, bold=True, align=PP_ALIGN.RIGHT,
                    anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.18)
        add_rect(s, x + Inches(0.24), py + Inches(1.56), pw - Inches(0.48), Inches(0.015), fill_color=BORDER)
        add_bullets(s, x + Inches(0.18), py + Inches(1.68), pw - Inches(0.36), Inches(1.75),
                    pts, size_pt=11.8, color=INK, bullet_char="▪", bullet_color=acc_c,
                    space_after_pt=8, line_spacing=1.24)
        # Solution chip anchored at card bottom
        add_rect(s, x + Inches(0.16), py + Inches(3.48), pw - Inches(0.32), Inches(0.54),
                 fill_color=SAGE, line_color=BORDER, line_pt=0.6, rounded=True, radius=0.08)
        add_textbox(s, x + Inches(0.24), py + Inches(3.50), pw - Inches(0.48), Inches(0.50),
                    sol, size_pt=10.8, color=FOREST, align=PP_ALIGN.CENTER,
                    anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.12, bold_color=EMERALD)

    add_takeaway_strip(s, "**هدف اصلی رساله:** طراحی، تعمیم و اعتبارسنجی چارچوب دوسطحی `RS-DRL` / `RS-DRL+` برای غلبه هم‌زمان بر هر سه ضلع بدون بازآموزی مختل‌کننده عملکرد.",
                       top=Inches(6.34), height=Inches(0.54), fill=GOLD_SOFT, accent=GOLD)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۰۵:۳۰", [
        "این اسلاید قلب بیان مسئله رساله است: سه‌گانه برنامه‌ریزی بلادرنگ (Real-Time Planning Trilemma).",
        "اگر تنها سرعت را حل کنیم (RL خام)، ایمنی و کیفیت از دست می‌رود؛ اگر فیلتر صوری سنگین بگذاریم، هم مهلت شکسته می‌شود و هم در برابر خطای مدل جانشین آسیب‌پذیر است.",
        "همه راهکارهای فصل چهارم مستقیماً برای پاسخ هم‌زمان به این سه ضلع طراحی شده‌اند.",
    ])

    # =======================================================================
    # SLIDE 6 — RESEARCH QUESTIONS (RQ1–RQ6) & SCOPE
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "پرسش‌های شش‌گانه پژوهش (`RQ1` تا `RQ6`) و محدوده رساله", "فصل اول  |  سؤالات پژوهش و دامنه", 6, CORE_TOTAL, TOTAL_SLIDES)

    rqs = [
        ("RQ1", "خروج از بهینه‌های محلی", "عبور از بهینه‌های محلی بدون بازآموزی پرهزینه در فضاهای وفقی بزرگ", BLUE),
        ("RQ2", "ترکیب شکل‌دهی و تعمیم", "تلفیق شکل‌دهی تصادفی پاداش با بافر بازپخش تحت رانش مفهومی", BLUE),
        ("RQ3", "مقیاس‌پذیری تا ۴۰۹۶ گزینه", "حفظ کیفیت و پاسخ‌گویی زیر میلی‌ثانیه در فضاهای بسیار بزرگ", EMERALD),
        ("RQ4", "برتری آماری در `DeltaIoT`", "مقایسه با ۶ روش پایه (`HER`، `Soft HER`، `DLASER+`، `ML4EAS` و ...)", EMERALD),
        ("RQ5", "مهلت سخت و `CA-EPV`", "تضمین پاسخ زیر `3.5 ms` و پیچیدگی خطی `O(m·K)` با `TreeSHAP`", GOLD),
        ("RQ6", "مهار شکاف واقعیت (`SG-OS`)", "حذف شکست‌های فاجعه‌بار تحت `>90%` داده ناموفق و برتری بر فیلترها", CRIMSON),
    ]

    rw, rh = Inches(3.90), Inches(1.58)
    rgx, rgy = Inches(0.265), Inches(0.22)
    rx0 = SLIDE_W - MARGIN_X - rw
    ry0 = Inches(1.36)
    for idx, (code, rtitle, rdesc, col) in enumerate(rqs):
        row = idx // 3
        col_i = idx % 3
        x = rx0 - col_i * (rw + rgx)
        y = ry0 + row * (rh + rgy)
        add_card(s, x, y, rw, rh, fill_color=WHITE, border_color=BORDER,
                 accent_color=col, accent_side="right", accent_thickness=0.075)
        add_pill(s, x + rw - Inches(0.95), y + Inches(0.18), Inches(0.75), Inches(0.32),
                 code, fill_color=col, text_color=WHITE, size_pt=10.5, bold=True, rtl=False)
        add_textbox(s, x + Inches(0.16), y + Inches(0.14), rw - Inches(1.22), Inches(0.42),
                    rtitle, size_pt=13.5, color=FOREST, bold=True, align=PP_ALIGN.RIGHT,
                    anchor=MSO_ANCHOR.MIDDLE)
        add_textbox(s, x + Inches(0.16), y + Inches(0.66), rw - Inches(0.38), Inches(0.76),
                    rdesc, size_pt=11.6, color=INK, align=PP_ALIGN.RIGHT,
                    anchor=MSO_ANCHOR.TOP, line_spacing=1.28)

    # In-Scope vs Out-of-Scope dual strip
    sy = Inches(5.06)
    sh = Inches(1.12)
    add_card(s, SLIDE_W - MARGIN_X - Inches(6.00), sy, Inches(6.00), sh,
             fill_color=SAGE, border_color=BORDER, accent_color=EMERALD, accent_side="top")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(5.82), sy + Inches(0.12), Inches(5.64), Inches(0.88),
                "**در محدوده پژوهش:**\nفضای وفقی گسسته (تا `4,096` گزینه)  |  یادگیری بدون مدل (`DQN`)\nحلقه متمرکز تک‌عاملی  |  اثبات صوری پیچیدگی و حفظ سازگاری (گزاره‌های ۱ و ۲)",
                size_pt=11.4, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.32, bold_color=FOREST)

    add_card(s, MARGIN_X, sy, Inches(5.95), sh,
             fill_color=GOLD_SOFT, border_color=GOLD_BORDER, accent_color=GOLD, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.18), sy + Inches(0.12), Inches(5.59), Inches(0.88),
                "**خارج از محدوده (افق‌های آتی):**\nکنترل پیوسته نامحدود (`SAC + CBF`)  |  یادگیری چندعاملی غیرمتمرکز (`MARL`)\nاثبات همگرایی سراسری تقریب‌گرهای غیرخطی (تأیید تجربی با آزمون آماری)",
                size_pt=11.4, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.32, bold_color=GOLD)

    add_takeaway_strip(s, "**پیوند ساختاریافته:** پرسش‌های `RQ1–RQ4` محور سطح اول (`RS-DRL` و `DeltaIoT`) و پرسش‌های `RQ5–RQ6` محور سطح دوم (`RS-DRL+` و `DARTSim`) هستند.",
                       top=Inches(6.36), height=Inches(0.50), size_pt=11.6)
    set_notes(s, "۱.۰ دقیقه | مجموع: ۰۶:۳۰", [
        "مرزبندی روشن محدوده رساله: تمرکز بر فضاهای وفقی گسسته و حلقه مدیریت متمرکز تاکتیکی است.",
        "همان‌طور که اشاره شد، اثبات همگرایی سراسری شبکه‌های عصبی غیرخطی مسئله باز نظریه RL است، اما کران‌های زمانی و حفظ ایمنی گام پالایش به‌صورت صوری و قطعی اثبات شده‌اند.",
    ])

    # =======================================================================
    # SLIDE 7 — SECTION DIVIDER 1 (CHAPTER 2)
    # =======================================================================
    build_section_divider(
        prs, 7, "01", "فصل دوم",
        "مبانی نظری و بسترهای مورد مطالعه",
        "فرمول‌بندی ریاضی مسئله انطباق و معرفی دو محک کاملاً ناهمگون",
        [
            "مدل‌سازی فرآیند تصمیم‌گیری مارکوف (`MDP`) و تحلیل پیچیدگی ان‌پی-سختی",
            "بستر اول: شبکه حسگر بی‌سیم `DeltaIoT` (زمان‌بندی نرم کیفیت خدمات)",
            "بستر دوم: ناوگان پهپادی `DARTSim` (سیستم فیزیکی-سایبری بلادرنگ)",
        ],
        active_stage=1, timing="۰.۳ دقیقه | مجموع: ۰۶:۵۰",
        note_pts=["ورود به فصل دوم: پایه‌گذاری زبان ریاضی مشترک و دو بستر آزمایشی متمایز."],
    )

    # =======================================================================
    # SLIDE 8 — FORMAL MDP FORMULATION & NP-HARDNESS
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "فرمول‌بندی مسئله انطباق در قالب `MDP` و تحلیل پیچیدگی", "فصل دوم  |  مدل‌سازی ریاضی", 8, CORE_TOTAL, TOTAL_SLIDES)

    # Top card: Action & State Space
    add_card(s, MARGIN_X, Inches(1.30), CONTENT_W, Inches(1.12),
             fill_color=WHITE, border_color=BORDER, accent_color=EMERALD, accent_side="right")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(3.2), Inches(1.38), Inches(2.90), Inches(0.96),
                "**۱. فضای حالت و عمل**\nتفکیک متغیرهای قابل‌کنترل (`CF`)\nاز عوامل محیطی مشاهده‌پذیر (`OF`)",
                size_pt=12.2, color=FOREST, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.26, bold_color=EMERALD)
    add_equation(s, EQS / "eq_action_space.png", MARGIN_X + Inches(0.3), Inches(1.42), Inches(8.6), Inches(0.88), max_scale_h_in=0.68)

    # Middle dual cards: Objective & Bellman
    add_card(s, SLIDE_W - MARGIN_X - Inches(5.98), Inches(2.60), Inches(5.98), Inches(1.78),
             fill_color=GOLD_SOFT, border_color=GOLD_BORDER, accent_color=GOLD, accent_side="top")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(5.78), Inches(2.74), Inches(5.58), Inches(0.36),
                "**۲. تابع هدف بلندمدت سیاست بهینه**",
                size_pt=12.8, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_equation(s, EQS / "eq_mdp_obj.png", SLIDE_W - MARGIN_X - Inches(5.78), Inches(3.12), Inches(5.58), Inches(1.06), max_scale_h_in=0.92)

    add_card(s, MARGIN_X, Inches(2.60), Inches(5.98), Inches(1.78),
             fill_color=WHITE, border_color=BORDER, accent_color=BLUE, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.20), Inches(2.74), Inches(5.58), Inches(0.36),
                "**۳. معادله بهینگی بلمن برای تابع ارزش عمل (`Q`)**",
                size_pt=12.8, color=BLUE, bold=True, align=PP_ALIGN.RIGHT)
    add_equation(s, EQS / "eq_bellman.png", MARGIN_X + Inches(0.20), Inches(3.12), Inches(5.58), Inches(1.06), max_scale_h_in=0.82)

    # Bottom 3 cards: Why hard (NP-Hardness, Non-stationarity, 3 Constraints)
    b_cards = [
        ("ان‌پی-سختی (`MMKP`)", "انتخاب بهینه زیر قیود چندگانه کیفیت خدمات به مسئله کوله‌پشتی چندگزینه‌ای و چندبعدی (`MMKP`) کاهش‌پذیر است؛ شمارش کامل غیرعملی است.", CRIMSON, CRIMSON_SOFT, CRIMSON_BORDER),
        ("غیرایستایی و رانش مفهومی", "تغییر توزیع انتقال `P(s′|s, a)` در اثر نویز کانال، باد یا تهدیدات راداری، سیاست‌های ثابت را سریعاً نامعتبر می‌کند.", BLUE, BLUE_SOFT, BLUE_BORDER),
        ("چرا `DQN` به‌تنهایی کافی نیست؟", "بافر بازپخش و شبکه هدف پایداری می‌آورند، اما در پاداش تنک و `>90%` شکست، دچار افت مقادیر `Q` و بهینه محلی می‌شوند.", GOLD, GOLD_SOFT, GOLD_BORDER),
    ]
    bw, bgap = Inches(3.90), Inches(0.265)
    bx0 = SLIDE_W - MARGIN_X - bw
    for i, (ht, desc, ac, fc, bc) in enumerate(b_cards):
        x = bx0 - i * (bw + bgap)
        add_card(s, x, Inches(4.58), bw, Inches(1.56), fill_color=fc, border_color=bc,
                 accent_color=ac, accent_side="top", accent_thickness=0.065)
        add_textbox(s, x + Inches(0.18), Inches(4.74), bw - Inches(0.36), Inches(0.36),
                    ht, size_pt=13, color=ac, bold=True, align=PP_ALIGN.RIGHT)
        add_textbox(s, x + Inches(0.18), Inches(5.12), bw - Inches(0.36), Inches(0.88),
                    desc, size_pt=11.4, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.26)

    add_takeaway_strip(s, "**سه قید عملیاتی مسئله:** (۱) خروج از بهینه محلی بدون بازآموزی، (۲) استنتاج میلی‌ثانیه‌ای، و (۳) استقلال از دانش تخصصی دامنه.",
                       top=Inches(6.34), height=Inches(0.54))
    set_notes(s, "۱.۲ دقیقه | مجموع: ۰۸:۰۲", [
        "تابع هدف، بیشینه‌سازی امید ریاضی پاداش تنزیل‌شده بلندمدت با ضریب تنزیل γ=0.99 است.",
        "در فصل دوم نشان داده‌ایم که تخصیص منابع و پیکربندی چندهدفه تحت قیود، هم‌ارز با MMKP و ان‌پی-سخت است.",
        "به همین دلیل روش‌های جستجوی جامع در فضاهای ۴۰۹۶ گزینه‌ای یا مهلت‌های ۲۰ تا ۵۰ میلی‌ثانیه‌ای ناکارآمد می‌شوند.",
    ])

    # =======================================================================
    # SLIDE 9 — TESTBED 1: DELTAIOT WSN
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "بستر اول: شبکه حسگر بی‌سیم `DeltaIoT` (زمان‌بندی نرم)", "فصل دوم  |  سیستم مورد مطالعه اول", 9, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "DeltaIoTv1.png", MARGIN_X, Inches(1.32), Inches(7.35), Inches(4.62),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.14)
    add_textbox(s, MARGIN_X, Inches(5.98), Inches(7.35), Inches(0.30),
                "توپولوژی شبکه حسگر بی‌سیم چندگامی `DeltaIoTv1` (۱۵ گره و دروازه مرکزی) — برگرفته از `Iftikhar et al., 2017`",
                size_pt=9.8, color=MUTED, align=PP_ALIGN.CENTER)

    # Right insight rail
    add_card(s, Inches(8.16), Inches(1.32), Inches(4.62), Inches(4.84),
             fill_color=WHITE, border_color=BORDER, accent_color=BLUE, accent_side="top")
    add_textbox(s, Inches(8.38), Inches(1.50), Inches(4.18), Inches(0.38),
                "مشخصات کلیدی و عدم قطعیت‌ها",
                size_pt=14.5, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_bullets(s, Inches(8.34), Inches(1.98), Inches(4.24), Inches(2.55), [
        "**۳ نسخه مقیاس:** `v1` (`15` گره، `216` گزینه)، `v1.1` (`16` گره، `1,296`)، `v2` (`37` گره، `4,096`).",
        "**اهداف کیفیت خدمات:** کمینه‌سازی هم‌زمان **اتلاف بسته (`P`)**، **تأخیر (`L`)** و **مصرف انرژی (`E`)**.",
        "**عدم قطعیت کانال:** تداخل رادیویی، نوسان `SNR` و تغییر بار ترافیکی (رانش مفهومی).",
        "**اهداف آستانه‌ای:** `TT` (آستانه مطلق) و `TTS` (دوآستانه‌ای + نقطه تنظیم).",
    ], size_pt=12.0, space_after_pt=10, line_spacing=1.24)

    # Mini metric strip inside rail
    mw = Inches(1.32)
    for i, (mnum, mlbl) in enumerate([("216", "DeltaIoTv1"), ("1,296", "DeltaIoTv1.1"), ("4,096", "DeltaIoTv2")]):
        mx = Inches(11.24) - i * Inches(1.42)
        add_rect(s, mx, Inches(4.82), mw, Inches(0.76), fill_color=BLUE_SOFT,
                 line_color=BLUE_BORDER, line_pt=0.75, rounded=True, radius=0.08)
        add_textbox(s, mx, Inches(4.88), mw, Inches(0.38), mnum, size_pt=16, color=BLUE,
                    bold=True, align=PP_ALIGN.CENTER, rtl=False)
        add_textbox(s, mx, Inches(5.26), mw, Inches(0.24), mlbl, size_pt=8.8, color=MUTED,
                    align=PP_ALIGN.CENTER, rtl=False)

    add_textbox(s, Inches(8.34), Inches(5.68), Inches(4.24), Inches(0.36),
                "چرخه انطباق: چند دقیقه‌ای (زمان‌بندی نرم کیفیت خدمات)",
                size_pt=10.5, color=EMERALD, bold=True, align=PP_ALIGN.CENTER)

    add_takeaway_strip(s, "**نقش در رساله:** ارزیابی **سطح اول (`RS-DRL`)** در خروج از بهینه محلی و همچنین سنجش **انتقال‌پذیری معماری `RS-DRL+`** تا مقیاس `4,096` گزینه.",
                       top=Inches(6.36), height=Inches(0.50), size_pt=11.8)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۰۹:۳۲", [
        "نخستین بستر ارزیابی، محک استاندارد DeltaIoT در جامعه مهندسی سیستم‌های خودوفق است.",
        "متغیرهای کنترلی شامل توان ارسال پیوندها و توزیع ترافیک در گره‌های چندمسیره هستند.",
        "افزایش مقیاس از ۲۱۶ گزینه در v1 به ۱۲۹۶ در v1.1 و ۴۰۹۶ گزینه در v2، مقیاس‌پذیری روش را می‌سنجد.",
    ])

    # =======================================================================
    # SLIDE 10 — TESTBED 2: DARTSIM UAV FLEET
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "بستر دوم: ناوگان پهپادی `DARTSim` (فیزیکی-سایبری بلادرنگ)", "فصل دوم  |  سیستم مورد مطالعه دوم", 10, CORE_TOTAL, TOTAL_SLIDES)

    if use_anim:
        add_video_contain(
            s, ANIMS / "anim_s10_dartsim_mission.mp4", ANIMS / "anim_s10_dartsim_mission_poster.png",
            MARGIN_X, Inches(1.30), Inches(8.05), Inches(4.68),
            frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08, auto_play=autoplay,
        )
    else:
        add_image_contain(s, FIGS / "fig_dartsim_mission_scenario.png", MARGIN_X, Inches(1.30), Inches(8.05), Inches(4.68),
                          frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08)
    add_textbox(s, MARGIN_X, Inches(6.00), Inches(8.05), Inches(0.28),
                "سناریوی مأموریت شناسایی `DARTSim` (`CMU-SEI`): تهدیدهای راداری، پدافند، بادهای ناگهانی و نگاشت ۱۲ الزام (`R₀–R₁₁`)",
                size_pt=9.6, color=MUTED, align=PP_ALIGN.CENTER)

    add_card(s, Inches(8.84), Inches(1.30), Inches(3.94), Inches(4.86),
             fill_color=WHITE, border_color=BORDER, accent_color=CRIMSON, accent_side="top")
    add_textbox(s, Inches(9.02), Inches(1.48), Inches(3.58), Inches(0.38),
                "ساختار تاکتیکی و ۱۲ الزام صوری",
                size_pt=14, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_bullets(s, Inches(8.98), Inches(1.96), Inches(3.64), Inches(2.90), [
        "**دینامیک پیوسته:** شبیه‌ساز `6-DOF` زبان `C++` با ۳ پهپاد و ۶ دالان ارتفاعی.",
        "**فضای عمل (`|A| = 60`):** سرعت هوایی، آرایش تیمی (متراکم/پراکنده) و وضعیت `ECM`.",
        "**۱۲ الزام هم‌زمان:** ۶ الزام شناسایی هدف + ۶ الزام اجتناب از تهدید.",
        "**مهلت کنترل سخت:** `20–50 ms`؛ پیامد خطا: سقوط یا برخورد موشک.",
    ], size_pt=11.6, space_after_pt=9, line_spacing=1.24)

    # 3 Difficulty badges
    add_rect(s, Inches(9.02), Inches(4.92), Inches(3.58), Inches(1.06),
             fill_color=CRIMSON_SOFT, line_color=CRIMSON_BORDER, line_pt=0.75, rounded=True, radius=0.06)
    add_textbox(s, Inches(9.12), Inches(5.00), Inches(3.38), Inches(0.90),
                "**سطوح دشواری مأموریت**\n`v1` (آسان: ۲۰ پرواز)  |  `v2` (متوسط)\n**`v3` (سخت، دالان باریک: `200` سناریو)**\nمجموعاً `2,000` پرواز حلقه‌بسته",
                size_pt=10.6, color=CRIMSON, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.28, bold_color=CRIMSON)

    add_takeaway_strip(s, "**نقش در رساله:** آزمودن **معماری دوسطحی `RS-DRL+`** تحت فشار واقعی: مهلت سخت `20–50 ms`، `90.98%` داده شکست و شکاف واقعیت `6-DOF`.",
                       top=Inches(6.36), height=Inches(0.50), fill=CRIMSON_SOFT, accent=CRIMSON, size_pt=11.6)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۱۱:۰۲", [
        "بستر دوم (DARTSim) توسعه‌یافته در CMU-SEI است و دقیقاً شرایط یک سیستم فیزیکی-سایبری بلادرنگ را بازآفرینی می‌کند.",
        "در شکل چپ تهدیدهای راداری و باد، و در راست نگاشت متغیرهای کنترلی (CF) و عوامل محیطی (OF) به ۱۲ الزام قابلیت اعتماد نشان داده شده است.",
        "مطلوبیت مأموریت (d_norm) از موازنه شناسایی اهداف، بقای پهپادها و مصرف انرژی اخلال‌گر الکترونیکی (ECM) محاسبه می‌شود.",
    ])

    # =======================================================================
    # SLIDE 11 — SIDE-BY-SIDE TESTBED PROFILE & UNCERTAINTY OVERVIEW
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "مقایسه دو بستر ناهمگون و چالش عدم قطعیت در سوابق عملیاتی", "فصل دوم  |  نمای تطبیقی بسترها", 11, CORE_TOTAL, TOTAL_SLIDES)

    add_rtl_table(
        s, Inches(6.25), Inches(1.36), Inches(6.53), Inches(4.56),
        headers=["ویژگی / معیار", "`DeltaIoT` (نرم)", "`DARTSim` (سخت)"],
        rows=[
            ["حوزه کاربرد", "شبکه حسگر بی‌سیم `IoT`", "ناوگان پهپادی `CPS`"],
            ["مقیاس سیستم", "`15` تا `37` گره حسگر", "`3` پهپاد، تا `100` تهدید"],
            ["فضای وفقی (`|A|`)", "`216` تا `4,096` گزینه", "`60` پیکربندی پروازی"],
            ["مهلت حلقه کنترل", "چند دقیقه (نرم)", "`20–50 ms` (سخت)"],
            ["اهداف هم‌زمان", "`3` هدف (`E`, `P`, `L`)", "`12` الزام قابلیت اعتماد"],
            ["پیامد شکست", "افت تدریجی کیفیت", "**سقوط / برخورد موشک**"],
            ["شبیه‌ساز", "گسسته (`Java` + `SMC`)", "پیوسته `6-DOF` (`C++`)"],
            ["غلبه شکست در بافر", "بدون غلبه شدید", "**`90.98%` گذار ناموفق**"],
        ],
        col_widths_frac=[0.28, 0.36, 0.36],
        highlight_rows=[7],
        header_size=11.0, body_size=10.5, header_height_in=0.46,
    )

    add_image_contain(s, FIGS / "dartsim_uncertainty_overview.png", MARGIN_X, Inches(1.36), Inches(5.45), Inches(4.24),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, MARGIN_X, Inches(5.66), Inches(5.45), Inches(0.32),
                "داشبورد عدم قطعیت محیطی `DARTSim`: تصادفی‌بودن گذارها، قرائت تهدید و پراکندگی پاداش",
                size_pt=9.4, color=MUTED, align=PP_ALIGN.CENTER)

    add_takeaway_strip(s, "**تعمیم‌پذیری دوگانه:** موفقیت هم‌زمان روی دو بستر کاملاً ناهمگون (`Soft-QoS` و `Hard-RT CPS`) نشان‌دهنده استقلال معماری از دامنه است.",
                       top=Inches(6.28), height=Inches(0.56))
    set_notes(s, "۱.۵ دقیقه | مجموع: ۱۲:۳۲", [
        "بسیاری از پژوهش‌های سیستم‌های خودوفق تنها روی یک بستر ارزیابی می‌شوند؛ در این رساله دو بستر با ویژگی‌های کاملاً متضاد انتخاب شده‌اند.",
        "نکته مهم نمودار سمت چپ: در سوابق عملیاتی DARTSim نوسان شدید حسگر تهدید باعث می‌شود بیش از ۹۰.۹۸ درصد گذارها حداقل یک الزام را نقض کنند.",
    ])

    # =======================================================================
    # SLIDE 12 — SECTION DIVIDER 2 (CHAPTER 3)
    # =======================================================================
    build_section_divider(
        prs, 12, "02", "فصل سوم",
        "مرور پیشینه پژوهش و شکاف پژوهشی",
        "تحلیل انتقادی پنج محور علمی و جایگاه‌یابی `RS-DRL` و `RS-DRL+`",
        [
            "رده‌بندی رویکردها: یادگیری ماشین، جستجوی برخط، فیلتر صوری و `DRL`",
            "نقد راهبردهای کاوش و ناکارآمدی `HER` در محیط‌های آستانه‌محور",
            "تبیین دقیق شکاف پژوهشی سه‌گانه در مهندسی سیستم‌های خودوفق",
        ],
        active_stage=2, timing="۰.۳ دقیقه | مجموع: ۱۲:۵۰",
        note_pts=["ورود به فصل سوم: بررسی انتقادی ادبیات موجود و استخراج دقیق شکاف پژوهشی سه‌گانه."],
    )

    # =======================================================================
    # SLIDE 13 — TAXONOMY TREE (FULL-CANVAS)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "رده‌بندی و سیر تحول روش‌های تصمیم‌گیری در سیستم‌های خودوفق", "فصل سوم  |  درخت رده‌بندی پیشینه", 13, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "fig_method_taxonomy_tree.png", MARGIN_X, Inches(1.20), CONTENT_W, Inches(5.16),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    # Bottom Persian legend / synthesis ribbon
    add_takeaway_strip(s, "**مسیر تحول:**  چپ: روش‌های **جستجومحور و فیلتر ایمنی** (`62 ms` تا `133 s`، افت بقا در شکاف واقعیت)  ←  راست: **سنتز سیاست `DRL`** (`< 0.5 ms`، `1.7 KB RAM`) و **معماری دوسطحی این رساله (`RS-DRL+`)**.",
                       top=Inches(6.46), height=Inches(0.46), fill=SAGE, accent=EMERALD, size_pt=10.8)
    set_notes(s, "۱.۷ دقیقه | مجموع: ۱۴:۳۲", [
        "این نمودار تمام خانواده‌های تصمیم‌گیری زمان اجرا را به دو شاخه اصلی تقسیم می‌کند.",
        "شاخه چپ (جستجو و فیلترهای صوری پسینی) یا مهلت سخت بلادرنگ را می‌شکند یا در برابر شکاف واقعیت از ۷۶٪ به ۶۵٪ (و در XDA-II به ۵۰٪) افت می‌کند.",
        "شاخه راست نشان می‌دهد که چگونه این رساله از DQN پایه به سطح اول RS-DRL و سپس به الگوهای SG-OS و CA-EPV در معماری دوسطحی RS-DRL+ می‌رسد.",
    ])

    # =======================================================================
    # SLIDE 14 — 5-DIMENSION COMPARATIVE MATRIX & TRIPLE RESEARCH GAP
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "مقایسه تطبیقی پنج‌بعدی و شکاف پژوهشی سه‌گانه", "فصل سوم  |  تحلیل انتقادی پیشینه", 14, CORE_TOTAL, TOTAL_SLIDES)

    add_rtl_table(
        s, MARGIN_X, Inches(1.34), CONTENT_W, Inches(3.60),
        headers=["رویکرد / روش", "مقیاس‌پذیری", "استواری به رانش", "بی‌نیازی از داده پیشین", "سرعت برخط", "فرار از بهینه محلی / شکاف"],
        rows=[
            ["کاهش فضا (`ML4EAS` / `DLASER+`)", "متوسط", "ضعیف (رانش)", "ضعیف (نیاز به برچسب)", "عالی (ms)", "هرس فضا؛ بدون کاوش"],
            ["جستجوی تکاملی (`NSGA-III` / `FITEST`)", "ضعیف (نمایی)", "متوسط", "عالی", "بسیار ضعیف (بالای `100 s`)", "متوسط؛ نقض مهلت"],
            ["هدایت توضیح‌پذیر (`XDA-II`)", "متوسط", "ضعیف در `v3`", "متوسط", "ضعیف (`62.6 ms` مرجع)", "افت به `50%` در `v3`"],
            ["`DRL` پایه / `HER` / `Soft HER`", "متوسط–عالی", "متوسط", "عالی", "عالی (زیر `1 ms`)", "ضعیف (نیاز به هدف دقیق)"],
            ["اعتبارسنجی صوری / فیلتر ایمنی", "بسیار ضعیف", "عالی (در مدل)", "عالی", "ضعیف (`133 ms` پایتون)", "آسیب‌پذیر در شکاف واقعیت"],
            ["**`RS-DRL` و `RS-DRL+` (این رساله)**", "**عالی (`4,096`)**", "**عالی**", "**عالی (مستقل از دامنه)**", "**عالی (`0.489 ms`)**", "**خروج خودکار + مهار شکاف**"],
        ],
        col_widths_frac=[0.24, 0.13, 0.14, 0.16, 0.15, 0.18],
        highlight_rows=[5],
        header_size=10.6, body_size=10.3, header_height_in=0.48,
    )

    # Triple Research Gap Card
    gy, gh = Inches(5.20), Inches(1.06)
    add_card(s, MARGIN_X, gy, CONTENT_W, gh, fill_color=GOLD_SOFT, border_color=GOLD,
             accent_color=GOLD, accent_side="right", accent_thickness=0.09, line_pt=1.2)
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(2.65), gy + Inches(0.10), Inches(2.40), Inches(0.86),
                "شکاف پژوهشی\nسه‌گانه:", size_pt=14.5, color=FOREST, bold=True,
                align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.2)
    add_textbox(s, MARGIN_X + Inches(0.22), gy + Inches(0.10), CONTENT_W - Inches(2.90), Inches(0.86),
                "هیچ‌یک از رویکردهای پیشین به‌طور هم‌زمان نتوانسته‌اند:  **(۱)** بدون بازآموزی مختل‌کننده از بهینه‌های محلی عبور کنند،  **(۲)** در فضاهای بزرگ (تا `4,096` گزینه) و مهلت‌های سخت (`20–50 ms`) مقیاس‌پذیر بمانند، و  **(۳)** مستقل از دانش دامنه و مقاوم در برابر غلبه شکست و شکاف واقعیت عمل کنند.",
                size_pt=11.8, color=INK, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.30, bold_color=FOREST)

    add_takeaway_strip(s, "**نکته کلیدی درباره `HER`:** روش‌های نگاه به گذشته نیازمند هدف نقطه‌ای دقیق‌اند؛ در اهداف آستانه‌محور کیفیت خدمات و ایمنی، این فرض ناکارآمد است.",
                       top=Inches(6.40), height=Inches(0.48), size_pt=11.4)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۱۶:۰۲", [
        "این جدول عصاره جدول ۳-۱ رساله و تحلیل انتقادی فصل سوم است.",
        "دقت کنید روش‌های پیشین همگی یک ستون از نیازهای واقعی سیستم‌های خودوفق را فدا می‌کنند.",
        "جایگاه علمی این رساله دقیقاً پر کردن هر شش ستون به صورت هم‌زمان در قالب یک معماری دوسطحی است.",
    ])

    # =======================================================================
    # SLIDE 15 — SECTION DIVIDER 3 (CHAPTER 4)
    # =======================================================================
    build_section_divider(
        prs, 15, "03", "فصل چهارم",
        "روش پیشنهادی و معماری دوسطحی",
        "از `RS-DRL` و `UPPAAL-SMC` ناهمگام تا الگوهای `SG-OS` و `CA-EPV`",
        [
            "سطح اول: تفکیک زمانی بدون قفل، شکل‌دهی تصادفی پاداش و کران چرنوف",
            "سطح دوم (`RS-DRL+`): الگوهای معماری نرم‌افزار `SG-OS` و `CA-EPV` (`PG-ALR`)",
            "تحلیل صوری و اثبات ریاضی گزاره‌های ۱ و ۲ (پیچیدگی و شکاف واقعیت)",
        ],
        active_stage=3, timing="۰.۳ دقیقه | مجموع: ۱۶:۲۰",
        note_pts=["ورود به بخش اصلی اول دفاع: فصل چهارم (حدود ۱۵.۵ دقیقه)."],
    )

    # =======================================================================
    # SLIDE 16 — MACRO ARCHITECTURE (FULL-CANVAS)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "معماری کلان دوسطحی `RS-DRL+` (`SG-OS` غیربرخط + `CA-EPV` برخط)", "فصل چهارم  |  معماری کلان سیستم", 16, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "fig_system_architecture.png", MARGIN_X, Inches(1.18), CONTENT_W, Inches(5.12),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    # Three crisp Persian badges beneath
    b_data = [
        ("پایین (بنفش) — **سنتز غیربرخط `SG-OS`**", "مشتمل بر `MU-RS-DRL` و `CM-RS-DRL`؛ حذف شکست‌های فاجعه‌بار", BLUE_SOFT, BLUE),
        ("میانی (آبی/سبز) — **حلقه برخط `MAPE-K` (`CA-EPV`)**", "سه مرحله: پیشنهاد پایه، دروازه تنش، پالایش ۱-گام `TreeSHAP`", SAGE, EMERALD),
        ("بالا — **سیستم مدیریت‌شونده و محیط**", "تبادل بردار حالت `(cf, of)` و اعمال فرمان `a* ∈ A`", GOLD_SOFT, GOLD),
    ]
    bw, bgap = Inches(3.92), Inches(0.235)
    bx0 = SLIDE_W - MARGIN_X - bw
    s16_groups = []
    for i, (bt, bd, fc, ac) in enumerate(b_data):
        g_start = len(s.shapes)
        x = bx0 - i * (bw + bgap)
        add_rect(s, x, Inches(6.38), bw, Inches(0.56), fill_color=fc, line_color=BORDER,
                 line_pt=0.65, rounded=True, radius=0.08)
        add_rect(s, x + bw - Inches(0.07), Inches(6.38), Inches(0.07), Inches(0.56), fill_color=ac)
        add_textbox(s, x + Inches(0.08), Inches(6.40), bw - Inches(0.22), Inches(0.52),
                    f"{bt}\n{bd}", size_pt=9.6, color=FOREST, align=PP_ALIGN.RIGHT,
                    anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.15, bold_color=ac)
        s16_groups.append(list(s.shapes)[g_start:])
    if use_anim:
        add_ooxml_fade_sequence(s, s16_groups)

    set_notes(s, "۱.۸ دقیقه | مجموع: ۱۸:۰۸", [
        "این معماری کلان تمام نوآوری‌های رساله را در یک تصویر یکپارچه نشان می‌دهد.",
        "پایین تصویر: خط لوله سنتز غیربرخط سیاست (SG-OS) روی سوابق عملیاتی با غلبه شکست اجرا می‌شود و وزن‌های سیاست به مخزن دانش منتقل می‌گردند.",
        "بخش میانی: واحد برنامه‌ریزی سه‌مرحله‌ای (CA-EPV / PG-ALR) بدون مسدودسازی حلقه بلادرنگ اجرا می‌شود. (دقت: عدد ۰.۴۸ میلی‌ثانیه روی شکل، گردشده میانه کل ۰.۴۸۹ میلی‌ثانیه جدول ۵-۱۷ است؛ استنتاج پایه کامپایل‌شده ۰.۱۳۹ میلی‌ثانیه است.)",
    ], qa_cue="در صورت پرسش درباره عدد ۰.۴۸ روی نمودار، شفاف به جدول ۵-۱۷ ارجاع دهید: پایه ۰.۱۳۹، مسیر سریع ۰.۲۰۹، کل ۰.۴۸۹ ms.")

    # =======================================================================
    # SLIDE 17 — TIER 1: TEMPORAL SEPARATION & LOCK-FREE PLANNER
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "سطح اول: تفکیک زمانی و واحد برنامه‌ریزی بدون قفل (`RS-DRL`)", "فصل چهارم  |  معماری اجرایی سطح اول", 17, CORE_TOTAL, TOTAL_SLIDES)

    if use_anim:
        add_video_contain(
            s, ANIMS / "anim_s17_lockfree_planner.mp4", ANIMS / "anim_s17_lockfree_planner_poster.png",
            MARGIN_X, Inches(1.30), Inches(7.55), Inches(4.84),
            frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08, auto_play=autoplay,
        )
    else:
        add_image_contain(s, FIGS / "planner-internal.png", MARGIN_X, Inches(1.30), Inches(7.55), Inches(4.84),
                          frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08)

    add_card(s, Inches(8.34), Inches(1.30), Inches(4.44), Inches(4.84),
             fill_color=WHITE, border_color=BORDER, accent_color=BLUE, accent_side="top")
    add_textbox(s, Inches(8.54), Inches(1.48), Inches(4.04), Inches(0.38),
                "سه مسیر موازی و کنترل همروندی",
                size_pt=14, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_bullets(s, Inches(8.50), Inches(1.98), Inches(4.10), Inches(2.90), [
        "**مسیر ۱ — استنتاج برخط:** خواندن وزن‌های فعال با پیچیدگی `O(1)` و بدون قفل.",
        "**مسیر ۲ — آموزش پس‌زمینه:** نمونه‌برداری دسته کوچک داده، شکل‌دهی پاداش و به‌روزرسانی شبکه.",
        "**مسیر ۳ — `UPPAAL-SMC` ناهمگام:** اجرای وارسی مدل آماری در صف پس‌زمینه بدون توقف اجرا.",
        "**همگام‌سازی بدون قفل:** صف حلقه‌ای `SPSC` و تبادل تجزیه‌ناپذیر اشاره‌گر (`Atomic Pointer Swap`) برای حذف «خواندن ناقص».",
    ], size_pt=11.8, space_after_pt=10, line_spacing=1.24)

    add_rect(s, Inches(8.52), Inches(5.10), Inches(4.08), Inches(0.86),
             fill_color=BLUE_SOFT, line_color=BLUE_BORDER, line_pt=0.75, rounded=True, radius=0.06)
    add_textbox(s, Inches(8.62), Inches(5.16), Inches(3.88), Inches(0.74),
                "**دستاورد معماری (نوآوری چهارم):**\nایزولاسیون کامل مسیر کنترل بلادرنگ\nاز نوسان تأخیر آموزش و وارسی صوری",
                size_pt=10.8, color=BLUE, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.25, bold_color=FOREST)

    add_takeaway_strip(s, "**اصل طراحی:** مسیر کنترل برخط **هرگز** منتظر پایان گام یادگیری شبکه عصبی یا اتمام شبیه‌سازی‌های `UPPAAL-SMC` نمی‌ماند.",
                       top=Inches(6.34), height=Inches(0.54))
    set_notes(s, "۱.۵ دقیقه | مجموع: ۱۹:۳۸", [
        "نوآوری چهارم رساله، معماری تفکیک زمانی است که سه ریسمان را از یکدیگر جدا می‌کند.",
        "برای جلوگیری از شرایط رقابتی و خواندن ناقص (Torn Reads) هنگام جایگزینی وزن‌های شبکه، از تبادل تجزیه‌ناپذیر اشاره‌گر بدون قفل استفاده شده است.",
    ])

    # =======================================================================
    # SLIDE 18 — TIER 1 CORE: RANDOMIZED REWARD SHAPING (RS-DRL)
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "هسته سطح اول: شکل‌دهی تصادفی پاداش (`RS-DRL`)", "فصل چهارم  |  نوآوری اول", 18, CORE_TOTAL, TOTAL_SLIDES)

    # Top wide figure: reward-shaping.png (ratio 3.74 — fits full width elegantly!)
    if use_extended:
        add_video_contain(
            s, ANIMS / "anim_s18_bernoulli_shaping.mp4", ANIMS / "anim_s18_bernoulli_shaping_poster.png",
            MARGIN_X, Inches(1.26), CONTENT_W, Inches(2.58),
            frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08, auto_play=autoplay,
        )
    else:
        add_image_contain(s, FIGS / "reward-shaping.png", MARGIN_X, Inches(1.26), CONTENT_W, Inches(2.58),
                          frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.08)

    # Bottom 3 equation cards
    ey, eh = Inches(4.02), Inches(1.62)
    ew, egap = Inches(3.92), Inches(0.235)
    ex0 = SLIDE_W - MARGIN_X - ew

    eq_cards = [
        ("۱. سیگنال پاداش ترکیبی", "eq_rsdrl_mult.png", "ترکیب پاداش محیطی و تأیید صوری `UPPAAL-SMC`", EMERALD, WHITE),
        ("۲. تزریق تصادفی برنولی (احتمال `ρ`)", "eq_bernoulli_shaping.png", "در بافر بازپخش؛ شکست تقارن گرادیان برای `rₜ = 0`", GOLD, GOLD_SOFT),
        ("۳. هدف بلمن شکل‌یافته", "eq_bellman_target.png", "تزریق خوش‌بینی کنترل‌شده به تخمین ارزش عمل", BLUE, BLUE_SOFT),
    ]
    s18_groups = []
    for i, (et, ef, ed, ac, fc) in enumerate(eq_cards):
        g_start = len(s.shapes)
        x = ex0 - i * (ew + egap)
        add_card(s, x, ey, ew, eh, fill_color=fc, border_color=BORDER,
                 accent_color=ac, accent_side="top", accent_thickness=0.065)
        add_textbox(s, x + Inches(0.14), ey + Inches(0.14), ew - Inches(0.28), Inches(0.32),
                    et, size_pt=12, color=ac, bold=True, align=PP_ALIGN.RIGHT)
        add_equation(s, EQS / ef, x + Inches(0.16), ey + Inches(0.48), ew - Inches(0.32), Inches(0.76), max_scale_h_in=0.68)
        add_textbox(s, x + Inches(0.14), ey + Inches(1.24), ew - Inches(0.28), Inches(0.30),
                    ed, size_pt=9.9, color=MUTED, align=PP_ALIGN.CENTER)
        s18_groups.append(list(s.shapes)[g_start:])
    if use_anim:
        add_ooxml_fade_sequence(s, s18_groups)

    # Bottom concise intuition strip
    add_rect(s, MARGIN_X, Inches(5.78), CONTENT_W, Inches(0.46), fill_color=WHITE,
             line_color=BORDER, line_pt=0.65, rounded=True, radius=0.08)
    add_textbox(s, MARGIN_X + Inches(0.2), Inches(5.80), CONTENT_W - Inches(0.4), Inches(0.42),
                "**چرا کار می‌کند؟**  (۱) خروج خودکار از بهینه محلی بدون بازآموزی  |  (۲) شکستن همبستگی زمانی شکست‌ها در محیط غیرایستا  |  (۳) مستقل از مختصات دقیق هدف (برخلاف `HER`)",
                size_pt=11.3, color=INK, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, bold_color=FOREST)

    add_takeaway_strip(s, "**مقدار بهینه تجربی:**  `ρ = 0.30` موازنه مناسب میان سرعت خروج از بهینه‌های محلی و پایداری همگرایی مجانبی را فراهم می‌کند.",
                       top=Inches(6.36), height=Inches(0.50), fill=GOLD_SOFT, accent=GOLD, size_pt=11.8)
    set_notes(s, "۱.۸ دقیقه | مجموع: ۲۱:۲۶", [
        "ایده اصلی RS-DRL بسیار ساده و هوشمندانه است: روی گذارهای ناموفق با پاداش صفر در بافر بازپخش، با احتمال برنولی ρ پاداش خوش‌بینانه ۱.۰ تزریق می‌شود.",
        "این کار بدون نیاز به دانش دامنه یا مختصات دقیق هدف، عامل را از بهینه محلی خارج می‌کند و همبستگی زمانی شکست‌ها را می‌شکند.",
        "بخش سیگنال صوری (r_smc) در اسلاید بعدی تشریح می‌شود.",
    ])

    # =======================================================================
    # SLIDE 19 — ASYNC UPPAAL-SMC & CHERNOFF-HOEFFDING BOUND
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "وارسی مدل آماری ناهمگام (`UPPAAL-SMC`) و کران چرنوف-هوفدینگ", "فصل چهارم  |  نوآوری دوم", 19, CORE_TOTAL, TOTAL_SLIDES)

    add_image_contain(s, FIGS / "fig_chernoff_sample_bound.png", MARGIN_X, Inches(1.28), CONTENT_W, Inches(3.28),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    # Two equation cards underneath
    add_card(s, SLIDE_W - MARGIN_X - Inches(7.35), Inches(4.74), Inches(7.35), Inches(1.42),
             fill_color=WHITE, border_color=BORDER, accent_color=EMERALD, accent_side="right")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(7.15), Inches(4.84), Inches(6.95), Inches(0.32),
                "**ناورداهای ایمنی زمان‌مقید (`PCTL/MITL`) و ترکیب عطفی `K` قید:**",
                size_pt=11.8, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_equation(s, EQS / "eq_pctl_smc.png", SLIDE_W - MARGIN_X - Inches(7.15), Inches(5.16), Inches(6.95), Inches(0.62), max_scale_h_in=0.58)
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(7.15), Inches(5.80), Inches(6.95), Inches(0.28),
                "`r_smc = 1` تنها در صورتی برقرار است که هر `K` قید با حداقل احتمال `p_min` در افق `T` ارضا شوند.",
                size_pt=10.2, color=MUTED, align=PP_ALIGN.RIGHT)

    add_card(s, MARGIN_X, Inches(4.74), Inches(4.62), Inches(1.42),
             fill_color=GOLD_SOFT, border_color=GOLD_BORDER, accent_color=GOLD, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.16), Inches(4.84), Inches(4.30), Inches(0.30),
                "**کران نمونه‌برداری چرنوف-هوفدینگ:**",
                size_pt=11.8, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_equation(s, EQS / "eq_chernoff.png", MARGIN_X + Inches(0.16), Inches(5.14), Inches(4.30), Inches(0.66), max_scale_h_in=0.62)
    add_textbox(s, MARGIN_X + Inches(0.16), Inches(5.80), Inches(4.30), Inches(0.28),
                "در `DeltaIoT`: `N_sim = 4,612`  ←  تأخیر **`3.82 s`**",
                size_pt=10.4, color=CRIMSON, bold=True, align=PP_ALIGN.CENTER)

    add_takeaway_strip(s, "**گلوگاه زمانی اثبات‌شده:** اجرای `3.82 s` ابزار `UPPAAL-SMC` در برابر سقف **۵۰ میلی‌ثانیه** پروازی (**۷۶ برابر کندتر**) ← **ضرورت جداسازی ناهمگام در پس‌زمینه.**",
                       top=Inches(6.34), height=Inches(0.54), fill=CRIMSON_SOFT, accent=CRIMSON, size_pt=11.5)
    set_notes(s, "۱.۷ دقیقه | مجموع: ۲۳:۰۸", [
        "نمودار (الف) رشد غیرخطی تعداد شبیه‌سازی مونت‌کارلو را بر حسب نصف پهنای بازه اطمینان δ و سطح خطای معناداری α نشان می‌دهد.",
        "در نمودار (ب) تأخیر واقعی چند ثانیه‌ای UPPAAL-SMC (مثلاً ۳.۸۲ ثانیه برای ۴۶۱۲ شبیه‌سازی) با مهلت ۵۰ میلی‌ثانیه‌ای مقایسه شده است.",
        "نتیجه: وارسی مدل آماری در سطح اول به‌صورت ناهمگام و بدون مسدودسازی مسیر برخط اجرا می‌شود.",
    ])

    # =======================================================================
    # SLIDE 20 — BRIDGE: WHY TIER 1 ALONE FAILS HARD-RT CPS -> TIER 2
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "چرا سطح اول به‌تنهایی در سیستم‌های فیزیکی-سایبری کافی نیست؟", "فصل چهارم  |  گذار به معماری دوسطحی RS-DRL+", 20, CORE_TOTAL, TOTAL_SLIDES)

    add_rtl_table(
        s, MARGIN_X, Inches(1.42), CONTENT_W, Inches(3.25),
        headers=["بُعد سه‌گانه در `CPS`", "محدودیت `RS-DRL` (سطح اول)", "پاسخ معماری دوسطحی `RS-DRL+` (سطح دوم)"],
        rows=[
            ["**۱. مهلت زمانی سخت**\n(`20–50 ms`)",
             "`UPPAAL-SMC` حدود `3.82 s` زمان می‌برد؛ پالایش همه‌جانبه `Shield` در پایتون `133.2 ms` است.",
             "**الگوی `CA-EPV` (`PG-ALR`):**\nمدل‌های جانشین برداری + همسایگی `Top-m` (`0.489 ms` میانه)"],
            ["**۲. غلبه شدید شکست**\n(`90.98%` نقض)",
             "تزریق یکنواخت `ρ = 0.30` به تمامی شکست‌ها؛ برخورد فاجعه‌بار = نقض جزئی.",
             "**الگوی `SG-OS` (`MU-RS-DRL` / `CM-RS-DRL`):**\nحاشیه بازیابی پیوسته `M(s,a)` + مشوق مطلوبیت `U_inc(a)`"],
            ["**۳. شکاف واقعیت**\n(جانشین vs. `6-DOF`)",
             "فیلتر ایمنی صرفاً متکی به مدل جانشین دچار افت **`−11 pp`** (`76% → 65%`) در پرواز شد.",
             "**دروازه تنش + قاعده محافظت‌شده (گزاره ۲):**\nحفظ سازگاری و کران‌دار بودن افت فیزیکی در `±εₘₐₓ`"],
        ],
        col_widths_frac=[0.22, 0.38, 0.40],
        highlight_rows=(),
        header_size=11.6, body_size=11.2, header_height_in=0.50, row_height_in=0.90,
    )

    # Subsumption equation card at bottom
    add_card(s, MARGIN_X, Inches(4.92), CONTENT_W, Inches(1.22),
             fill_color=GOLD_SOFT, border_color=GOLD_BORDER, accent_color=GOLD, accent_side="right")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(4.6), Inches(5.04), Inches(4.30), Inches(0.98),
                "**اصل شمول معماری (`Subsumption Principle`):**\nمعماری `RS-DRL+` یک جایگزین جداگانه نیست؛\nدر حالت خاص، **دقیقاً به `RS-DRL` کاهش می‌یابد.**",
                size_pt=12.4, color=FOREST, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.28, bold_color=GOLD)
    add_equation(s, EQS / "eq_subsumption.png", MARGIN_X + Inches(0.25), Inches(5.06), Inches(7.2), Inches(0.94), max_scale_h_in=0.80)

    add_takeaway_strip(s, "**ساختار سطح دوم:**  دو الگوی مستقل از دامنه (`SG-OS` برای آموزش غیربرخط و `CA-EPV` برای اجرای بلادرنگ) بر فراز هسته `RS-DRL`.",
                       top=Inches(6.34), height=Inches(0.54))
    set_notes(s, "۱.۰ دقیقه | مجموع: ۲۴:۰۸", [
        "این اسلاید پل منطقی میان سطح اول و سطح دوم است و از اصل شمول معماری پرده برمی‌دارد.",
        "اگر حاشیه بازیابی و مطلوبیت برابر ۱ شوند و تنش محیطی پایین بماند، RS-DRL+ دقیقاً همان رفتار RS-DRL را بازتولید می‌کند.",
    ])

    # =======================================================================
    # SLIDE 21 — PATTERN 1 (SG-OS): MU-RS-DRL
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "الگوی اول (`SG-OS`): روش `MU-RS-DRL` (حاشیه بازیابی و مطلوبیت)", "فصل چهارم  |  نوآوری پنجم", 21, CORE_TOTAL, TOTAL_SLIDES)

    # Right column: 4 XeLaTeX equations stacked cleanly
    eq_w = Inches(6.25)
    eq_x = SLIDE_W - MARGIN_X - eq_w
    specs = [
        ("۱. حاشیه بازیابی انحرافات مرزی (پهنا و عمق نقض)", "eq_mu_margin.png", "اگر `n_sat = 0` شود (شکست فاجعه‌بار)، `M = 0` ← بدون تزریق خوش‌بینی!", EMERALD, WHITE, 1.15),
        ("۲. مشوق مطلوبیت اقدام (پیشگیری از رفتار انفعالی)", "eq_mu_util.png", "امتیاز بیشتر به آرایش متراکم و سرعت‌های مأموریت‌محور", BLUE, BLUE_SOFT, 1.00),
        ("۳. احتمال شکل‌دهی هدایت‌شده", "eq_mu_prob.png", "تلفیق پیوسته حاشیه بازیابی و مطلوبیت با وزن `γ_u = 0.40`", GOLD, GOLD_SOFT, 1.02),
        ("۴. پاداش خوش‌بینانه پویا", "eq_mu_ropt.png", "بازه `[0.30, 0.70]` متناسب با مطلوبیت اقدام (جایگزین `1.0` ثابت)", FOREST, SAGE, 0.96),
    ]
    cy = Inches(1.28)
    s21_groups = []
    for title_e, fn, desc_e, ac, fc, h_in in specs:
        g_start = len(s.shapes)
        h = Inches(h_in)
        add_card(s, eq_x, cy, eq_w, h, fill_color=fc, border_color=BORDER,
                 accent_color=ac, accent_side="right", accent_thickness=0.065)
        add_textbox(s, eq_x + Inches(0.14), cy + Inches(0.06), eq_w - Inches(0.30), Inches(0.26),
                    title_e, size_pt=10.5, color=ac, bold=True, align=PP_ALIGN.RIGHT)
        add_equation(s, EQS / fn, eq_x + Inches(0.14), cy + Inches(0.31), eq_w - Inches(0.28), h - Inches(0.56),
                     max_scale_h_in=h_in - 0.50)
        add_textbox(s, eq_x + Inches(0.14), cy + h - Inches(0.26), eq_w - Inches(0.30), Inches(0.22),
                    desc_e, size_pt=8.9, color=MUTED, align=PP_ALIGN.RIGHT)
        cy += h + Inches(0.14)
        s21_groups.append(list(s.shapes)[g_start:])
    if use_anim:
        add_ooxml_fade_sequence(s, s21_groups)

    # Left column: canonical Ch. 4 Fig. 4-8 (fig_failure_selection_mechanism.png) + TD loss badge
    add_image_contain(s, FIGS / "fig_failure_selection_mechanism.png", MARGIN_X, Inches(1.36), Inches(5.72), Inches(3.26),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)
    add_textbox(s, MARGIN_X, Inches(4.68), Inches(5.72), Inches(0.50),
                "شکل ۴-۸: (الف) احتمال شکل‌دهی بر حسب قیود ارضاشده و انحراف مرزی؛\n(ب) پاداش خوش‌بینانه پویا متناسب با مشوق مطلوبیت (`[0.30, 0.70]`)",
                size_pt=9.1, color=MUTED, align=PP_ALIGN.CENTER, line_spacing=1.18)

    add_card(s, MARGIN_X, Inches(5.26), Inches(5.72), Inches(0.92),
             fill_color=WHITE, border_color=BORDER, accent_color=EMERALD, accent_side="top")
    add_textbox(s, MARGIN_X + Inches(0.14), Inches(5.32), Inches(5.44), Inches(0.24),
                "**تابع زیان تفاضل زمانی (`TD-Loss`) در سنتز غیربرخط:**", size_pt=10.0, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)
    add_equation(s, EQS / "eq_td_loss.png", MARGIN_X + Inches(0.14), Inches(5.54), Inches(5.44), Inches(0.58), max_scale_h_in=0.52)

    add_takeaway_strip(s, "**دستاورد کلیدی:**  `MU-RS-DRL` با حذف شکست‌های فاجعه‌بار و مشوق مطلوبیت، **`93.5%` آرایش متراکم** و مطلوبیت `d_norm = 0.6407` ایجاد می‌کند.",
                       top=Inches(6.36), height=Inches(0.50), size_pt=11.6)
    set_notes(s, "۱.۸ دقیقه | مجموع: ۲۵:۵۶", [
        "چهار جزء MU-RS-DRL را از بالا به پایین مرور می‌کنیم: حاشیه بازیابی دو بعد دارد — پهنا (n_sat/K) و عمق انحراف (exp(−Δ_def/σ_Δ)).",
        "اگر هیچ قیدی ارضا نشود (n_sat=0)، احتمال شکل‌دهی دقیقاً صفر می‌شود و شکست‌های فاجعه‌بار هرگز پاداش مثبت نمی‌گیرند.",
        "همچنین پاداش خوش‌بینانه پویا به جای مقدار ثابت ۱.۰ به مطلوبیت اقدام گره می‌خورد تا عامل به سمت سیاست‌های انفعالی (توقف یا پرواز کند) سوق پیدا نکند.",
    ])

    # =======================================================================
    # SLIDE 22 — PATTERN 1: CM-RS-DRL & DOMAIN-AGNOSTIC CONTRACTS
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "روش مکمل `CM-RS-DRL` و قراردادهای معماری مستقل از دامنه", "فصل چهارم  |  الگوی `SG-OS` و قابلیت انتقال", 22, CORE_TOTAL, TOTAL_SLIDES)

    # Top card: CM-RS-DRL buffer formula
    add_card(s, MARGIN_X, Inches(1.28), CONTENT_W, Inches(1.52),
             fill_color=SAGE, border_color=BORDER, accent_color=EMERALD, accent_side="right")
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(4.55), Inches(1.40), Inches(4.25), Inches(1.28),
                "**`CM-RS-DRL` (بافرسازی حاشیه اطمینان):**\nفاصله ایمن گذارها از مرز آستانه `τₖ` را\nدر بازه `[0, 1]` پاداش‌دهی می‌کند.\nنتیجه در `DARTSim`: پایین‌ترین انحراف معیار\n(**`σ = 0.0870`** و مطلوبیت **`0.6422`**)",
                size_pt=11.6, color=FOREST, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.28, bold_color=EMERALD)
    add_equation(s, EQS / "eq_cm_buffer.png", MARGIN_X + Inches(0.25), Inches(1.40), Inches(7.35), Inches(1.28), max_scale_h_in=1.18)

    add_textbox(s, MARGIN_X, Inches(2.94), CONTENT_W, Inches(0.32),
                "**قراردادهای معماری مستقل از دامنه (جدول ۴-۴ رساله) — بدون تغییر کد هسته میان `DARTSim` و `DeltaIoT`:**",
                size_pt=12.2, color=FOREST, bold=True, align=PP_ALIGN.RIGHT)

    add_rtl_table(
        s, MARGIN_X, Inches(3.30), CONTENT_W, Inches(2.88),
        headers=["عنصر معماری", "قرارداد انتزاعی مستقل از دامنه", "نگاشت در `DARTSim`", "نگاشت در `DeltaIoT`"],
        rows=[
            ["فضای حالت (`S`)", "`S = CF × OF` نرمال‌شده", "سرعت/آرایش/`ECM` + باد/رادار", "توان/پخش + `SNR`/بار ترافیک"],
            ["الزامات کیفی (`R`)", "`K` قید با آستانه‌های `τₖ`", "`12` الزام شناسایی و اجتناب", "اتلاف بسته، تأخیر، انرژی"],
            ["حاشیه بازیابی (`M`)", "عمق و پهنای نقض مرزی", "فاصله احتمالاتی از برخورد", "انحراف از آستانه‌های `TT/TTS`"],
            ["مشوق مطلوبیت (`U_inc`)", "نسبت توان‌دار در `[0, 1]`", "کاور اهداف و صرفه‌جویی `ECM`", "تعادل پارتوی انرژی و تحویل"],
            ["دروازه تنش (`E`)", "ترکیب وزنی عوامل `OF`", "تلاطم باد و چگالی رادار", "تداخل رادیویی شدید (`44%` چرخه)"],
            ["زیرفضای حساسیت (`S_XAI`)", "`Top-m` ابعاد با `TreeSHAP`", "`m=3` (`ECM`، آرایش، سرعت)", "پیوندهای حساس گلوگاه"],
        ],
        col_widths_frac=[0.20, 0.28, 0.26, 0.26],
        header_size=10.8, body_size=10.2, header_height_in=0.44, row_height_in=0.405,
    )

    add_takeaway_strip(s, "**قابلیت استفاده مجدد:** با پیاده‌سازی همین ۶ رابط انتزاعی، الگوهای `SG-OS` و `CA-EPV` بدون بازنویسی هسته از `DARTSim` به `DeltaIoTv2` منتقل شدند.",
                       top=Inches(6.36), height=Inches(0.50), size_pt=11.5)
    set_notes(s, "۱.۲ دقیقه | مجموع: ۲۷:۰۸", [
        "CM-RS-DRL مکمل MU-RS-DRL است و به‌جای تمرکز صرف بر گذارهای ناموفق، حاشیه اطمینان گذارهای موفق را نیز تقویت می‌کند تا سیاست از مرزهای آسیب‌پذیر فاصله بگیرد.",
        "جدول پایین راز انتقال‌پذیری معماری است: جداسازی کامل قراردادهای ریاضی الگوها از جزئیات حوزه کاربرد.",
    ])

    # =======================================================================
    # SLIDE 23 — PATTERN 2 (CA-EPV): PG-ALR 3-STAGE HIERARCHY
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "الگوی دوم (`CA-EPV`): سلسله‌مراتب سه‌مرحله‌ای `PG-ALR`", "فصل چهارم  |  نوآوری ششم (سازوکار اجرا)", 23, CORE_TOTAL, TOTAL_SLIDES)

    if use_anim:
        add_video_contain(
            s, ANIMS / "anim_s23_pgalr_elastic.mp4", ANIMS / "anim_s23_pgalr_elastic_poster.png",
            MARGIN_X, Inches(1.26), Inches(6.95), Inches(4.88),
            frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06, auto_play=autoplay,
        )
    else:
        add_image_contain(s, FIGS / "fig_decision_hierarchy_flowchart.png", MARGIN_X, Inches(1.26), Inches(6.95), Inches(4.88),
                          frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    # Right column: 3 stage cards + Gate formula
    sx = Inches(7.76)
    sw = Inches(5.02)
    stages_info = [
        ("مرحله ۱ — استنتاج پیشنهاد پایه (`O(1)`)",
         "شبکه سیاست `Q_MU` اقدام اولیه `a₀ = argmax Q(s,a)` را در **`0.139 ms`** (مسیر سریع `0.209 ms`) تولید می‌کند.",
         BLUE, BLUE_SOFT),
        ("مرحله ۲ — دروازه حاشیه ایمنی و تنش محیطی",
         "اگر `Δ_min(s, a₀) ≥ 0` **و** `E(of) ≤ ε_threshold` باشد، اقدام `a₀` فوراً روی **مسیر سریع** اجرا می‌شود.",
         EMERALD, SAGE),
        ("مرحله ۳ — پالایش محلی ۱-گام مبتنی بر `TreeSHAP`",
         "در شرایط تنش یا نقض پیش‌بینی‌شده، تنها `Top-m` بعد حساس (`m = 3`) با همسایگی ۱-گام ارزیابی برداری (`SIMD`) می‌شوند (میانه **`0.509 ms`**).",
         GOLD, GOLD_SOFT),
    ]
    sy_cur = Inches(1.28)
    for st_t, st_d, ac, fc in stages_info:
        add_card(s, sx, sy_cur, sw, Inches(1.18), fill_color=fc, border_color=BORDER,
                 accent_color=ac, accent_side="right", accent_thickness=0.075)
        add_textbox(s, sx + Inches(0.14), sy_cur + Inches(0.10), sw - Inches(0.32), Inches(0.30),
                    st_t, size_pt=12.0, color=ac, bold=True, align=PP_ALIGN.RIGHT)
        add_textbox(s, sx + Inches(0.14), sy_cur + Inches(0.42), sw - Inches(0.32), Inches(0.66),
                    st_d, size_pt=11.0, color=INK, align=PP_ALIGN.RIGHT, line_spacing=1.22, bold_color=FOREST)
        sy_cur += Inches(1.30)

    # Gate equation card
    add_card(s, sx, Inches(5.20), sw, Inches(0.94), fill_color=WHITE, border_color=BORDER,
             accent_color=FOREST, accent_side="top")
    add_equation(s, EQS / "eq_margin_gate.png", sx + Inches(0.14), Inches(5.28), sw - Inches(0.28), Inches(0.76), max_scale_h_in=0.66)

    add_takeaway_strip(s, "**ماهیت کشسان (`Elastic`):** در شرایط عادی، مسیر سریع در **`0.209 ms`** پاسخ می‌دهد؛ در تنش شدید، پالایش هرزمانی حداکثر در **`0.977 ms`** (کامپایل‌شده) قطعی می‌شود.",
                       top=Inches(6.34), height=Inches(0.54), size_pt=11.5)
    set_notes(s, "۱.۶ دقیقه | مجموع: ۲۸:۴۴", [
        "PG-ALR قلب الگوی CA-EPV است که سه مرحله کشسان را پیاده‌سازی می‌کند.",
        "دروازه تنش محیطی (E(of)) با آستانه ۰.۶۰ تصمیم می‌گیرد که آیا نیاز به پالایش محلی وجود دارد یا خیر.",
        "دقت کنید: کلمه «کشسان» یعنی عمق ارزیابی متناسب با تنش محیطی تغییر می‌کند، اما سقف زمانی همواره ثابت و مقید باقی می‌ماند.",
    ])

    # =======================================================================
    # SLIDE 24 — PROPOSITION 1: CARDINALITY & O(m·K) BOUND
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "گزاره ۱: کران اندازه همسایگی و پیچیدگی خطی `O(m·K)`", "فصل چهارم  |  تحلیل صوری پیچیدگی", 24, CORE_TOTAL, TOTAL_SLIDES)

    # Top Proposition Statement Card (parchment)
    add_card(s, MARGIN_X, Inches(1.26), CONTENT_W, Inches(1.48),
             fill_color=GOLD_SOFT, border_color=GOLD, accent_color=GOLD,
             accent_side="right", accent_thickness=0.09, line_pt=1.3)
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(6.25), Inches(1.38), Inches(5.95), Inches(1.24),
                "**گزاره ۱ (کران کاردینالیتی زیرفضای حساسیت):**\nمحدودسازی پالایش به گام‌های ۱-سطحی روی `m` بعد با بیشترین حساسیت `TreeSHAP` با نُرم `L₁`، شمار کاندیداها را مستقل از ابعاد فضای عمل (`d_A`) کران‌دار می‌کند. در مرزهای فیزیکی یا متغیر دودویی (`ECM`)، نامساوی **اکیداً** کمتر از `2m + 1` است.",
                size_pt=11.4, color=FOREST, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE,
                line_spacing=1.30, bold_color=GOLD)
    add_equation(s, EQS / "eq_prop1_bound.png", MARGIN_X + Inches(0.24), Inches(1.48), Inches(5.70), Inches(1.02), max_scale_h_in=0.72)

    # Main visual: fig_proposition1_bound.png
    if use_anim:
        add_video_contain(
            s, ANIMS / "anim_s24_prop1_l1_pruning.mp4", ANIMS / "anim_s24_prop1_l1_pruning_poster.png",
            MARGIN_X, Inches(2.90), CONTENT_W, Inches(3.32),
            frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06, auto_play=autoplay,
        )
    else:
        add_image_contain(s, FIGS / "fig_proposition1_bound.png", MARGIN_X, Inches(2.90), CONTENT_W, Inches(3.32),
                          frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    add_takeaway_strip(s, "**تأثیر در عمل (`m = 3`):**  در `DeltaIoTv2` (`d_A = 37`) جستجوی `L∞` برابر **`4.5 × 10¹⁷`** کاندیدا است؛ گزاره ۱ آن را به حداکثر **`7` کاندیدا** (میانگین `4.6` در `DARTSim`) کاهش می‌دهد.",
                       top=Inches(6.36), height=Inches(0.50), fill=SAGE, accent=EMERALD, size_pt=11.4)
    set_notes(s, "۱.۵ دقیقه | مجموع: ۳۰:۱۴", [
        "نمودار (الف) ساختار هندسی ابرلوزی L1 حول پیشنهاد پایه a_0 را نشان می‌دهد؛ حرکت‌های قطری و نقاط بیرون از مرز فیزیکی حذف می‌شوند.",
        "نمودار (ب) مقایسه لگاریتمی رشد کاندیداها است: جستجوی کامل مکعبی (قرمز) به صورت نمایی منفجر می‌شود، اما کران سبز (2m+1 ≤ 7) مستقل از تعداد ابعاد فضای عمل ثابت می‌ماند.",
        "جزئیات اثبات ریاضی در اسلاید پشتیبان B3 موجود است.",
    ])

    # =======================================================================
    # SLIDE 25 — PROPOSITION 2: SAFETY PRESERVATION & REALITY-GAP BOUND
    # =======================================================================
    s = prs.slides.add_slide(prs.slide_layouts[6])
    apply_content_chrome(s, "گزاره ۲: حفظ ایمنی و کران خطای ناشی از شکاف واقعیت", "فصل چهارم  |  تضمین صوری ایمنی", 25, CORE_TOTAL, TOTAL_SLIDES)

    # Top Proposition Card with two equations
    add_card(s, MARGIN_X, Inches(1.26), CONTENT_W, Inches(1.48),
             fill_color=GOLD_SOFT, border_color=GOLD, accent_color=EMERALD,
             accent_side="right", accent_thickness=0.09, line_pt=1.3)
    add_equation(s, EQS / "eq_prop2_main.png", SLIDE_W - MARGIN_X - Inches(6.05), Inches(1.38), Inches(5.75), Inches(0.60), max_scale_h_in=0.52)
    g_s25_clauses = len(s.shapes)
    add_textbox(s, SLIDE_W - MARGIN_X - Inches(6.05), Inches(2.02), Inches(5.75), Inches(0.64),
                "**۱.** اقدام سازگار هرگز به ناسازگار تبدیل نمی‌شود (عدم تضعیف ایمنی).\n**۲.** افت فیزیکی شاخه سازگار در **`−ε_max`** مهار می‌شود؛ در انحراف شدید (`< −2ε_max`) بهبود قطعی است.",
                size_pt=10.5, color=FOREST, align=PP_ALIGN.RIGHT, line_spacing=1.24, bold_color=EMERALD)
    s25_clauses_shapes = list(s.shapes)[g_s25_clauses:]
    add_equation(s, EQS / "eq_alr_selection.png", MARGIN_X + Inches(0.20), Inches(1.36), Inches(5.85), Inches(1.28), max_scale_h_in=1.18)

    # Geometric Reality-Gap Plot
    add_image_contain(s, FIGS / "fig_proposition2_reality_gap.png", MARGIN_X, Inches(2.90), CONTENT_W, Inches(3.32),
                      frame=True, frame_bg=WHITE, border_color=BORDER, pad=0.06)

    g_s25_take = len(s.shapes)
    add_takeaway_strip(s, "**قاعده انتخاب محافظت‌شده و مشروط به تنش محیطی:**  حتی در شاخه پشتیبان (`N_sat = ∅`)، افت میانگین حاشیه فیزیکی حداکثر `2ε_max` است (**اثبات کامل: اسلاید B3**).",
                       top=Inches(6.36), height=Inches(0.50), fill=SAGE, accent=EMERALD, size_pt=11.4)
    s25_take_shapes = list(s.shapes)[g_s25_take:]
    if use_anim:
        add_ooxml_fade_sequence(s, [s25_clauses_shapes, s25_take_shapes])
    set_notes(s, "۱.۵ دقیقه | مجموع: ۳۱:۴۴", [
        "گزاره ۲ دو دستاورد کلیدی دارد: در فضای مدل جانشین، ایمنی و تابع هدف مشروط به تنش محیطی هرگز کاهش نمی‌یابند.",
        "در فضای فیزیکی واقعی با کران خطای واسنجی ε_max، نمودار فاز-فضای (الف) نشان می‌دهد که افت حاشیه ایمنی فیزیکی در سقف −ε_max مهار می‌شود.",
        "در نمودار (ب) نیز کران افت مطلوبیت نهایی حداکثر برابر با 2·λ_tie·ε_max است.",
    ], qa_cue="در صورت پرسش درباره ε_max: مقدار آن خطای یکنواخت واسنجی مدل جانشین نسبت به شبیه‌ساز فیزیکی است (جزئیات نامساوی‌های اثبات در اسلاید B3).")
