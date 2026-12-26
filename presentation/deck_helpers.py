# -*- coding: utf-8 -*-
"""TMU PhD Defense design system & strict OOXML RTL helpers for python-pptx."""

from __future__ import annotations

import re
from pathlib import Path
from typing import Iterable, Sequence

from lxml import etree
from PIL import Image
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

# ---------------------------------------------------------------------------
# Slide geometry (16:9 widescreen)
# ---------------------------------------------------------------------------
SLIDE_W = Inches(13.333)
SLIDE_H = Inches(7.500)
MARGIN_X = Inches(0.55)
CONTENT_TOP = Inches(1.22)
CONTENT_BOTTOM = Inches(6.92)
CONTENT_W = SLIDE_W - 2 * MARGIN_X

# ---------------------------------------------------------------------------
# Brand Palette — derived directly from official Tarbiat Modares Univ. crest
# ---------------------------------------------------------------------------
FOREST = RGBColor(0x07, 0x3B, 0x26)      # Cover & section dividers
EMERALD = RGBColor(0x0B, 0x5D, 0x3B)     # Primary TMU green
EMERALD_MID = RGBColor(0x14, 0x7A, 0x4F) # Accent green
GOLD = RGBColor(0xB8, 0x86, 0x2B)        # Official antique gold
GOLD_LIGHT = RGBColor(0xD9, 0xB2, 0x5F)  # Highlight gold on dark bg
GOLD_SOFT = RGBColor(0xFB, 0xF6, 0xEA)   # Parchment card fill (propositions/math)
GOLD_BORDER = RGBColor(0xE2, 0xCC, 0x99)

CANVAS = RGBColor(0xF8, 0xFA, 0xF9)      # Clean alabaster slide background
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
SAGE = RGBColor(0xEB, 0xF3, 0xEF)        # Soft sage card / alt table row
SAGE_DEEP = RGBColor(0xD7, 0xE7, 0xDF)   # Highlighted proposed-method row
BORDER = RGBColor(0xD4, 0xDF, 0xDA)      # Subtle hairline border

INK = RGBColor(0x1A, 0x24, 0x21)         # Rich charcoal-green body ink
MUTED = RGBColor(0x52, 0x60, 0x5B)       # Captions, eyebrows, footers
MUTED_LIGHT = RGBColor(0xC9, 0xD8, 0xD1) # Secondary ink on dark emerald

BLUE = RGBColor(0x1B, 0x5E, 0x8A)        # Tier 1 / RS-DRL / fast path
BLUE_SOFT = RGBColor(0xEB, 0xF3, 0xF8)
BLUE_BORDER = RGBColor(0xB8, 0xD3, 0xE5)

CRIMSON = RGBColor(0xB4, 0x3B, 0x2E)     # Failures / deadlines / reality gap
CRIMSON_SOFT = RGBColor(0xFB, 0xEE, 0xEC)
CRIMSON_BORDER = RGBColor(0xE8, 0xBD, 0xB7)

# Typography
FA_FONT = "Vazirmatn"
EN_FONT = "Vazirmatn"  # Vazirmatn ships harmonious Latin & Persian metrics!

A_NS = "http://schemas.openxmlformats.org/drawingml/2006/main"
P_NS = "http://schemas.openxmlformats.org/presentationml/2006/main"

# ---------------------------------------------------------------------------
# Numeral helper
# ---------------------------------------------------------------------------
_FA_TRANS = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")


def fa_num(val: int | str) -> str:
    return str(val).translate(_FA_TRANS)


# ---------------------------------------------------------------------------
# Slide transitions (subtle Fade only)
# ---------------------------------------------------------------------------
def add_fade_transition(slide, speed: str = "fast") -> None:
    sld = slide._element
    # Remove any existing transition element
    for old in sld.findall(f"{{{P_NS}}}transition"):
        sld.remove(old)
    trans = etree.Element(f"{{{P_NS}}}transition")
    trans.set("spd", speed)
    etree.SubElement(trans, f"{{{P_NS}}}fade")
    # Insert right after cSld (before timing/extLst)
    csld = sld.find(f"{{{P_NS}}}cSld")
    idx = list(sld).index(csld) + 1 if csld is not None else len(sld)
    # skip clrMapOvr if present
    while idx < len(sld) and sld[idx].tag.endswith("clrMapOvr"):
        idx += 1
    sld.insert(idx, trans)


# ---------------------------------------------------------------------------
# Low-level OOXML RTL & BiDi text helpers
# ---------------------------------------------------------------------------
def set_run_font(run, font_name: str, size_pt: float, color: RGBColor,
                 bold: bool = False, italic: bool = False,
                 lang: str = "fa-IR", superscript: bool = False) -> None:
    run.font.name = font_name
    run.font.size = Pt(size_pt)
    run.font.bold = bold
    run.font.italic = italic
    run.font.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    rPr.set("lang", lang)
    if superscript:
        rPr.set("baseline", "30000")
    else:
        if "baseline" in rPr.attrib:
            del rPr.attrib["baseline"]
    # Ensure latin, cs, ea all map cleanly so PowerPoint & LibreOffice agree
    for tag in ("latin", "cs", "ea"):
        el = rPr.find(qn(f"a:{tag}"))
        if el is None:
            el = etree.SubElement(rPr, qn(f"a:{tag}"))
        el.set("typeface", font_name)


def set_paragraph_rtl(p, align=PP_ALIGN.RIGHT, space_after_pt: float = 0,
                      space_before_pt: float = 0, line_spacing: float = 1.18,
                      rtl: bool = True) -> None:
    p.alignment = align
    p.space_after = Pt(space_after_pt)
    p.space_before = Pt(space_before_pt)
    p.line_spacing = line_spacing
    pPr = p._p.get_or_add_pPr()
    pPr.set("rtl", "1" if rtl else "0")
    # Default algn synchronized with rtl
    algn_map = {
        PP_ALIGN.RIGHT: "r",
        PP_ALIGN.LEFT: "l",
        PP_ALIGN.CENTER: "ctr",
        PP_ALIGN.JUSTIFY: "just",
    }
    if align in algn_map:
        pPr.set("algn", algn_map[align])


