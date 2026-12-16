#!/usr/bin/env python3
"""
Batch Context Extraction Tool for /refine-thesis Audits.

Scans thesis_full_toc_persian_v3.tex, chapters/chapter1.tex..chapter6.tex, and
chapters/appendices.tex for one or more Persian/English terms, writes per-term
context extract files, and prints exact occurrence and line counts.
"""

from __future__ import annotations

import argparse
import hashlib
import re
import sys
import tempfile
from pathlib import Path

# Ensure Unicode console output works reliably on Windows terminals.
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")


DEFAULT_ROOT = Path(__file__).resolve().parents[4]
CANONICAL_REL_FILES = [
    "thesis_full_toc_persian_v3.tex",
    "chapters/chapter1.tex",
    "chapters/chapter2.tex",
    "chapters/chapter3.tex",
    "chapters/chapter4.tex",
    "chapters/chapter5.tex",
    "chapters/chapter6.tex",
    "chapters/appendices.tex",
]

PERSIAN_PREFIX_GROUP = r"(?:غیر|نا|بی|هم)?[\u200c]?"
PERSIAN_SUFFIX_GROUP = (
    r"(?:[\u200c]?(?:ها|های|هایی|هایم|هایت|هایش|تر|ترین|تری|تریم|"
    r"یت|ات|ان|گر|گری|سازی|ساز|شدن|شده|نشده|پذیر|پذیری|ناپذیر|"
    r"ناپذیری|مندی|مند|گانه|ای|ی))?"
)


def parse_terms(raw_terms: list[str]) -> list[str]:
    """Split comma/Persian-comma delimited inputs while preserving order and uniqueness."""
    parsed: list[str] = []
    seen: set[str] = set()
    for chunk in raw_terms:
        for part in re.split(r"[,،]+", chunk):
            term = part.strip()
            if term and term not in seen:
                seen.add(term)
                parsed.append(term)
    return parsed


def build_pattern(term: str, mode: str) -> re.Pattern[str]:
    """Build a boundary- and ZWNJ-aware regex pattern for a target term."""
    if mode == "regex":
        return re.compile(term)

    # Normalize internal spaces / ZWNJ / hyphens in multi-part phrases.
    parts = [re.escape(p) for p in re.split(r"[\s\u200c]+", term.strip()) if p]
    core = r"[\s\u200c\-]*".join(parts)

    if mode == "literal":
        return re.compile(core)

    if mode == "word":
        return re.compile(rf"(?<![\w\u200c]){core}(?![\w\u200c])")

    # Default "smart" mode: respects word boundaries while capturing common Persian derivations.
    return re.compile(
        rf"(?<![\w\u200c]){PERSIAN_PREFIX_GROUP}{core}{PERSIAN_SUFFIX_GROUP}(?![\w\u200c])"
    )


def safe_filename(index: int, text: str, prefix: str = "extract") -> str:
    """Create a Windows-safe filename preserving readable Persian/ASCII characters."""
    cleaned = re.sub(r'[<>:"/\\|?*\s]+', "_", text.strip()).strip("_")
    if not cleaned:
        cleaned = f"item_{index}"
    if len(cleaned) > 48:
        digest = hashlib.sha1(text.encode("utf-8")).hexdigest()[:6]
        cleaned = f"{cleaned[:48].rstrip('_')}_{digest}"
    return f"{prefix}_{index:02d}_{cleaned}.txt"


def build_sentence_pattern(sentence: str) -> re.Pattern[str]:
    """Build a punctuation- and ZWNJ-flexible regex for a sentence or clause."""
    tokens = [re.escape(t) for t in re.split(r"[\s\u200c\.,،؛:()\[\]«»\"']+", sentence.strip()) if t]
    if not tokens:
        return re.compile(re.escape(sentence))
    gap = r"[\s\u200c\-\.,،؛:()\[\]«»\"'~]*"
    return re.compile(gap.join(tokens))


