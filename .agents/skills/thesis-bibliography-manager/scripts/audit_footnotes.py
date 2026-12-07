#!/usr/bin/env python3
r"""
Audits footnotes across the entire dissertation in document inclusion order:
1. Checks for exact/normalized duplicate \LTRfootnote, \RTLfootnote, and \footnote entries.
2. Checks for duplicate URLs across footnotes.
3. Checks for cross-command duplicates where an \LTRfootnote{Term} duplicates a parenthetical
   (\lr{Term}) already introduced inside an earlier Persian \footnote{...}.
4. Checks for forbidden footnote placement inside headings, captions, or tabular environments.
"""

import re
import sys
from collections import defaultdict
from pathlib import Path

DOC_ORDER = [
    "thesis_full_toc_persian_v3.tex",
    "chapters/chapter1.tex",
    "chapters/chapter2.tex",
    "chapters/chapter3.tex",
    "chapters/chapter4.tex",
    "chapters/chapter5.tex",
    "chapters/chapter6.tex",
    "chapters/appendices.tex",
]


def extract_footnotes(filepath: Path):
    """Extract all footnotes with brace matching and line numbers."""
    with open(filepath, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    text_no_comments = []
    for idx, line in enumerate(lines, 1):
        clean = re.sub(r"(?<!\\)%.*$", "", line)
        text_no_comments.append((idx, clean))

    full = "".join(c for _, c in text_no_comments)
    line_starts = []
    pos = 0
    for idx, clean in text_no_comments:
        line_starts.append((pos, idx))
        pos += len(clean)

    def get_line(offset: int) -> int:
        lo, hi = 0, len(line_starts) - 1
        while lo <= hi:
            mid = (lo + hi) // 2
            if line_starts[mid][0] <= offset:
                lo = mid + 1
            else:
                hi = mid - 1
        return line_starts[hi][1]

    results = []
    for m in re.finditer(r"\\(LTRfootnote|RTLfootnote|footnote)\s*\{", full):
        cmd = m.group(1)
        start = m.end()
        depth = 1
        i = start
        while i < len(full) and depth > 0:
            if full[i] == "{" and (i == 0 or full[i - 1] != "\\"):
                depth += 1
            elif full[i] == "}" and (i == 0 or full[i - 1] != "\\"):
                depth -= 1
            i += 1
        arg = full[start : i - 1].strip()
        lineno = get_line(m.start())
        results.append((filepath.as_posix(), lineno, cmd, arg))
    return results, lines


def normalize_footnote(text: str) -> str:
    """Normalize whitespace, braces, and punctuation for duplicate detection."""
    s = re.sub(r"\\lr\{([^}]*)\}", r"\1", text)
    s = re.sub(r"\([^)]*\)", "", s)
    s = re.sub(r"[^a-zA-Z0-9\u0600-\u06FF\s]", " ", s)
    return re.sub(r"\s+", " ", s).strip().lower()


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    root_dir = Path("e:/projects/thesis")
    all_footnotes = []
    forbidden_hits = []

    for rel in DOC_ORDER:
        p = root_dir / rel
        if not p.exists():
            continue
        fns, raw_lines = extract_footnotes(p)
        all_footnotes.extend(fns)

        in_tabular = False
        for idx, line in enumerate(raw_lines, 1):
            clean = re.sub(r"(?<!\\)%.*$", "", line)
            if re.search(r"\\begin\{tabular\}", clean):
                in_tabular = True
            if re.search(r"\\end\{tabular\}", clean):
                in_tabular = False
            if in_tabular and re.search(r"\\(LTRfootnote|RTLfootnote|footnote)\{", clean):
                forbidden_hits.append((rel, idx, "tabular"))
            for hm in re.finditer(r"\\(section|subsection|subsubsection|paragraph|caption)\*?(?:\[[^\]]*\])?\s*\{", clean):
                cmd_name = hm.group(1)
                pos = hm.end()
                depth = 1
                while pos < len(clean) and depth > 0:
                    if clean[pos] == "{" and clean[pos - 1] != "\\":
                        depth += 1
                    elif clean[pos] == "}" and clean[pos - 1] != "\\":
                        depth -= 1
                    pos += 1
                inner = clean[hm.end() : pos - 1]
                if re.search(r"\\(LTRfootnote|RTLfootnote|footnote)\{", inner):
                    forbidden_hits.append((rel, idx, f"{cmd_name}"))

    print(f"Scanned {len(all_footnotes)} footnotes across {len(DOC_ORDER)} files.")

    norm_groups = defaultdict(list)
    url_groups = defaultdict(list)
    paren_defs = defaultdict(list)

    for rel, ln, cmd, arg in all_footnotes:
        norm = normalize_footnote(arg)
        if norm:
            norm_groups[norm].append((rel, ln, cmd, arg))
        for url in re.findall(r"https?://[^\s}]+", arg):
            url_groups[url.rstrip("/")].append((rel, ln, cmd, arg))
        if cmd == "footnote":
            for m in re.finditer(r"\(\\lr\{([^}]*)\}\)", arg):
                term = re.sub(r"\s+", " ", m.group(1)).strip().lower()
                if len(term) >= 4:
                    paren_defs[term].append((rel, ln, cmd, arg))

    errors = 0

    dup_norm = {k: v for k, v in norm_groups.items() if len(v) > 1}
    if dup_norm:
        print(f"\n[X] DUPLICATE FOOTNOTES DETECTED ({len(dup_norm)} groups):")
        for k, items in sorted(dup_norm.items()):
            print(f"  - '{items[0][3]}' ({len(items)}x):")
            for rel, ln, cmd, _ in items:
                print(f"      {rel}:{ln} (\\{cmd})")
            errors += len(items) - 1

    dup_urls = {k: v for k, v in url_groups.items() if len(v) > 1}
    if dup_urls:
        print(f"\n[X] DUPLICATE URL FOOTNOTES DETECTED ({len(dup_urls)}):")
        for url, items in sorted(dup_urls.items()):
            print(f"  - {url} ({len(items)}x):")
            for rel, ln, cmd, _ in items:
                print(f"      {rel}:{ln} (\\{cmd})")
            errors += len(items) - 1

    cross_dups = []
    for rel, ln, cmd, arg in all_footnotes:
        if cmd == "LTRfootnote":
            key = re.sub(r"\s+", " ", arg).strip().lower()
            if key in paren_defs:
                cross_dups.append((key, paren_defs[key][0], (rel, ln, cmd, arg)))
    if cross_dups:
        print(f"\n[X] CROSS-COMMAND DUPLICATES (\\footnote parenthetical -> \\LTRfootnote) ({len(cross_dups)}):")
        for key, first_occ, dup_occ in cross_dups:
            print(f"  - '{key}': first at {first_occ[0]}:{first_occ[1]}, repeated at {dup_occ[0]}:{dup_occ[1]}")
        errors += len(cross_dups)

    if forbidden_hits:
        print(f"\n[X] FORBIDDEN FOOTNOTE CONTEXTS ({len(forbidden_hits)}):")
        for rel, ln, ctx in forbidden_hits:
            print(f"  - {rel}:{ln} inside {ctx}")
        errors += len(forbidden_hits)

    if errors == 0:
        print("\n[PASS] 0 duplicate footnotes, 0 duplicate URLs, 0 cross-command duplicates, 0 forbidden contexts!")
    return 1 if errors > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