# Tokenize markup: **bold** and `LTR` inline tokens, plus auto-detect RS-DRL+
_INLINE_RE = re.compile(r"(\*\*.*?\*\*|`[^`]+`)", re.DOTALL)
# Auto-wrap RS-DRL+ inside LTR runs cleanly with superscript +
_LATIN_PLUS_RE = re.compile(r"(RS-DRL\+)")

# Left-to-Right Isolate + Mark strategy: use U+200E (LRM) which is universally
# supported by PowerPoint, LibreOffice, PDF export, and Windows Uniscribe.
LRM = "\u200e"
NBSP = "\u00a0"


def _clean_ltr_text(text: str) -> str:
    """Protect short LTR expressions from RTL mirroring and awkward line breaks."""
    # Replace ASCII minus with proper typographic minus? Keep minus as U+2212 cleanly.
    # Glue numbers to trailing short units/words inside explicit LTR tokens with NBSP.
    t = re.sub(r"(\d)\s+(ms|s|MB|KB|GB|pp|m/s|C|×|vs\.|max)\b", rf"\1{NBSP}\2", text)
    # Glue comparators (<, >, ≤, ≥, ≈, ±) to following operand so they never orphan/mirror
    t = re.sub(r"([<>≤≥≈±])\s+", rf"\1{NBSP}", t)
    # Glue short expressions like "20–50 ms" / "m = 3"
    t = t.replace(" = ", f"{NBSP}={NBSP}").replace(" vs. ", f"{NBSP}vs.{NBSP}")
    return f"{LRM}{t}{LRM}"


def _emit_ltr_token(p, text: str, size_pt: float, color: RGBColor,
                    bold: bool, italic: bool, rtl_context: bool = True) -> None:
    """Emit LTR text run(s), giving RS-DRL+ a crisp superscript '+' and LRM isolation."""
    if not text:
        return
    # Add leading LRM once if inside RTL context so Uniscribe anchors math/signs/parens LTR
    lead = LRM if rtl_context else ""
    trail = LRM if rtl_context else ""
    cleaned = _clean_ltr_text(text)[1:-1] if rtl_context else text

    parts = _LATIN_PLUS_RE.split(cleaned)
    for idx, part in enumerate(parts):
        if not part:
            continue
        p_lead = lead if idx == 0 else ""
        p_trail = trail if idx == len(parts) - 1 else ""
        if part == "RS-DRL+":
            r1 = p.add_run()
            r1.text = f"{p_lead}RS-DRL"
            set_run_font(r1, EN_FONT, size_pt, color, bold=bold, italic=italic, lang="en-US")
            r2 = p.add_run()
            r2.text = f"+{p_trail}"
            set_run_font(r2, EN_FONT, size_pt, color, bold=bold, italic=italic, lang="en-US", superscript=True)
        else:
            r = p.add_run()
            r.text = f"{p_lead}{part}{p_trail}"
            set_run_font(r, EN_FONT, size_pt, color, bold=bold, italic=italic, lang="en-US")


def _emit_fa_text(p, text: str, size_pt: float, color: RGBColor,
                  bold: bool, italic: bool) -> None:
    """Emit mixed text detecting embedded Latin spans (acronyms/units/formulas)."""
    # Detect sequences starting with ASCII letter/digit/math sign that contain Latin or math symbols
    # Keep Persian punctuation/ZWNJ inside Persian runs.
    latin_pat = re.compile(
        r"(RS-DRL\+|"
        r"[A-Za-z][A-Za-z0-9\-\+/\._:\^×<>≤≥=]*|"
        r"[−\-\+±<>≤≥≈~]\s?\d+(?:[.,]\d+)?%?(?:\s?(?:ms|s|MB|KB|GB|pp|m/s|×|C))?|"
        r"\d+(?:[.,]\d+)?%?\s?(?:ms|MB|KB|GB|pp|m/s|s|C|×)\b|"
        r"\d+[.,]\d+%?)"
    )
    pos = 0
    for m in latin_pat.finditer(text):
        if m.start() > pos:
            r = p.add_run()
            r.text = text[pos:m.start()]
            set_run_font(r, FA_FONT, size_pt, color, bold=bold, italic=italic, lang="fa-IR")
        _emit_ltr_token(p, m.group(0), size_pt, color, bold=bold, italic=italic)
        pos = m.end()
    if pos < len(text):
        r = p.add_run()
        r.text = text[pos:]
        set_run_font(r, FA_FONT, size_pt, color, bold=bold, italic=italic, lang="fa-IR")


def write_rich_paragraph(p, markup: str, size_pt: float = 14, color: RGBColor = INK,
                         bold: bool = False, italic: bool = False,
                         align=PP_ALIGN.RIGHT, space_after_pt: float = 4,
                         space_before_pt: float = 0, line_spacing: float = 1.22,
                         rtl: bool = True, bold_color: RGBColor | None = None) -> None:
    """Write a paragraph supporting **bold** and `explicit LTR` spans with strict RTL/BiDi."""
    set_paragraph_rtl(p, align=align, space_after_pt=space_after_pt,
                      space_before_pt=space_before_pt, line_spacing=line_spacing, rtl=rtl)
    tokens = _INLINE_RE.split(markup)
    for tok in tokens:
        if not tok:
            continue
        if tok.startswith("**") and tok.endswith("**"):
            inner = tok[2:-2]
            c = bold_color if bold_color is not None else color
            # Support nested `LTR` inside **bold**
            sub = re.split(r"(`[^`]+`)", inner)
            for s in sub:
                if not s:
                    continue
                if s.startswith("`") and s.endswith("`"):
                    _emit_ltr_token(p, s[1:-1], size_pt, c, bold=True, italic=italic)
                else:
                    _emit_fa_text(p, s, size_pt, c, bold=True, italic=italic)
        elif tok.startswith("`") and tok.endswith("`"):
            _emit_ltr_token(p, tok[1:-1], size_pt, color, bold=bold, italic=italic, rtl_context=rtl)
        else:
            if rtl:
                _emit_fa_text(p, tok, size_pt, color, bold=bold, italic=italic)
            else:
                _emit_ltr_token(p, tok, size_pt, color, bold=bold, italic=italic, rtl_context=False)


