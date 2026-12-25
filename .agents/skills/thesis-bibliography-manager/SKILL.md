---
name: thesis-bibliography-manager
description: >-
  Audits, verifies, and formats BibTeX citations and bibliographic entries for the doctoral dissertation. Use when checking for undefined citations, adding new references to References.bib or MyReferences.bib, verifying IEEE-FA formatting, or managing footnote conventions (\LTRfootnote).
---

# Bibliography & Citation Management Skill

This skill manages bibliographic references and citations across `thesis_full_toc_persian_v3.tex`, `chapters/*.tex`, and the dual BibTeX repositories (`References.bib` and `MyReferences.bib`).

## Citation Rules & Guidelines

### 1. Dual BibTeX Structure
- **`MyReferences.bib`**: Contains the author's published and submitted papers (ACM, IEEE, etc.).
- **`References.bib`**: Contains all external literature, baseline papers, and foundational works.
- Both files are compiled using `ieeetr-fa` style:
  ```latex
  \bibliographystyle{ieeetr-fa}
  \bibliography{References,MyReferences}
  ```

### 2. In-Text Citation Formatting
- Citations in Persian text render with Persian digits: `[۲]`.
- **NEVER** wrap `\cite` in `\lr{\cite{...}}`. Keep it bare: `مطابق با پژوهش پیشین \cite{...}`.
- Every citation key used in any `.tex` file must resolve to a valid BibTeX entry with 0 undefined citation warnings.

### 3. Footnote Conventions
- **Global First-Mention Invariant**: Footnote each English equivalent, acronym expansion, foreign author name, tool URL, or explanatory note **only on its first occurrence across the entire dissertation** (`thesis_full_toc_persian_v3.tex` reading order: `chapter1` $\rightarrow$ `chapter6` $\rightarrow$ `appendices`). Never repeat the same footnote in subsequent chapters or on different pages.
- **Prose Non-Acronym English Terms**: Move English equivalents to `\LTRfootnote{...}` on **first mention globally**. Omit duplicate parentheticals and footnotes on later mentions.
- **Active Uppercase Acronyms**: Reused uppercase acronyms keep `(\lr{ACRONYM})\LTRfootnote{Full Expansion}` on first global mention; strip redundant parentheticals on later mentions unless the acronym itself is used directly in prose (e.g., `\lr{DQN}`).
- **Foreign Author Names**: Place `\LTRfootnote{First Last [et al.]}` on first global mention.
- **Tool URLs**: Use `\footnote{<Short Persian label>: \lr{\url{...}}}` on first global mention.
- **Strict Prohibition**: Never place `\LTRfootnote` inside `\section`, `\subsection`, `\subsubsection`, `\paragraph`, `\caption`, or `tabular`.
- **Rendered Layout Contract**: Strict `1..N` order in `commands.tex` — Persian footnotes one per line (`\setRTL`), consecutive `\LTRfootnote`s merged on one left-aligned line separated by ASCII `, ` (`\char44` under `\resetlatinfont`). See `thesis-latex-typesetting` §5 for implementation invariants.

### 4. Table Citation Provenance (Strict Data-Source Rule)
- Place inline `\cite{...}` inside **results tables** strictly on cells/columns whose **numerical values are actually taken from published articles** (e.g., literature `v1*` reference baselines or reported `NSGA-III >100 s` timings).
- Do **not** attach `\cite{...}` next to competing algorithm names for rows measured by **this dissertation's own experimental re-runs**; instead, keep algorithmic introduction citations in the setup section and point to them via one concise table footnote.
- **Preserve source footnotes during table splits**: Whenever splitting a table, verify that every cell-level literature-source footnote is carried over to its new companion table (never silently dropped).

---

## Automated Citation & Footnote Audit Runbooks

To scan all `.tex` files for unresolved `\cite{...}` keys or orphaned BibTeX entries:
```powershell
python .agents/skills/thesis-bibliography-manager/scripts/audit_citations.py
```

To scan all `.tex` files for duplicate footnotes (intra-chapter, cross-chapter, duplicate URLs, cross-command definitions) or forbidden footnote contexts:
```powershell
python .agents/skills/thesis-bibliography-manager/scripts/audit_footnotes.py
```