def build_anchor_ngrams(sentence: str, n: int = 5) -> list[str]:
    """Generate sliding n-word anchor phrases for fallback matching across inline LaTeX."""
    words = [w for w in re.split(r"[\s\.,،؛:()\[\]«»\"']+", sentence.strip()) if w]
    if len(words) <= n:
        return [" ".join(words)] if words else []
    step = max(1, n // 2)
    anchors = [" ".join(words[i : i + n]) for i in range(0, len(words) - n + 1, step)]
    last = " ".join(words[-n:])
    if last not in anchors:
        anchors.append(last)
    return anchors


def scan_sentence(
    sentence: str,
    root: Path,
    files: list[Path],
    context_lines: int,
) -> tuple[int, int, list[str], str]:
    """Match a full sentence, falling back to 5-word anchor n-grams if inline LaTeX blocks exact matching."""
    regex = build_sentence_pattern(sentence)
    total_matches, total_lines, out_lines = scan_term(sentence, regex, root, files, context_lines)
    if total_matches > 0:
        return total_matches, total_lines, out_lines, "exact"

    anchors = build_anchor_ngrams(sentence, n=5)
    seen_hits: set[tuple[str, int]] = set()
    merged_lines: list[str] = []
    anchor_matches = 0
    for anchor in anchors:
        a_regex = build_sentence_pattern(anchor)
        a_matches, _, a_lines = scan_term(anchor, a_regex, root, files, context_lines)
        if a_matches > 0:
            anchor_matches += a_matches
            merged_lines.append(f"--- Anchor: `{anchor}` (x{a_matches}) ---")
            for line in a_lines:
                merged_lines.append(line)
            for line in a_lines:
                m = re.match(r"^\[(\d+)\]", line)
                if m:
                    seen_hits.add((anchor, int(m.group(1))))
    return anchor_matches, len(seen_hits), merged_lines, "anchor-fallback"


def scan_term(
    term: str,
    regex: re.Pattern[str],
    root: Path,
    files: list[Path],
    context_lines: int,
) -> tuple[int, int, list[str]]:
    """Scan canonical dissertation files for one term and format contextual lines."""
    out_lines: list[str] = []
    total_matches = 0
    total_lines = 0

    for fpath in files:
        if not fpath.exists():
            continue
        lines = fpath.read_text(encoding="utf-8", errors="ignore").splitlines()
        rel = fpath.relative_to(root).as_posix()
        file_hits: list[str] = []

        for idx, line in enumerate(lines, start=1):
            matches = regex.findall(line)
            if not matches:
                continue
            total_matches += len(matches)
            total_lines += 1
            if context_lines <= 0:
                file_hits.append(f"[{idx}] (x{len(matches)}) {matches}: {line.strip()}")
            else:
                start = max(0, idx - 1 - context_lines)
                end = min(len(lines), idx + context_lines)
                file_hits.append(f"[{idx}] (x{len(matches)}) {matches}:")
                for c_idx in range(start, end):
                    marker = ">" if c_idx + 1 == idx else " "
                    file_hits.append(f"  {marker} {c_idx + 1}: {lines[c_idx].rstrip()}")

        if file_hits:
            out_lines.append(f"=== {rel} ({len(file_hits) if context_lines <= 0 else sum(1 for h in file_hits if h.startswith('['))} lines) ===")
            out_lines.extend(file_hits)

    return total_matches, total_lines, out_lines


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract all contextual occurrences for target terms across the dissertation."
    )
    parser.add_argument(
        "--terms",
        "-t",
        nargs="+",
        default=[],
        help="Target words/phrases (space-separated args or comma/Persian-comma separated).",
    )
    parser.add_argument(
        "--sentences",
        "-s",
        nargs="+",
        default=[],
        help="Full sentences or passages to locate without splitting on internal commas.",
    )
    parser.add_argument(
        "--out-dir",
        "-o",
        default=str(Path(tempfile.gettempdir()) / "refine_thesis_extracts"),
        help="Output directory for per-term extract files.",
    )
    parser.add_argument(
        "--root",
        "-d",
        default=str(DEFAULT_ROOT),
        help="Dissertation workspace root directory.",
    )
    parser.add_argument(
        "--context",
        "-c",
        type=int,
        default=0,
        help="Surrounding context lines before/after each hit (default: 0 = full matched line).",
    )
    parser.add_argument(
        "--mode",
        "-m",
        choices=["smart", "word", "literal", "regex"],
        default="smart",
        help="Matching mode for --terms: smart Persian inflection-aware (default), exact word, ZWNJ-flexible literal, or raw regex.",
    )
    args = parser.parse_args()

    terms = parse_terms(args.terms) if args.terms else []
    sentences = [s.strip() for s in args.sentences if s.strip()]
    if not terms and not sentences:
        print("[ERROR] Provide at least one --terms or --sentences argument.", file=sys.stderr)
        return 1

    root = Path(args.root).resolve()
    out_dir = Path(args.root and args.out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)
    files = [root / rel for rel in CANONICAL_REL_FILES]

    print(f"Output directory: {out_dir}")
    for idx, term in enumerate(terms, start=1):
        regex = build_pattern(term, args.mode)
        total_matches, total_lines, out_lines = scan_term(
            term, regex, root, files, args.context
        )
        out_path = out_dir / safe_filename(idx, term, prefix="extract")
        out_path.write_text("\n".join(out_lines), encoding="utf-8")
        print(f"{term}: total={total_matches}, lines={total_lines} -> {out_path.name}")

    for idx, sentence in enumerate(sentences, start=1):
        total_matches, total_lines, out_lines, match_kind = scan_sentence(
            sentence, root, files, args.context
        )
        out_path = out_dir / safe_filename(idx, sentence, prefix="sentence")
        out_path.write_text("\n".join(out_lines), encoding="utf-8")
        preview = sentence if len(sentence) <= 60 else sentence[:57] + "..."
        print(f"[sentence/{match_kind}] {preview}: total={total_matches}, lines={total_lines} -> {out_path.name}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