def add_textbox(slide, left, top, width, height, text: str = "",
                size_pt: float = 14, color: RGBColor = INK, bold: bool = False,
                italic: bool = False, align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.TOP,
                line_spacing: float = 1.2, rtl: bool = True,
                bold_color: RGBColor | None = None,
                pad_l: float = 0.04, pad_r: float = 0.04,
                pad_t: float = 0.02, pad_b: float = 0.02):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(pad_l)
    tf.margin_right = Inches(pad_r)
    tf.margin_top = Inches(pad_t)
    tf.margin_bottom = Inches(pad_b)
    if text:
        lines = text.split("\n")
        for i, ln in enumerate(lines):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            write_rich_paragraph(
                p, ln, size_pt=size_pt, color=color, bold=bold, italic=italic,
                align=align, space_after_pt=2 if i < len(lines) - 1 else 0,
                line_spacing=line_spacing, rtl=rtl, bold_color=bold_color,
            )
    return tb


def add_bullets(slide, left, top, width, height, items: Sequence[str],
                size_pt: float = 13.5, color: RGBColor = INK,
                bullet_char: str = "▪", bullet_color: RGBColor = GOLD,
                space_after_pt: float = 7, line_spacing: float = 1.24,
                bold_color: RGBColor = FOREST, anchor=MSO_ANCHOR.TOP):
    """Add crisp RTL bullet list using explicit glyph prefix (zero PowerPoint bullet indent bugs!)."""
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        set_paragraph_rtl(p, align=PP_ALIGN.RIGHT, space_after_pt=space_after_pt,
                          space_before_pt=0, line_spacing=line_spacing, rtl=True)
        rb = p.add_run()
        rb.text = f"{bullet_char}  "
        set_run_font(rb, FA_FONT, size_pt, bullet_color, bold=True, lang="fa-IR")
        tokens = _INLINE_RE.split(item)
        for tok in tokens:
            if not tok:
                continue
            if tok.startswith("**") and tok.endswith("**"):
                inner = tok[2:-2]
                sub = re.split(r"(`[^`]+`)", inner)
                for s in sub:
                    if not s:
                        continue
                    if s.startswith("`") and s.endswith("`"):
                        _emit_ltr_token(p, s[1:-1], size_pt, bold_color, bold=True, italic=False)
                    else:
                        _emit_fa_text(p, s, size_pt, bold_color, bold=True, italic=False)
            elif tok.startswith("`") and tok.endswith("`"):
                _emit_ltr_token(p, tok[1:-1], size_pt, color, bold=False, italic=False)
            else:
                _emit_fa_text(p, tok, size_pt, color, bold=False, italic=False)
    return tb


# ---------------------------------------------------------------------------
# Background & shapes
# ---------------------------------------------------------------------------
def set_slide_bg(slide, color: RGBColor) -> None:
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color: RGBColor | None = WHITE,
             line_color: RGBColor | None = None, line_pt: float = 0.75,
             rounded: bool = False, radius: float = 0.06):
    stype = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(stype, left, top, width, height)
    if rounded:
        try:
            sh.adjustments[0] = radius
        except Exception:
            pass
    if fill_color is not None:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill_color
    else:
        sh.fill.background()
    if line_color is not None:
        sh.line.color.rgb = line_color
        sh.line.width = Pt(line_pt)
    else:
        sh.line.fill.background()
    # Disable ugly default drop shadow in PowerPoint theme
    sh.shadow.inherit = False
    spPr = sh._element.spPr
    eff = spPr.find(qn("a:effectLst"))
    if eff is not None:
        spPr.remove(eff)
    etree.SubElement(spPr, qn("a:effectLst"))
    return sh


def add_card(slide, left, top, width, height, fill_color: RGBColor = WHITE,
             border_color: RGBColor = BORDER, accent_color: RGBColor | None = None,
             accent_side: str = "top", accent_thickness: float = 0.055,
             line_pt: float = 0.85):
    card = add_rect(slide, left, top, width, height, fill_color=fill_color,
                    line_color=border_color, line_pt=line_pt, rounded=True, radius=0.04)
    if accent_color is not None:
        t = Inches(accent_thickness)
        if accent_side == "top":
            add_rect(slide, left, top, width, t, fill_color=accent_color, line_color=None)
        elif accent_side == "right":
            add_rect(slide, left + width - t, top, t, height, fill_color=accent_color, line_color=None)
        elif accent_side == "left":
            add_rect(slide, left, top, t, height, fill_color=accent_color, line_color=None)
        elif accent_side == "bottom":
            add_rect(slide, left, top + height - t, width, t, fill_color=accent_color, line_color=None)
    return card


