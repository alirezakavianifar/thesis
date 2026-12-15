#!/usr/bin/env python3
"""
Queryable Living Catalog CLI for thesis-persian-terminology.
Avoids reading 120-164 KB files into LLM context during routine lookups or rule additions.
"""

import argparse
import json
import re
import sys
from pathlib import Path

REFS_DIR = Path(__file__).resolve().parent.parent / "references"
RULES_PATH = REFS_DIR / "rules.json"
LEGACY_DICT = REFS_DIR / "terminology_dictionary.md"
SHARDS = {
    "core": REFS_DIR / "glossary_core.md",
    "rl_math": REFS_DIR / "glossary_rl_math.md",
    "cps_avionics": REFS_DIR / "glossary_cps_avionics.md",
    "prose_style": REFS_DIR / "glossary_prose_style.md",
}


def cmd_lookup(query: str, limit: int = 12):
    q = query.strip().lower()
    with open(RULES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    rule_hits = []
    for kind in ("term_rules", "raw_line_rules"):
        for r in data.get(kind, []):
            blob = f"{r['pattern']} {r['replacement']} {r['desc']}".lower()
            if q in blob:
                rule_hits.append((kind, r))

    dict_hits = []
    for path in [*SHARDS.values(), LEGACY_DICT]:
        if not path.exists():
            continue
        with open(path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if line.startswith("|") and not line.startswith("| Concept") and not line.startswith("| :---"):
                    if q in line.lower():
                        dict_hits.append((path.name, line.strip()))

    print(f"=== Living Catalog Lookup: `{query}` ===")
    print(f"Regex Rules ({len(rule_hits)} match(es)):")
    for kind, r in rule_hits[:limit]:
        tag = "RAW" if kind == "raw_line_rules" else "TERM"
        print(f"  [{tag}] /{r['pattern']}/ -> `{r['replacement']}` | {r['desc']}")
    if len(rule_hits) > limit:
        print(f"  ... ({len(rule_hits) - limit} more rules omitted)")

    print(f"\nDictionary Entries ({len(dict_hits)} match(es)):")
    for fname, row in dict_hits[:limit]:
        cols = [c.strip() for c in row.strip("|").split("|")]
        summary = " | ".join(cols[:3]) if len(cols) >= 3 else row[:160]
        print(f"  [{fname}] {summary}")
    if len(dict_hits) > limit:
        print(f"  ... ({len(dict_hits) - limit} more entries omitted)")


def cmd_add_rule(args):
    try:
        re.compile(args.pattern)
    except re.error as exc:
        print(f"[ERROR] Invalid regex pattern: {exc}", file=sys.stderr)
        return 1

    with open(RULES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    key = "raw_line_rules" if args.raw else "term_rules"
    for existing in data.get(key, []):
        if existing["pattern"] == args.pattern:
            print(f"[SKIP] Pattern already exists in {key}: {args.pattern}")
            return 0

    data[key].append({
        "pattern": args.pattern,
        "replacement": args.replace,
        "desc": args.desc,
    })
    with open(RULES_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
    print(f"[OK] Added rule to {key} in rules.json (total {len(data[key])}).")

    if args.shard:
        shard_path = SHARDS[args.shard]
        concept = args.concept or args.replace
        row = f"| **{concept}** | **`{args.replace}`** | ❌ `{args.pattern}` | {args.desc} |\n"
        with open(shard_path, "a", encoding="utf-8") as f:
            f.write(row)
        print(f"[OK] Appended row to {shard_path.name}.")
    return 0


def main():
    parser = argparse.ArgumentParser(description="Query or update the thesis Living Catalog without loading 160 KB files.")
    sub = parser.add_subparsers(dest="cmd")

    parser.add_argument("--lookup", type=str, help="Search rules.json and glossaries by keyword.")
    parser.add_argument("--limit", type=int, default=12, help="Max results per section for --lookup.")
    parser.add_argument("--add-rule", action="store_true", help="Add a new regex rule to rules.json.")
    parser.add_argument("--pattern", type=str, help="Regex pattern for --add-rule.")
    parser.add_argument("--replace", type=str, help="Mandatory replacement for --add-rule.")
    parser.add_argument("--desc", type=str, help="Rule rationale for --add-rule.")
    parser.add_argument("--raw", action="store_true", help="Add to raw_line_rules instead of term_rules.")
    parser.add_argument("--shard", choices=list(SHARDS.keys()), help="Optional glossary shard to append a summary row.")
    parser.add_argument("--concept", type=str, help="Concept column for glossary shard row.")

    args = parser.parse_args()
    if args.lookup:
        cmd_lookup(args.lookup, args.limit)
        return 0
    if args.add_rule:
        if not (args.pattern and args.replace and args.desc):
            print("[ERROR] --add-rule requires --pattern, --replace, and --desc.", file=sys.stderr)
            return 1
        return cmd_add_rule(args)
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
