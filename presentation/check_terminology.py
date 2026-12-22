# -*- coding: utf-8 -*-
"""Audit all text and speaker notes in the generated PPTX against dissertation terminology rules."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
PPTX_PATH = Path(__file__).resolve().parent / "TMU_PhD_Defense_RS-DRL_Persian.pptx"
RULES_PATH = ROOT / ".agents" / "skills" / "thesis-persian-terminology" / "references" / "rules.json"

EXTRA_BANNED = {
    "سامانه": "سیستم",
    "زمان واقعی": "بلادرنگ",
    "زمان‌حقیقی": "بلادرنگ",
    "بی‌درنگ": "بلادرنگ",
    "خودتطبیق‌پذیر": "خودوفق",
    "خودتطبیقی": "خودوفق",
    "خودسازگار": "خودوفق",
    "مینی‌بچ": "دسته کوچک داده",
    "مکانیسم": "سازوکار",
    "استاتیک": "ایستا",
    "آفلاین": "غیربرخط",
    "آنلاین": "برخط",
    "فال‌بک": "پشتیبان",
    "اتمیک": "تجزیه‌ناپذیر",
    "خط‌مشی": "سیاست",
    "موضوع": "بررسی عبارت دقیق",
    "مدل‌چکینگ": "وارسی مدل آماری",
    "کالیبراسیون": "واسنجی",
    "دیاگرام": "نمودار",
    "لیست": "فهرست",
    "مساله": "مسئله",
    "همزمان": "هم‌زمان",
    "موازی سازی": "موازی‌سازی",
    "به روزرسانی": "به‌روزرسانی",
    "خوش بینانه": "خوش‌بینانه",
    "تخطی": "نقض",
    "نقادانه": "انتقادی",
    "متدولوژی": "روش",
    "تئوری": "نظریه",
    "ذینفعان": "ذی‌نفعان",
    "نوین": "(banned hype word)",
    "انقلابی": "(banned hype word)",
    "شگفت‌انگیز": "(banned hype word)",
    "دگرگون‌ساز": "(banned hype word)",
    "چشمگیر": "(banned hype word)",
    "فوق‌العاده": "(banned hype word)",
    "فوق‌سریع": "(banned hype word)",
    "حیاتی": "(banned hype word)",
    "شایان ذکر است": "(banned filler)",
    "لازم به یادآوری است": "(banned filler)",
    "بدیهی است": "(banned filler)",
    "همان‌طور که می‌دانیم": "(banned filler)",
    "می‌گردد": "می‌شود",
    "گردید": "شد",
    "می‌نماید": "می‌کند",
    "بهره‌گیری": "استفاده",
    "بهره می‌برد": "استفاده می‌کند",
    "منجر می‌شود": "باعث می‌شود / می‌انجامد",
    "زوال عملکرد": "افت عملکرد",
    "قواعد صلب": "قواعد ثابت / ایستا",
    "تهدیدات اعتباری": "تهدیدات اعتبار",
    "فضای اقدام": "فضای عمل",
    "مشروط به ریسک": "مشروط به تنش محیطی",
    "آسیب‌شناسی": "تحلیل علل شکست",
    "بزرگ مقیاس": "بزرگ‌مقیاس",
}

# Remove overly broad contextual word from strict blocklist
EXTRA_BANNED.pop("موضوع", None)


def collect_slide_text(slide) -> list[tuple[str, str]]:
    chunks: list[tuple[str, str]] = []
    for sh in slide.shapes:
        if sh.has_text_frame:
            t = sh.text_frame.text.strip()
            if t:
                chunks.append(("shape", t))
        if sh.has_table:
            for r in sh.table.rows:
                for c in r.cells:
                    t = c.text.strip()
                    if t:
                        chunks.append(("table", t))
    if slide.has_notes_slide:
        nt = slide.notes_slide.notes_text_frame.text.strip()
        if nt:
            chunks.append(("notes", nt))
    return chunks


def main() -> int:
    if not PPTX_PATH.exists():
        print(f"ERROR: {PPTX_PATH} not found", file=sys.stderr)
        return 2

    prs = Presentation(str(PPTX_PATH))
    findings: list[str] = []

    # Check exact patterns from EXTRA_BANNED
    for idx, slide in enumerate(prs.slides, start=1):
        for loc, text in collect_slide_text(slide):
            for bad, repl in EXTRA_BANNED.items():
                # Use Persian-aware boundary (avoid matching substring inside longer word like هم‌زمانی vs همزمان or لیست)
                pat = rf"(?<![\u0600-\u06FF\u200c]){re.escape(bad)}(?![\u0600-\u06FF\u200c])"
                if re.search(pat, text):
                    snippet = text.replace("\n", " ")
                    m = re.search(pat, text)
                    s0 = max(0, m.start() - 25)
                    s1 = min(len(text), m.end() + 25)
                    ctx = snippet[s0:s1]
                    findings.append(f"Slide {idx:02d} [{loc}]: '{bad}' -> use {repl} | ...{ctx}...")

    # Also spot-check rules.json count for awareness
    rules_count = 0
    if RULES_PATH.exists():
        try:
            data = json.loads(RULES_PATH.read_text(encoding="utf-8"))
            if isinstance(data, list):
                rules_count = len(data)
            elif isinstance(data, dict):
                rules_count = len(data.get("rules", data))
        except Exception:
            pass

    print(f"Audited {len(prs.slides)} slides ({len(EXTRA_BANNED)} strict checks; catalog has {rules_count} entries).")
    if findings:
        print(f"\nFOUND {len(findings)} TERMINOLOGY/STYLE VIOLATIONS:")
        for f in findings:
            print("  -", f)
        return 1
    print("PASS: 0 terminology or banned hype-word violations found.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