def add_pill(slide, left, top, width, height, text: str,
             fill_color: RGBColor = SAGE, text_color: RGBColor = EMERALD,
             border_color: RGBColor | None = None, size_pt: float = 10.5,
             bold: bool = True, rtl: bool = True):
    sh = add_rect(slide, left, top, width, height, fill_color=fill_color,
                  line_color=border_color, line_pt=0.75, rounded=True, radius=0.45)
    tf = sh.text_frame
    tf.word_wrap = False
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.01)
    tf.margin_bottom = Inches(0.01)
    write_rich_paragraph(tf.paragraphs[0], text, size_pt=size_pt, color=text_color,
                         bold=bold, align=PP_ALIGN.CENTER, space_after_pt=0,
                         line_spacing=1.0, rtl=rtl)
    return sh


def add_image_contain(slide, img_path: Path, left, top, width, height,
                      frame: bool = False, frame_bg: RGBColor = WHITE,
                      border_color: RGBColor = BORDER, pad: float = 0.08):
    """Place image strictly preserving aspect ratio inside bounding box."""
    if not img_path.exists():
        raise FileNotFoundError(f"Image not found: {img_path}")
    if frame:
        add_rect(slide, left, top, width, height, fill_color=frame_bg,
                 line_color=border_color, line_pt=0.85, rounded=True, radius=0.025)
    inner_l = left + Inches(pad) if frame else left
    inner_t = top + Inches(pad) if frame else top
    inner_w = width - Inches(2 * pad) if frame else width
    inner_h = height - Inches(2 * pad) if frame else height

    with Image.open(img_path) as im:
        iw, ih = im.size
    box_ratio = inner_w / inner_h
    img_ratio = iw / ih
    if img_ratio >= box_ratio:
        draw_w = inner_w
        draw_h = int(inner_w / img_ratio)
    else:
        draw_h = inner_h
        draw_w = int(inner_h * img_ratio)
    x = inner_l + (inner_w - draw_w) // 2
    y = inner_t + (inner_h - draw_h) // 2
    return slide.shapes.add_picture(str(img_path), x, y, draw_w, draw_h)


def add_equation(slide, eq_path: Path, left, top, width, height,
                 max_scale_h_in: float | None = None):
    """Place 600-DPI transparent XeLaTeX equation PNG centered cleanly without upscaling giant."""
    if not eq_path.exists():
        raise FileNotFoundError(f"Equation image not found: {eq_path}")
    with Image.open(eq_path) as im:
        iw, ih = im.size
    # Natural size at 600 DPI -> scaled softly so 12pt LaTeX ≈ 17-20pt on slide
    nat_w = Inches(iw / 600.0 * 1.38)
    nat_h = Inches(ih / 600.0 * 1.38)
    if max_scale_h_in is not None:
        max_h = Inches(max_scale_h_in)
        if nat_h > max_h:
            factor = max_h / nat_h
            nat_w = int(nat_w * factor)
            nat_h = int(nat_h * factor)
    factor = min(1.0, width / nat_w, height / nat_h)
    draw_w = int(nat_w * factor)
    draw_h = int(nat_h * factor)
    x = left + (width - draw_w) // 2
    y = top + (height - draw_h) // 2
    return slide.shapes.add_picture(str(eq_path), x, y, draw_w, draw_h)


# ---------------------------------------------------------------------------
# Chrome: standard content header / footer / gold progress bar
# ---------------------------------------------------------------------------
def apply_content_chrome(slide, title: str, eyebrow: str,
                         slide_idx: int, core_total: int = 40,
                         total_slides: int = 46, is_backup: bool = False) -> None:
    set_slide_bg(slide, CANVAS)
    # Subtle top forest accent bar
    add_rect(slide, 0, 0, SLIDE_W, Inches(0.065), fill_color=EMERALD)

    # Eyebrow badge on top-right
    eyebrow_color = GOLD if not is_backup else CRIMSON
    add_textbox(slide, MARGIN_X, Inches(0.18), CONTENT_W - Inches(0.9), Inches(0.28),
                eyebrow, size_pt=10.5, color=eyebrow_color, bold=True,
                align=PP_ALIGN.RIGHT, line_spacing=1.0)

    # Subtle small TMU crest on top-left corner
    # (just keep crisp geometric emerald-gold mark on content slides for minimalism)
    badge_text = f"B{slide_idx - core_total}" if is_backup else fa_num(slide_idx)
    add_pill(slide, MARGIN_X, Inches(0.20), Inches(0.62), Inches(0.32),
             badge_text, fill_color=SAGE if not is_backup else CRIMSON_SOFT,
             text_color=EMERALD if not is_backup else CRIMSON,
             border_color=BORDER if not is_backup else CRIMSON_BORDER,
             size_pt=10.5, bold=True, rtl=False)

    # Main action-oriented Persian title
    add_textbox(slide, MARGIN_X, Inches(0.45), CONTENT_W, Inches(0.56),
                title, size_pt=21.5, color=FOREST, bold=True,
                align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.08)

    # Gold hairline divider under title (right-anchored accent + subtle full rule)
    add_rect(slide, MARGIN_X, Inches(1.06), CONTENT_W, Inches(0.014), fill_color=BORDER)
    add_rect(slide, SLIDE_W - MARGIN_X - Inches(2.2), Inches(1.052), Inches(2.2), Inches(0.032), fill_color=GOLD)

    # Footer
    add_rect(slide, MARGIN_X, Inches(7.04), CONTENT_W, Inches(0.010), fill_color=BORDER)
    footer_label = (
        "پیوست جلسه پرسش و پاسخ  |  دفاع رساله دکتری — دانشگاه تربیت مدرس"
        if is_backup
        else "دفاع رساله دکتری  |  علیرضا کاویانی‌فر  —  دانشگاه تربیت مدرس"
    )
    add_textbox(slide, MARGIN_X + Inches(1.6), Inches(7.09), CONTENT_W - Inches(1.6), Inches(0.27),
                footer_label, size_pt=9.5, color=MUTED, align=PP_ALIGN.RIGHT,
                anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)
    counter = (
        f"پشتیبان {fa_num(slide_idx - core_total)} از {fa_num(total_slides - core_total)}"
        if is_backup
        else f"{fa_num(slide_idx)} / {fa_num(core_total)}"
    )
    add_textbox(slide, MARGIN_X, Inches(7.09), Inches(1.5), Inches(0.27),
                counter, size_pt=9.5, color=MUTED, bold=True,
                align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.0)

    # Bottom progress strip (proportional right-to-left or left-to-right; RTL grows from right!)
    add_rect(slide, 0, SLIDE_H - Inches(0.055), SLIDE_W, Inches(0.055), fill_color=SAGE_DEEP)
    frac = 1.0 if is_backup else min(1.0, max(0.02, slide_idx / core_total))
    bar_w = int(SLIDE_W * frac)
    bar_color = CRIMSON if is_backup else GOLD
    add_rect(slide, SLIDE_W - bar_w, SLIDE_H - Inches(0.055), bar_w, Inches(0.055), fill_color=bar_color)

    add_fade_transition(slide)


