"""Export all dissertation sections, front/back cover & abstracts, lists,
chapters, references, appendices, and glossaries into compiled_pdfs/ and
rebuild thesis_chapters_and_lists_deliverable.zip from the latest full PDF.
"""

from pathlib import Path
import zipfile
import fitz

ROOT = Path(__file__).resolve().parent
SRC_PDF = ROOT / "thesis_full_toc_persian_v3.pdf"
OUT_DIR = ROOT / "compiled_pdfs"
ZIP_PATH = OUT_DIR / "thesis_chapters_and_lists_deliverable.zip"

# 1-indexed inclusive page ranges matching the 213-page thesis_full_toc_persian_v3.pdf
SECTIONS = [
    ("00_cover_and_abstract.pdf", 1, 9),
    ("01_table_of_contents.pdf", 10, 15),
    ("02_list_of_tables.pdf", 16, 18),
    ("03_list_of_figures.pdf", 19, 21),
    ("04_list_of_equations.pdf", 22, 24),
    ("05_list_of_symbols_and_abbreviations.pdf", 25, 30),
    ("chapter1.pdf", 31, 49),
    ("chapter2.pdf", 50, 74),
    ("chapter3.pdf", 75, 90),
    ("chapter4.pdf", 91, 126),
    ("chapter5.pdf", 127, 168),
    ("chapter6.pdf", 169, 179),
    ("06_references.pdf", 180, 186),
    ("appendices.pdf", 187, 201),
    ("07_glossary_en_to_fa.pdf", 202, 206),
    ("08_glossary_fa_to_en.pdf", 207, 211),
    ("09_english_abstract_and_cover.pdf", 212, 213),
]


def main() -> int:
    if not SRC_PDF.exists():
        print(f"[ERROR] Source PDF not found: {SRC_PDF}")
        return 1

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    src = fitz.open(SRC_PDF)
    total_pages = len(src)

    # Verify exact partition coverage (no gaps, no overlaps)
    covered = []
    for name, start, end in SECTIONS:
        if start < 1 or end > total_pages or start > end:
            print(f"[ERROR] Invalid range for {name}: {start}-{end} (total={total_pages})")
            return 1
        covered.extend(range(start, end + 1))

    expected = list(range(1, total_pages + 1))
    if covered != expected:
        print(f"[ERROR] Page partition mismatch! Covered {len(covered)} vs expected {len(expected)}.")
        return 1

    exported_files = []
    print(f"Exporting {len(SECTIONS)} PDFs from {SRC_PDF.name} ({total_pages} pages)...")
    for name, start, end in SECTIONS:
        out_path = OUT_DIR / name
        sub = fitz.open()
        sub.insert_pdf(src, from_page=start - 1, to_page=end - 1)
        sub.save(out_path, deflate=True, garbage=3)
        sub.close()
        sz_kb = out_path.stat().st_size / 1024.0
        print(f"  [OK] {name:42s} pp. {start:3d}-{end:3d} ({end-start+1:2d} pages, {sz_kb:8.1f} KB)")
        exported_files.append(out_path)

    src.close()

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for fp in exported_files:
            zf.write(fp, arcname=fp.name)

    zip_mb = ZIP_PATH.stat().st_size / (1024.0 * 1024.0)
    print(f"\n[DONE] Rebuilt {ZIP_PATH.name} ({len(exported_files)} PDFs, {zip_mb:.2f} MB)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
