---
name: refine-thesis
description: >-
  Runs an end-to-end contextual terminology, orthography, and scholarly prose audit
  for target Persian/English terms, full sentences/passages, or text inside attached
  images across all dissertation LaTeX files (thesis_full_toc_persian_v3.tex, chapters/*.tex).
  Triggered by `/refine-thesis` (e.g. `/refine-thesis معماری, رویکرد`, `/refine-thesis "<sentence>"`,
  or `/refine-thesis` with attached PDF/screenshot images) and synchronizes the Living Catalog
  (AGENTS.md, terminology_dictionary.md, rules.json).
---

# Dissertation Contextual Term Refinement Skill (`/refine-thesis`)

This workspace skill orchestrates the authoritative 4-phase contextual audit and Living Catalog synchronization workflow for the doctoral dissertation whenever the user invokes `/refine-thesis <terms | sentences | images>` (optionally paired with `/plan`).

> [!IMPORTANT]
> **Plan-First Gate**: By default, execute Phases 1–3 first to present a structured diagnostic plan (summary table, edge-case Open Questions, and concrete diffs) — writing an Implementation Plan artifact when `/plan` is active or presenting a clear change proposal — and **wait for explicit user approval** (`proceed` / artifact approval) before modifying `.tex` files, `AGENTS.md`, `terminology_dictionary.md`, or `audit_terms.py`.

---

## Core Lexical & Sentence Selection Principle

Every term choice, sentence rewrite, and Living Catalog rule proposed under `/refine-thesis` MUST satisfy two ordered criteria:

1. **First — Common in Software Engineering & Computer Science**: Prefer words, collocations, and sentence patterns that are **widely established and commonly used in Software Engineering and Computer Science** (Persian SE/AI/Formal Methods literature), avoiding literary, legalistic, philosophical, humanities, or literal English-calque phrasing.
2. **Second — As Simple to Understand as Possible**: Among alternatives that satisfy Criterion 1 and preserve exact technical/mathematical meaning, choose the **simplest, clearest, and easiest-to-read** word and sentence structure for the reader (short declarative clauses, direct verbs, minimal *Ezafe* stacking, and zero unnecessary jargon).
3. **Active Simplification Search**: Never settle for a dense, heavy, or ornate phrasing merely because it is technically valid—**always actively look for simpler words and simpler sentences** that satisfy both criteria above.

---

## Authoritative Governance & References

Always cross-check candidate changes against the workspace rules and sibling skills before proposing replacements:
- Master directive & tone/terminology invariants: [AGENTS.md](../../../AGENTS.md)
- Persian technical dictionary: [terminology_dictionary.md](../thesis-persian-terminology/references/terminology_dictionary.md)
- Polysemous arbitration criteria (`سنتز`, `استنتاج`, `روش/رویکرد/معماری`, `موازنه`, `تبادل/انتقال/گذار`): [disambiguation_guide.md](../thesis-persian-terminology/references/disambiguation_guide.md)
- Prose & AI-hype audit: [thesis-scholarly-writing](../thesis-scholarly-writing/SKILL.md)
- Chapter boundaries: [chapter_boundaries.md](../thesis-chapter-architect/references/chapter_boundaries.md)

---

## Step-by-Step Refinement Pipeline

### Phase 1: Input Triage & Full Multi-File Extraction
1. **Classify Input Mode(s)** (one or more may be present simultaneously):
   - **1A. Term Mode**: Short 1–4 word tokens separated by `,`, `،`, or whitespace. If a token appears to have a user typo (e.g., missing delimiter `مداجههقابلیت` or misspelled root `تیمن`), split/include **both** the exact literal token (to prove `0` matches) and the intended root.
   - **1B. Sentence / Passage Mode**: Full clauses, sentences, or multi-sentence excerpts (e.g., containing verbs, punctuation, quotes, or `>= 5` words). **Never** split a sentence on its internal `,` or `،`! Extract **both**:
     1. The full sentence via `--sentences` (to locate its exact `.tex` file and line(s)), and
     2. Any suspect technical terms, calques, or verbs inside that sentence via `--terms` (to verify consistency across all 8 canonical `.tex` files).
   - **1C. Image Mode (Multimodal Text & Typography Extraction)**: When one or more images (PDF screenshots, footnotes, tables, captions, headings) are attached:
     1. Transcribe **every** visible text block from the image(s) (body prose, footnotes, table cells, captions), noting rendered numbers/BiDi artifacts.
     2. Strip rendered footnote numbers/line-wraps and convert rendered math/decimals (e.g., `۳/۵` $\rightarrow$ `$3.5$`) into clean search anchors.
     3. Map every visible text block back to its exact `.tex` file and line number(s) using `extract_batch.py --sentences ...` (or `rg -n`) across all 8 canonical files.
     4. If the user provides **only** image(s) without narrowing instructions, audit **all** visible text blocks in the image(s); if paired with terms/sentences, audit both.
2. **Extract Every Occurrence Across All 8 Canonical Files**:
   Run the workspace batch extractor (with `--terms`, `--sentences`, or both):
   ```powershell
   python .agents/skills/refine-thesis/scripts/extract_batch.py --terms "<term1>" "<term2>" --sentences "<sentence1>" --out-dir "<scratch_dir>"
   ```
   (`--sentences` automatically falls back to sliding 5-word anchor n-grams if inline `\footnote{...}`, `\lr{...}`, or `$...$` blocks exact matching. When executing inside a conversation with an artifact scratch folder, pass `--out-dir "<appDataDir>\brain\<conversation-id>\scratch"`.)
3. **Inspect 100% of Matches**: Read every generated `extract_*.txt` and `sentence_*.txt` file completely (using `ByteOffset` chunks if $>46\text{ KB}$). Never rely only on top matches or counts. For candidate edits requiring surrounding paragraph/table/caption context, read bounded `<100`-line slices of the target `.tex` files.

### Phase 2: Four-Axis Contextual Evaluation
Evaluate **every occurrence** in its syntactic, mathematical, and chapter context across four axes, applying the **Core Lexical & Sentence Selection Principle** (CS/SE-common first, simplest to understand second) as the overarching decision rule:

1. **Epistemological & Architectural Taxonomy**:
   - Enforce `روش` (`RS-DRL`, named baselines) vs. `رویکرد` (paradigms/families, `رویکرد فیلتر ایمنی زمان اجرا`) vs. `معماری`/`الگو`/`چارچوب` (`معماری دوسطحی \rsdrlplus`, `الگوی \sgos`, `الگوی \caepv`).
   - Enforce `وارسی مدل [آماری]` (`UPPAAL-SMC`/`PRISM`) vs. `اعتبارسنجی صوری` (`Formal Verification`) vs. exhaustive/surrogate candidate checks.
   - Enforce strict domain distinctions: `ایمنی` (*Safety*) vs. `امنیت` (*Security*), `محرک‌ها` (*Actuators*) vs. `عملگرها` (*Operators*), `سیستم` (managed/CPS) vs. `سامانه` (banned), `واحد` (`MAPE-K` blocks) vs. `مؤلفه` (vector elements/CBSE), and exact PG-ALR framing (3 sequential stages across 2 execution branches).
2. **CS/SE Standard Phrasing, Simplicity & Calque Elimination**:
   - Flag literal English calques (e.g., `عدم‌قطعیت سنگین`, `جریمه سنگین مصرف باتری`, `تضعیف صوری`, `در مواجهه با ... روبه‌روست`, `با نرخی درجه‌دوم`, `عدم قابلیت تطبیق`, `قابلیت اعتماد ملموس`, subjectless passives lacking `از`).
   - Check false cognates and mathematical pairings (`بازه` vs. `دامنه`, `تأخیر` vs. `زمان اجرا`, geometric `حول $a_0$`, `پاداش ترکیبی` in Eq. `\ref{eq:rsdrl_mult_reward}`, `اهداف ترکیبی \lr{TTS}`).
   - Actively seek **simpler words and shorter, clearer sentence structures** that are standard in Software Engineering and Computer Science—breaking deep *Ezafe* chains, unpacking compressed nominalizations, and replacing stiff or obscure words whenever a simpler CS/SE-standard wording preserves exact meaning.
3. **Persian Orthography & ZWNJ Uniformity**:
   - Standardize ZWNJ compounds (`حلقه‌بسته`, `قابل‌اعتماد`, `زمان‌آگاه`, `شبیه‌ساز`, `پنج‌گانه`/`شش‌گانه`, `پیش‌نگرانه`, `گوش‌دادن`) and joined forms (`برخلاف`, numeric `۶۰گانه`/`۸گانه`).
   - Enforce hamza (`مأموریت`, `مؤلفه`) and remove archaic extra `ی` (`شبکه‌ی` $\rightarrow$ `شبکه`).
4. **Clustering, Pleonasm & Anti-Hype Check**:
   - Eliminate nearby lexical echoes (e.g., adjacent `محوری` + `حول`, repeated `در مواجهه با ... روبه‌روست`, duplicate `برخط` in the same clause), stacked modifiers (`آموزش سنگین عمیق`), and banned bureaucratic/AI fillers (`می‌گردد`, `می‌نماید`, `نوین`, `چشمگیر`, `فوق‌العاده`).
5. **Sentence-Level & Image-Typography Checks** (when auditing sentences or attached images):
   - **Sentence structure**: Break run-on clauses (`بوده و ... و ...`) into crisp declarative sentences, eliminate sentence fragments (e.g., unanchored `که ...` clauses in footnotes), replace passive agent calques (`توسط ...`) with active or subjectless CS/SE constructions, and check every embedded term against `manage_catalog.py --lookup`.
   - **Rendered image typography**: Inspect attached screenshots for BiDi isolation defects (`\lr{...}`), math-mode numeral formatting (`۳/۵` vs `$3.5$`), broken ZWNJ compounds, overflowing lines, and footnote/caption consistency.

### Phase 3: Triage, Approval Gate & Synchronized Edits
1. **Present Plan & Edge Cases**: Group findings into **definite defects** vs. **stylistic/nuanced candidates**. Present concrete diffs with clickable `file:///path#L...` links and 2–4 sharp Open Questions (using an Implementation Plan artifact with `RequestFeedback: true` when `/plan` is active or when multi-file changes span chapters). Stop and wait for explicit approval before editing repository files.
2. **Apply Surgical Edits**: After approval, edit only the verified lines in `.tex` files without disturbing unrelated prose, citations, or labels.
3. **Synchronize the Living Catalog** (ensuring all newly codified equivalents are first CS/SE-common and second as simple as possible):
   - Append concise rule bullets in Section 4 of [AGENTS.md](../../../AGENTS.md).
   - Add a summary row to [terminology_dictionary.md](../thesis-persian-terminology/references/terminology_dictionary.md).
   - Add precision-tested regex checks to [audit_terms.py](../thesis-persian-terminology/scripts/audit_terms.py) (`COMPOUND_RULES` or `RAW_LINE_RULES`), verifying zero false positives against valid usages.

### Phase 4: Full-Pipeline Verification
1. **Run Automated Audits & Post-Edit Extraction**:
   ```powershell
   python .agents/skills/thesis-persian-terminology/scripts/audit_terms.py
   python .agents/skills/thesis-scholarly-writing/scripts/audit_prose.py
   python .agents/skills/refine-thesis/scripts/extract_batch.py --terms "<term1>" "<term2>" --out-dir "<scratch_dir>"
   ```
   Require `TOTAL VIOLATIONS FOUND: 0` and `TOTAL STYLE VIOLATIONS: 0 | ADVISORY WARNINGS: 0`.
2. **Compile Full Dissertation (Whenever `.tex` Files Were Modified)**:
   If an interrupted build previously left partial `.aux`/`.out` files, run `clean_build.py` first; otherwise execute:
   ```powershell
   .\compile_thesis.ps1
   ```
   Confirm exit code `0`, `Undefined references: 0`, `Undefined citations: 0`, `Hyperref warnings: 0`, `Overfull \hbox > 10pt: 0`, and automatic auxiliary artifact purge.
3. **Record Results**: Update `walkthrough.md` (when present in the artifact directory) and summarize modified files, Living Catalog updates, post-edit occurrence counts, and build verification metrics using clickable `file:///` links.