def add_takeaway_strip(slide, text: str, top=Inches(6.38), height=Inches(0.52),
                       fill: RGBColor = SAGE, accent: RGBColor = EMERALD,
                       size_pt: float = 12.2) -> None:
    add_rect(slide, MARGIN_X, top, CONTENT_W, height, fill_color=fill,
             line_color=BORDER, line_pt=0.65, rounded=True, radius=0.08)
    add_rect(slide, SLIDE_W - MARGIN_X - Inches(0.08), top, Inches(0.08), height,
             fill_color=accent)
    add_textbox(slide, MARGIN_X + Inches(0.18), top, CONTENT_W - Inches(0.36), height,
                text, size_pt=size_pt, color=FOREST, bold=False,
                align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.12,
                bold_color=EMERALD)


def set_notes(slide, timing: str, points: Sequence[str], qa_cue: str | None = None) -> None:
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    lines = [f"زمانبندی: {timing}", ""]
    lines.append("نکات ارائه:")
    for pt in points:
        lines.append(f"• {pt}")
    if qa_cue:
        lines.append("")
        lines.append(f"آمادگی پرسش داوران: {qa_cue}")
    tf.text = "\n".join(lines)


# ---------------------------------------------------------------------------
# Native RTL PowerPoint Tables (minimal horizontal hairlines, zero grid noise)
# ---------------------------------------------------------------------------
def _set_cell_borders(cell, top_hex: str | None = None, bottom_hex: str | None = None,
                      w_emu: int = 9525) -> None:
    """Insert borders BEFORE solidFill (strict OOXML CT_TableCellProperties order)."""
    tcPr = cell._tc.get_or_add_tcPr()
    for tag in ("lnL", "lnR", "lnT", "lnB", "lnTlToBr", "lnBlToTr"):
        old = tcPr.find(qn(f"a:{tag}"))
        if old is not None:
            tcPr.remove(old)

    def _mk_ln(tag: str, hex_col: str | None, width_emu: int):
        ln = etree.Element(qn(f"a:{tag}"))
        if hex_col:
            ln.set("w", str(width_emu))
            ln.set("cap", "flat")
            ln.set("cmpd", "sng")
            ln.set("algn", "ctr")
            sf = etree.SubElement(ln, qn("a:solidFill"))
            etree.SubElement(sf, qn("a:srgbClr"), val=hex_col)
        else:
            ln.set("w", "0")
            etree.SubElement(ln, qn("a:noFill"))
        return ln

    # Insert in strict schema order at index 0..3 BEFORE <a:solidFill>
    tcPr.insert(0, _mk_ln("lnB", bottom_hex, w_emu))
    tcPr.insert(0, _mk_ln("lnT", top_hex, w_emu))
    tcPr.insert(0, _mk_ln("lnR", None, 0))
    tcPr.insert(0, _mk_ln("lnL", None, 0))


