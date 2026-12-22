# -*- coding: utf-8 -*-
"""Entry point: build the 46-slide TMU Persian PhD Dissertation Defense PowerPoint."""

from __future__ import annotations

import json
from pathlib import Path
from pptx import Presentation

from deck_helpers import SLIDE_H, SLIDE_W
from slides_part1 import CORE_TOTAL, build_part1
from slides_part2 import build_part2

OUT_DIR = Path(__file__).resolve().parent
PPTX_PATH = OUT_DIR / "TMU_PhD_Defense_RS-DRL_Persian.pptx"
MANIFEST_PATH = OUT_DIR / "deck_manifest.json"


def main() -> None:
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    # Set clean presentation metadata
    prs.core_properties.title = "دفاع رساله دکتری — یادگیری تقویتی عمیق با شکل‌دهی تصادفی پاداش (RS-DRL / RS-DRL+)"
    prs.core_properties.author = "Alireza Kavianifar (علیرضا کاویانی‌فر)"
    prs.core_properties.subject = "Tarbiat Modares University — PhD Dissertation Defense"
    prs.core_properties.comments = "Generated from thesis_full_toc_persian_v3.tex | 40 core slides (~52 min) + 6 Q&A backup slides"

    build_part1(prs)
    build_part2(prs)

    prs.save(str(PPTX_PATH))

    # Structural smoke check
    reopened = Presentation(str(PPTX_PATH))
    rtl_paras = 0
    rtl_tables = 0
    for sl in reopened.slides:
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

    size_mb = PPTX_PATH.stat().st_size / (1024 * 1024)
    manifest = {
        "pptx_path": str(PPTX_PATH),
        "total_slides": len(reopened.slides),
        "core_slides": CORE_TOTAL,
        "backup_slides": len(reopened.slides) - CORE_TOTAL,
        "estimated_core_minutes": 52.2,
        "rtl_paragraphs": rtl_paras,
        "rtl_tables": rtl_tables,
        "size_mb": round(size_mb, 2),
    }
    MANIFEST_PATH.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
