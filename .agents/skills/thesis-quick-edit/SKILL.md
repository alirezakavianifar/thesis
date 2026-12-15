---
name: thesis-quick-edit
description: >-
  Lightweight, low-token workflow for small prose, typo, citation, or table edits
  in a single dissertation chapter. Avoids reading 120 KB+ reference files and skips
  full 187-page multi-pass compilation.
---

# Lightweight Thesis Quick-Edit Workflow

Use this skill instead of `refine-thesis` or full-corpus audits whenever the user asks for a localized fix in 1–2 chapters.

## 1. Bounded Read & Targeted Edit
- Search with `Select-String` / `rg -n` first; read only the `<= 80` lines around the target.
- If checking terminology for a specific word, query the Living Catalog via CLI (never read `terminology_dictionary.md` or `audit_terms.py`):
  ```powershell
  python .agents/skills/thesis-persian-terminology/scripts/manage_catalog.py --lookup "<term>"
  ```

## 2. Targeted Verification (Minimal Tokens)
1. Audit **only** the modified `.tex` file(s):
   ```powershell
   python .agents/skills/thesis-persian-terminology/scripts/audit_terms.py --files chapters/chapter4.tex
   ```
2. Draft-preview compile **only** the modified chapter in `-Fast -Quiet` mode:
   ```powershell
   .\compile_thesis.ps1 -Chapter 4 -Fast -Quiet
   ```
   (Run full `.\compile_thesis.ps1 -Quiet` only when cross-chapter labels, bibliography, or final submission PDF are affected.)