def add_rtl_table(slide, left, top, width, height,
                  headers: Sequence[str],
                  rows: Sequence[Sequence[str]],
                  col_widths_frac: Sequence[float] | None = None,
                  highlight_rows: Iterable[int] = (),
                  warn_rows: Iterable[int] = (),
                  header_size: float = 11.2,
                  body_size: float = 10.6,
                  col_aligns: Sequence | None = None,
                  row_height_in: float | None = None,
                  header_height_in: float = 0.44):
    """Add crisp native RTL PowerPoint table (column 0 renders on the RIGHT side)."""
    n_rows = 1 + len(rows)
    n_cols = len(headers)
    shape = slide.shapes.add_table(n_rows, n_cols, left, top, width, height)
    tbl = shape.table

    # Native RTL table flag + disable PowerPoint default banded shading noise
    tblPr = tbl._tbl.tblPr
    tblPr.set("rtl", "1")
    tblPr.set("firstRow", "0")
    tblPr.set("bandRow", "0")
    tblPr.set("lastRow", "0")
    tblPr.set("firstCol", "0")
    tblPr.set("lastCol", "0")
    # Remove default tableStyleId so our exact colors render faithfully
    for child in list(tblPr):
        if child.tag.endswith("tableStyleId"):
            tblPr.remove(child)

    if col_widths_frac is None:
        col_widths_frac = [1.0 / n_cols] * n_cols
    tot = sum(col_widths_frac)
    for c_idx, frac in enumerate(col_widths_frac):
        tbl.columns[c_idx].width = int(width * (frac / tot))

    # Row heights
    tbl.rows[0].height = Inches(header_height_in)
    if len(rows) > 0:
        rh = Inches(row_height_in) if row_height_in else int((height - Inches(header_height_in)) / len(rows))
        for r_idx in range(1, n_rows):
            tbl.rows[r_idx].height = rh

    hi_set = set(highlight_rows)
    warn_set = set(warn_rows)

    # Header cells
    for c_idx, htext in enumerate(headers):
        cell = tbl.cell(0, c_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = FOREST
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        cell.margin_left = Inches(0.08)
        cell.margin_right = Inches(0.08)
        cell.margin_top = Inches(0.04)
        cell.margin_bottom = Inches(0.04)
        _set_cell_borders(cell, top_hex="073B26", bottom_hex="B8862B", w_emu=19050)
        align = col_aligns[c_idx] if col_aligns else (PP_ALIGN.RIGHT if c_idx == 0 else PP_ALIGN.CENTER)
        tf = cell.text_frame
        tf.word_wrap = True
        write_rich_paragraph(tf.paragraphs[0], htext, size_pt=header_size, color=WHITE,
                             bold=True, align=align, space_after_pt=0, line_spacing=1.08, rtl=True)

    # Body cells
    for r_i, row in enumerate(rows):
        is_hi = r_i in hi_set
        is_warn = r_i in warn_set
        bg = SAGE_DEEP if is_hi else (CRIMSON_SOFT if is_warn else (WHITE if r_i % 2 == 0 else SAGE))
        b_hex = "0B5D3B" if r_i == len(rows) - 1 else ("9DBDA8" if is_hi else "D4DFDA")
        b_w = 19050 if r_i == len(rows) - 1 else 8000
        for c_idx, val in enumerate(row):
            cell = tbl.cell(r_i + 1, c_idx)
            cell.fill.solid()
            cell.fill.fore_color.rgb = bg
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.margin_left = Inches(0.08)
            cell.margin_right = Inches(0.08)
            cell.margin_top = Inches(0.03)
            cell.margin_bottom = Inches(0.03)
            _set_cell_borders(cell, top_hex="0B5D3B" if is_hi else None, bottom_hex=b_hex, w_emu=b_w)
            align = col_aligns[c_idx] if col_aligns else (PP_ALIGN.RIGHT if c_idx == 0 else PP_ALIGN.CENTER)
            tf = cell.text_frame
            tf.word_wrap = True
            txt_color = FOREST if is_hi else (CRIMSON if (is_warn and c_idx == 0) else INK)
            write_rich_paragraph(tf.paragraphs[0], val, size_pt=body_size, color=txt_color,
                                 bold=(is_hi and c_idx == 0), align=align,
                                 space_after_pt=0, line_spacing=1.10, rtl=True,
                                 bold_color=FOREST if not is_warn else CRIMSON)
    return shape


# ---------------------------------------------------------------------------
# OOXML Animation & Embedded Video Helpers (PDF-safe with poster frames)
# ---------------------------------------------------------------------------
def _next_ctn_id(timing_el) -> int:
    max_id = 1
    for node in timing_el.iter(f"{{{P_NS}}}cTn"):
        try:
            max_id = max(max_id, int(node.get("id", "0")))
        except ValueError:
            pass
    return max_id + 1


def _ensure_timing_root(slide):
    """Return (timing_el, tm_root_child_lst), preserving existing <p:video> nodes."""
    sld = slide._element
    timing = sld.find(f"{{{P_NS}}}timing")
    if timing is None:
        timing = etree.Element(f"{{{P_NS}}}timing")
        # Insert after transition/clrMapOvr/cSld (before extLst)
        ext_lst = sld.find(f"{{{P_NS}}}extLst")
        if ext_lst is not None:
            sld.insert(list(sld).index(ext_lst), timing)
        else:
            sld.append(timing)
        tn_lst = etree.SubElement(timing, f"{{{P_NS}}}tnLst")
        par = etree.SubElement(tn_lst, f"{{{P_NS}}}par")
        c_tn = etree.SubElement(
            par, f"{{{P_NS}}}cTn",
            id="1", dur="indefinite", restart="never", nodeType="tmRoot",
        )
        child_lst = etree.SubElement(c_tn, f"{{{P_NS}}}childTnLst")
    else:
        child_lst = timing.find(f".//{{{P_NS}}}cTn[@nodeType='tmRoot']/{{{P_NS}}}childTnLst")
        if child_lst is None:
            tn_lst = timing.find(f"{{{P_NS}}}tnLst")
            if tn_lst is None:
                tn_lst = etree.SubElement(timing, f"{{{P_NS}}}tnLst")
            par = etree.SubElement(tn_lst, f"{{{P_NS}}}par")
            c_tn = etree.SubElement(
                par, f"{{{P_NS}}}cTn",
                id=str(_next_ctn_id(timing)), dur="indefinite", restart="never", nodeType="tmRoot",
            )
            child_lst = etree.SubElement(c_tn, f"{{{P_NS}}}childTnLst")
    return timing, child_lst


def _ensure_main_seq_child_lst(timing, tm_child_lst):
    seq_children = tm_child_lst.find(f"./{{{P_NS}}}seq/{{{P_NS}}}cTn[@nodeType='mainSeq']/{{{P_NS}}}childTnLst")
    if seq_children is not None:
        return seq_children
    seq = etree.SubElement(tm_child_lst, f"{{{P_NS}}}seq", concurrent="1", nextAc="seek")
    seq_ctn = etree.SubElement(
        seq, f"{{{P_NS}}}cTn",
        id=str(_next_ctn_id(timing)), dur="indefinite", nodeType="mainSeq",
    )
    seq_children = etree.SubElement(seq_ctn, f"{{{P_NS}}}childTnLst")
    prev_cond = etree.SubElement(seq, f"{{{P_NS}}}prevCondLst")
    c_prev = etree.SubElement(prev_cond, f"{{{P_NS}}}cond", evt="onPrev", delay="0")
    etree.SubElement(etree.SubElement(c_prev, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")
    next_cond = etree.SubElement(seq, f"{{{P_NS}}}nextCondLst")
    c_next = etree.SubElement(next_cond, f"{{{P_NS}}}cond", evt="onNext", delay="0")
    etree.SubElement(etree.SubElement(c_next, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}sldTgt")
    return seq_children


def _ensure_bld_lst(timing):
    bld_lst = timing.find(f"{{{P_NS}}}bldLst")
    if bld_lst is None:
        bld_lst = etree.SubElement(timing, f"{{{P_NS}}}bldLst")
    return bld_lst


def add_ooxml_fade_sequence(
    slide,
    shape_groups: Sequence[Sequence],
    duration_ms: int = 350,
) -> None:
    """Add subtle click-to-reveal OOXML Fade entrance animations.

    Each entry in `shape_groups` is revealed together on one mouse click.
    PDF export renders every shape fully visible regardless of timing nodes.
    """
    valid_groups = [[sh for sh in grp if sh is not None] for grp in shape_groups]
    valid_groups = [grp for grp in valid_groups if grp]
    if not valid_groups:
        return

    timing, tm_child_lst = _ensure_timing_root(slide)
    main_children = _ensure_main_seq_child_lst(timing, tm_child_lst)
    bld_lst = _ensure_bld_lst(timing)
    existing_blds = {el.get("spid") for el in bld_lst.findall(f"{{{P_NS}}}bldP")}

    for grp in valid_groups:
        outer_par = etree.SubElement(main_children, f"{{{P_NS}}}par")
        outer_ctn = etree.SubElement(outer_par, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), fill="hold")
        st_outer = etree.SubElement(outer_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_outer, f"{{{P_NS}}}cond", delay="indefinite")
        outer_children = etree.SubElement(outer_ctn, f"{{{P_NS}}}childTnLst")

        mid_par = etree.SubElement(outer_children, f"{{{P_NS}}}par")
        mid_ctn = etree.SubElement(mid_par, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), fill="hold")
        st_mid = etree.SubElement(mid_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_mid, f"{{{P_NS}}}cond", delay="0")
        mid_children = etree.SubElement(mid_ctn, f"{{{P_NS}}}childTnLst")

        for idx, sh in enumerate(grp):
            spid = str(sh.shape_id)
            node_type = "clickEffect" if idx == 0 else "withEffect"
            item_par = etree.SubElement(mid_children, f"{{{P_NS}}}par")
            item_ctn = etree.SubElement(
                item_par, f"{{{P_NS}}}cTn",
                id=str(_next_ctn_id(timing)), presetID="10", presetClass="entr",
                presetSubtype="0", fill="hold", grpId="0", nodeType=node_type,
            )
            st_item = etree.SubElement(item_ctn, f"{{{P_NS}}}stCondLst")
            etree.SubElement(st_item, f"{{{P_NS}}}cond", delay="0")
            eff_children = etree.SubElement(item_ctn, f"{{{P_NS}}}childTnLst")

            # Make visible instantaneously at start of entrance
            p_set = etree.SubElement(eff_children, f"{{{P_NS}}}set")
            cbhvr = etree.SubElement(p_set, f"{{{P_NS}}}cBhvr")
            set_ctn = etree.SubElement(cbhvr, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), dur="1", fill="hold")
            st_set = etree.SubElement(set_ctn, f"{{{P_NS}}}stCondLst")
            etree.SubElement(st_set, f"{{{P_NS}}}cond", delay="0")
            tgt = etree.SubElement(cbhvr, f"{{{P_NS}}}tgtEl")
            etree.SubElement(tgt, f"{{{P_NS}}}spTgt", spid=spid)
            attr_lst = etree.SubElement(cbhvr, f"{{{P_NS}}}attrNameLst")
            etree.SubElement(attr_lst, f"{{{P_NS}}}attrName").text = "style.visibility"
            to_el = etree.SubElement(p_set, f"{{{P_NS}}}to")
            etree.SubElement(to_el, f"{{{P_NS}}}strVal", val="visible")

            # Fade in cleanly over duration_ms
            anim_eff = etree.SubElement(eff_children, f"{{{P_NS}}}animEffect", transition="in", filter="fade")
            ebhvr = etree.SubElement(anim_eff, f"{{{P_NS}}}cBhvr")
            etree.SubElement(ebhvr, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), dur=str(duration_ms))
            etgt = etree.SubElement(ebhvr, f"{{{P_NS}}}tgtEl")
            etree.SubElement(etgt, f"{{{P_NS}}}spTgt", spid=spid)

            if spid not in existing_blds:
                etree.SubElement(bld_lst, f"{{{P_NS}}}bldP", spid=spid, grpId="0", animBg="1")
                existing_blds.add(spid)


