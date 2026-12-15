#!/usr/bin/env python3
"""
Comprehensive Persian Terminology Audit Script for Thesis Source Files.
Loads compiled regex rules from ../references/rules.json and scans
chapters/*.tex + thesis_full_toc_persian_v3.tex (or --files targets).
"""

import argparse
import json
import re
import sys
from pathlib import Path

RULES_PATH = Path(__file__).resolve().parent.parent / "references" / "rules.json"


def load_rules(rules_path: Path = RULES_PATH):
    with open(rules_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    compiled_term = [
        (re.compile(r["pattern"]), r["replacement"], r["desc"])
        for r in data.get("term_rules", [])
    ]
    compiled_raw = [
        (re.compile(r["pattern"]), r["replacement"], r["desc"])
        for r in data.get("raw_line_rules", [])
    ]
    return compiled_term, compiled_raw


COMPILED_RULES, COMPILED_RAW_RULES = load_rules()


def audit_file(file_path: Path):
    with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
        lines = f.readlines()

    violations = []
    for line_idx, line in enumerate(lines, start=1):
        stripped = line.strip()
        if stripped.startswith("%"):
            continue
        raw_no_comment = re.sub(r"(?<!\\)%.*$", "", line)
        # Strip \lr{...} blocks to avoid flagging English references or package names
        clean_line = re.sub(r"\\lr\{[^}]*\}", "", raw_no_comment)

        for pattern, repl, desc in COMPILED_RULES:
            for match in pattern.finditer(clean_line):
                violations.append({
                    "line": line_idx,
                    "matched": match.group(0),
                    "replacement": repl,
                    "desc": desc,
                    "context": stripped[:120],
                })
        for pattern, repl, desc in COMPILED_RAW_RULES:
            for match in pattern.finditer(raw_no_comment):
                violations.append({
                    "line": line_idx,
                    "matched": match.group(0),
                    "replacement": repl,
                    "desc": desc,
                    "context": stripped[:120],
                })
    return violations


def main():
    parser = argparse.ArgumentParser(description="Audit thesis LaTeX files for Persian terminology rules.")
    parser.add_argument("--files", nargs="*", help="Optional specific .tex files to audit instead of all canonical files.")
    parser.add_argument("--fix", action="store_true", help="Reserved flag for compatibility.")
    args = parser.parse_args()

    root_dir = Path("e:/projects/thesis")
    if args.files:
        tex_files = [Path(p) if Path(p).is_absolute() else (root_dir / p) for p in args.files]
    else:
        tex_files = sorted(list(root_dir.glob("chapters/*.tex")) + [root_dir / "thesis_full_toc_persian_v3.tex"])

    total_violations = 0
    all_reports = {}

    for f in tex_files:
        if not f.exists():
            continue
        v_list = audit_file(f)
        all_reports[f.name] = v_list
        total_violations += len(v_list)

    print("=" * 70)
    print(" " * 15 + "PERSIAN TERMINOLOGY AUDIT REPORT")
    print("=" * 70)

    for fname, violations in all_reports.items():
        if violations:
            print(f"\n[X] {fname}: {len(violations)} violation(s)")
            for v in violations:
                print(f"  Line {v['line']}: `{v['matched']}` -> `{v['replacement']}` ({v['desc']})")
        else:
            print(f"[PASS] {fname}: 100% Compliant (0 violations)")

    print("\n" + "=" * 70)
    print(f"TOTAL VIOLATIONS FOUND: {total_violations}")
    print("=" * 70)

    return 1 if total_violations > 0 else 0


if __name__ == "__main__":
    sys.exit(main())
