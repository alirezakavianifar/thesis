# -*- coding: utf-8 -*-
"""Entry point: build the 46-slide TMU Persian PhD Dissertation Defense PowerPoint."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from pptx import Presentation

from deck_helpers import SLIDE_H, SLIDE_W
from slides_part1 import CORE_TOTAL, build_part1
from slides_part2 import build_part2

OUT_DIR = Path(__file__).resolve().parent
STATIC_PPTX_PATH = OUT_DIR / "TMU_PhD_Defense_RS-DRL_Persian.pptx"
ANIMATED_PPTX_PATH = OUT_DIR / "TMU_PhD_Defense_RS-DRL_Persian_animated.pptx"
MANIFEST_PATH = OUT_DIR / "deck_manifest.json"
ANIMATED_MANIFEST_PATH = OUT_DIR / "deck_manifest_animated.json"


def main() -> None:
    parser = argparse.ArgumentParser(description="Build TMU PhD Defense PowerPoint deck.")
    parser.add_argument(
        "--mode",
        choices=["static", "hybrid", "extended"],
        default="static",
        help="static (default), hybrid (4 MP4s + OOXML click reveals), or extended (+Slide 18 MP4).",
    )
    parser.add_argument("--output", default="", help="Optional custom output PPTX path.")
    parser.add_argument("--autoplay", action="store_true", help="Auto-play embedded MP4 clips on slide entry.")
    args = parser.parse_args()

    out_pptx = Path(args.output) if args.output else (
        STATIC_PPTX_PATH if args.mode == "static" else ANIMATED_PPTX_PATH
    )
    out_manifest = MANIFEST_PATH if args.mode == "static" else ANIMATED_MANIFEST_PATH

    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    # Set clean presentation metadata
    prs.core_properties.title = "دفاع رساله دکتری — یادگیری تقویتی عمیق با شکل‌دهی تصادفی پاداش (RS-DRL / RS-DRL+)"
    prs.core_properties.author = "Alireza Kavianifar (علیرضا کاویانی‌فر)"
    prs.core_properties.subject = "Tarbiat Modares University — PhD Dissertation Defense"
    prs.core_properties.comments = (
        f"Generated from thesis_full_toc_persian_v3.tex | mode={args.mode} | "
        "40 core slides (~52 min) + 6 Q&A backup slides"
    )

    build_part1(prs, anim_mode=args.mode, autoplay=args.autoplay)
    build_part2(prs)

    prs.save(str(out_pptx))

    # Structural smoke check
    reopened = Presentation(str(out_pptx))
    rtl_paras = 0
    rtl_tables = 0
    timing_slides = []
    media_videos = 0
    for idx, sl in enumerate(reopened.slides, 1):
        if sl._element.find("{http://schemas.openxmlformats.org/presentationml/2006/main}timing") is not None:
            timing_slides.append(idx)
        for sh in sl.shapes:
            if sh.has_text_frame:
                for p in sh.text_frame.paragraphs:
                    pPr = p._p.find("{http://schemas.openxmlformats.org/drawingml/2006/main}pPr")
                    if pPr is not None and pPr.get("rtl") == "1":
                        rtl_paras += 1
            if sh.has_table:
                tblPr = sh.table._tbl.tblPr
                if tblPr.get("rtl") == "1":
                    rtl_tables += 1
            if sh.shape_type == 16:  # MSO_SHAPE_TYPE.MEDIA
                media_videos += 1

    size_mb = out_pptx.stat().st_size / (1024 * 1024)
    manifest = {
        "pptx_path": str(out_pptx),
        "animation_mode": args.mode,
        "autoplay": args.autoplay,
        "total_slides": len(reopened.slides),
        "core_slides": CORE_TOTAL,
        "backup_slides": len(reopened.slides) - CORE_TOTAL,
        "estimated_core_minutes": 52.2,
        "rtl_paragraphs": rtl_paras,
        "rtl_tables": rtl_tables,
        "embedded_videos": media_videos,
        "slides_with_timing": timing_slides,
        "size_mb": round(size_mb, 2),
    }
    out_manifest.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