def add_video_contain(
    slide,
    mp4_path: Path,
    poster_path: Path,
    left,
    top,
    width,
    height,
    frame: bool = True,
    frame_bg: RGBColor = WHITE,
    border_color: RGBColor = BORDER,
    pad: float = 0.06,
    auto_play: bool = False,
    loop: bool = False,
):
    """Embed H.264 MP4 preserving aspect ratio with a crisp final-frame PNG poster.

    Falls back automatically to add_image_contain(poster_path) if MP4 is missing.
    """
    if not mp4_path.exists() or not poster_path.exists():
        fallback = poster_path if poster_path.exists() else mp4_path
        return add_image_contain(slide, fallback, left, top, width, height,
                                 frame=frame, frame_bg=frame_bg, border_color=border_color, pad=pad)

    if frame:
        add_rect(slide, left, top, width, height, fill_color=frame_bg,
                 line_color=border_color, line_pt=0.85, rounded=True, radius=0.025)
    inner_l = left + Inches(pad) if frame else left
    inner_t = top + Inches(pad) if frame else top
    inner_w = width - Inches(2 * pad) if frame else width
    inner_h = height - Inches(2 * pad) if frame else height

    with Image.open(poster_path) as im:
        iw, ih = im.size
    box_ratio = inner_w / inner_h
    img_ratio = iw / ih
    if img_ratio >= box_ratio:
        draw_w = inner_w
        draw_h = int(inner_w / img_ratio)
    else:
        draw_h = inner_h
        draw_w = int(inner_h * img_ratio)
    x = inner_l + (inner_w - draw_w) // 2
    y = inner_t + (inner_h - draw_h) // 2

    movie = slide.shapes.add_movie(
        str(mp4_path), x, y, draw_w, draw_h,
        poster_frame_image=str(poster_path),
        mime_type="video/mp4",
    )
    spid = str(movie.shape_id)

    # Wire clean media playback in OOXML timing (click-on-video or autoplay)
    timing, tm_child_lst = _ensure_timing_root(slide)
    if loop:
        for cmn in tm_child_lst.findall(f".//{{{P_NS}}}video/{{{P_NS}}}cMediaNode"):
            tgt = cmn.find(f".//{{{P_NS}}}spTgt")
            if tgt is not None and tgt.get("spid") == spid:
                ctn = cmn.find(f"{{{P_NS}}}cTn")
                if ctn is not None:
                    ctn.set("repeatCount", "indefinite")

    if auto_play:
        main_children = _ensure_main_seq_child_lst(timing, tm_child_lst)
        outer_par = etree.SubElement(main_children, f"{{{P_NS}}}par")
        outer_ctn = etree.SubElement(outer_par, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), fill="hold")
        st_outer = etree.SubElement(outer_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_outer, f"{{{P_NS}}}cond", delay="indefinite")
        outer_children = etree.SubElement(outer_ctn, f"{{{P_NS}}}childTnLst")

        mid_par = etree.SubElement(outer_children, f"{{{P_NS}}}par")
        mid_ctn = etree.SubElement(mid_par, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), fill="hold")
        st_mid = etree.SubElement(mid_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_mid, f"{{{P_NS}}}cond", delay="0")
        mid_children = etree.SubElement(mid_ctn, f"{{{P_NS}}}childTnLst")

        cmd_par = etree.SubElement(mid_children, f"{{{P_NS}}}par")
        cmd_ctn = etree.SubElement(
            cmd_par, f"{{{P_NS}}}cTn",
            id=str(_next_ctn_id(timing)), presetID="1", presetClass="mediacall",
            presetSubtype="0", fill="hold", nodeType="afterEffect",
        )
        st_cmd = etree.SubElement(cmd_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_cmd, f"{{{P_NS}}}cond", delay="0")
        cmd_children = etree.SubElement(cmd_ctn, f"{{{P_NS}}}childTnLst")
        cmd = etree.SubElement(cmd_children, f"{{{P_NS}}}cmd", type="call", cmd="playFrom(0.0)")
        cbhvr = etree.SubElement(cmd, f"{{{P_NS}}}cBhvr")
        etree.SubElement(cbhvr, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), dur="1", fill="hold")
        etree.SubElement(etree.SubElement(cbhvr, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=spid)
    else:
        # Interactive click-on-video toggle (PowerPoint native behavior)
        seq = etree.SubElement(tm_child_lst, f"{{{P_NS}}}seq", concurrent="1", nextAc="seek")
        seq_ctn = etree.SubElement(
            seq, f"{{{P_NS}}}cTn",
            id=str(_next_ctn_id(timing)), restart="whenNotActive", fill="hold",
            evtFilter="cancelBubble", nodeType="interactiveSeq",
        )
        st_seq = etree.SubElement(seq_ctn, f"{{{P_NS}}}stCondLst")
        c_on = etree.SubElement(st_seq, f"{{{P_NS}}}cond", evt="onClick", delay="0")
        etree.SubElement(etree.SubElement(c_on, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=spid)
        seq_children = etree.SubElement(seq_ctn, f"{{{P_NS}}}childTnLst")

        outer_par = etree.SubElement(seq_children, f"{{{P_NS}}}par")
        outer_ctn = etree.SubElement(outer_par, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), fill="hold")
        st_outer = etree.SubElement(outer_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_outer, f"{{{P_NS}}}cond", delay="0")
        outer_children = etree.SubElement(outer_ctn, f"{{{P_NS}}}childTnLst")

        cmd_par = etree.SubElement(outer_children, f"{{{P_NS}}}par")
        cmd_ctn = etree.SubElement(
            cmd_par, f"{{{P_NS}}}cTn",
            id=str(_next_ctn_id(timing)), presetID="2", presetClass="mediacall",
            presetSubtype="0", fill="hold", nodeType="clickEffect",
        )
        st_cmd = etree.SubElement(cmd_ctn, f"{{{P_NS}}}stCondLst")
        etree.SubElement(st_cmd, f"{{{P_NS}}}cond", delay="0")
        cmd_children = etree.SubElement(cmd_ctn, f"{{{P_NS}}}childTnLst")
        cmd = etree.SubElement(cmd_children, f"{{{P_NS}}}cmd", type="call", cmd="togglePause")
        cbhvr = etree.SubElement(cmd, f"{{{P_NS}}}cBhvr")
        etree.SubElement(cbhvr, f"{{{P_NS}}}cTn", id=str(_next_ctn_id(timing)), dur="1", fill="hold")
        etree.SubElement(etree.SubElement(cbhvr, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=spid)

        next_cond = etree.SubElement(seq, f"{{{P_NS}}}nextCondLst")
        c_next = etree.SubElement(next_cond, f"{{{P_NS}}}cond", evt="onClick", delay="0")
        etree.SubElement(etree.SubElement(c_next, f"{{{P_NS}}}tgtEl"), f"{{{P_NS}}}spTgt", spid=spid)

    return movie
