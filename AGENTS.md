# Agent Instructions & Dissertation Scholarly Guidelines

This document is the concise master directive for AI agents operating on this doctoral dissertation repository. Detailed terminology tables, disambiguation guides, and chapter contracts live in `.agents/skills/` and are loaded on demand to preserve context budget.

> [!IMPORTANT]
> **Living Document & Dynamic Rule Maintenance Protocol**:
> Whenever a new rule is introduced, a term refined, or a constraint updated, update the Living Catalog via `manage_catalog.py --add-rule` (or the appropriate `.agents/skills/` file) rather than expanding `AGENTS.md` past `24 KB`.

---

## 1. Modular Workspace Skills & Skill-Set Profiles

1. **`thesis-quick-edit`** (`.agents/skills/thesis-quick-edit/`): Lightweight workflow for minor prose/typo/table edits (targeted `audit_terms.py --files` + single-chapter `-Fast -Quiet` compile).
2. **`thesis-latex-typesetting`** (`.agents/skills/thesis-latex-typesetting/`): XePersian BiDi layout, math-mode numeral formatting, table width constraints, and zero-defect log verification.
3. **`thesis-persian-terminology`** (`.agents/skills/thesis-persian-terminology/`): Queryable Persian technical dictionary (`manage_catalog.py`), sharded glossaries, and regex scanner (`audit_terms.py`).
4. **`thesis-scholarly-writing`** (`.agents/skills/thesis-scholarly-writing/`): Doctoral prose tone, elimination of AI hype words/fillers, and Anti-Bullet Fatigue discipline (`audit_prose.py`).
5. **`thesis-chapter-architect`** (`.agents/skills/thesis-chapter-architect/`): Epistemological scopes, negative boundaries, and guidelines for authoring chapters and appendices.
6. **`thesis-bibliography-manager`** (`.agents/skills/thesis-bibliography-manager/`): BibTeX integrity, `ieeetr-fa` styling, citation resolution, and footnote conventions (`audit_citations.py`).
7. **`thesis-git-discipline`** (`.agents/skills/thesis-git-discipline/`): Safe version control, 100MB file protection, automated push pipeline, and pre-receive hook defense (`safe_push.py`).
8. **`thesis-build-cleanup`** (`.agents/skills/thesis-build-cleanup/`): Post-compilation build hygiene and automated auxiliary file cleanup (`clean_build.py`).
9. **`refine-thesis`** (`.agents/skills/refine-thesis/`): Slash-command orchestrator (`/refine-thesis <terms>`) for multi-file extraction (`extract_batch.py`), 4-axis audit, Living Catalog sync, and full verification.

> **Token-Saving Skill Profiles**: Switch active workspace skill sets with `.agents/switch_profile.ps1 -Profile <writing|authoring|build|full>` (updates `.agents/skills.json`).

---

## 2. Git Remote & Automated Push Workflow

### 2.1 Remote Repository & Size Limit
- Remote: **`https://github.com/alirezakavianifar/thesis.git`**
- GitHub strictly enforces a 100MB file limit. **NEVER** commit large binaries, archives (`.rar`, `.zip`), build dumps, or compiled PDFs. Verify `.gitignore` before staging.

### 2.2 Automated Push on Keyword "push"
When the user uses the keyword **"push"** in a request, proactively execute:
```powershell
python .agents/skills/thesis-git-discipline/scripts/safe_push.py
```

---

## 3. Scholarly Tone, Humanization & Anti-AI Hype Discipline

1. **CS/SE-Standard & Simple Scholarly Persian**: First, use words and patterns established in Computer Science and Software Engineering; second, choose the simplest, clearest phrasing possible. Avoid run-on clauses, deep *Ezafe* chains, and rhetorical padding.
2. **Strictly Purged Hype Words (100% Banned)**: `نوین`, `انقلابی`, `شگفت‌انگیز`, `دگرگون‌ساز`, `چشمگیر`, `فوق‌العاده`, `فوق‌سریع`, `حیاتی`.
3. **Elimination of Conversational Fillers**: No `شایان ذکر است که`, `لازم به یادآوری است که`, `بدیهی است که`, `همان‌طور که می‌دانیم`, `نکته جالب توجه این است که`.
4. **Anti-Bullet Fatigue**: Use narrative paragraphs with `\paragraph{عنوان مشخص:}` for expository descriptions; reserve bullet lists for `RQ1`--`RQ6`, Core Innovations (1--6), mathematical proofs, and validity threats.
5. **Verb Simplification & Active/Passive Voice**: Prefer `می‌شود / شد` over `می‌گردد / گردید` (never `نگردید`), `می‌کند / کرد` over `می‌نماید / نمود`, and simple copulas (`است`, `هستند`, `دارد`) where meaning is unchanged. Use impersonal passive for methods/proofs and active verbs for figures/tables/algorithms.
6. **Anti-Redundant Demonstrative (`این`)**: Avoid calqued fillers (`این امر`, `این موضوع`, `این کار`) and stacked meta-references (`این رساله ... این فصل ...`).

---

## 4. Persian Technical Terminology Standards (Queryable Catalog)

Do **not** read the full `terminology_dictionary.md` (`164 KB`) or `audit_terms.py` during routine tasks. Query or update rules via CLI:
```powershell
python .agents/skills/thesis-persian-terminology/scripts/manage_catalog.py --lookup "<term>"
```
Core non-negotiable invariants (full list enforced by `audit_terms.py`):
- `سیستم` (never `سامانه`) | `بلادرنگ` (never `زمان واقعی` / `زمان‌حقیقی` / `بی‌درنگ`)
- `سیستم‌های خودوفق` / `خودوفقی` (never `خودتطبیق‌پذیر` / `خودتطبیقی` / `خودسازگار`)
- `انطباق` (structural: `چرخه انطباق`, `سیاست انطباق`) vs `انجام تطبیق` / `تطبیق` (action/comparative) vs `وفقی` (`فضای وفقی`, `گزینه وفقی`)
- `روش \lr{RS-DRL}` (never `چارچوب/پایه‌ای RS-DRL`) | `معماری دوسطحی \rsdrlplus` | `الگوهای \sgos و \caepv`
- `ریسمان` (never `نخ`) | `فرآیند` (never `پردازه`) | `سازوکار` (never `مکانیسم`) | `ایستا` (never `استاتیک`)
- `دسته / دسته‌های کوچک داده` (never `بچ / مینی‌بچ`) | `بافر بازپخش` (never `میانگیر`) | `ناهمگام` (never `غیرهمگام`)
- `غیربرخط / برخط` (never `آفلاین / آنلاین`) | `سوابق عملیاتی` (never `لاگ`) | `نمودار` (never `دیاگرام`)
- `اعتبارسنجی صوری` | `وارسی مدل (آماری)` (never `مدل‌چکینگ`) | `واسنجی` (never `کالیبراسیون`)
- `پشتیبان` (never `فال‌بک`) | `تجزیه‌ناپذیر` (never `اتمیک`) | `کنترل همروندی بدون قفل` | `شرایط رقابتی`
- `محرک‌ها` (*Actuators*) vs `عملگرها` (*Operators*) | `ایمنی` (*Safety*) vs `امنیت` (*Security*)
- `بازه / محدوده مقادیر` (*Range*) vs `دامنه` (*CS Domain*) | `حوزه کاربرد` (*Application Scope*)
- `آموزش شبکه(های) عصبی [عمیق]` (never bare `آموزش شبکه`) | `الگوی معماری نرم‌افزار` (never `الگوی تخصصی معماری دوسطحی`) | `پیکربندی انتخاب‌شده` (never `پیکربندی کنترلی برگزیده`)
- `وابسته به خبره` (never `دست‌ساز`) | `بدون بررسی خطای تقریب / تصادفی محض / بدون قید` (never `کورکورانه`) | `استقرار` only for systems/Docker/policies (`قرار دادن / به‌کارگیری` for units, filters, methods)
- `سیاست` (never `خط‌مشی`) | `محرک‌ها و بخش‌های اجرایی` (never `لایه محرک‌ها و اجزای اجرایی`) | `خواندن ناقص` (*Torn Reads*, never `خواندن بریده`)
- `گلوگاه زمانی` (never `تنگنای زمانی`) | `قرار دادن / گنجاندن` (never `تعبیه` outside embedded systems) | `تکمیل ناهمگام گذارها` (never `همبسته‌سازی`)
- `واحد پایش / واحد تحلیل / واحد برنامه‌ریزی / واحد اجرا` (for `MAPE-K` architectural units; never `حلقه پایش` or bare `برنامه‌ریز`)
- `فهرست` (never `لیست`) | `مسئله` (never `مساله`) | Clear, self-explanatory section/paragraph titles naming the target mechanism, metric, or testbed (never bare `چالش‌ها`, `مسیر سریع:`, or `نکات تحلیلی پیرامون...`)
- `معادله / معادلات` strictly for equations with unknowns to solve or canonical named equations (e.g., `معادلات بلمن`); `رابطه / روابط` (never `رابطه‌ی`) for defining formulas, set-builder definitions, selection rules, and equivalences (`\equiv`); `نامساوی` for $\le, \ge, <, >$ bounds (`eq:chernoff_bound`, `eq:complexity_bound`, `eq:app_invariant3_formal`)
- `ضریب مقیاس انحراف نسبی` (never `خطای کسری` / `ضریب مقیاس کسری` / `انحراف کسری`) | `ضریب توانی` (never `عبارت توان‌دار`) | `بدون سوگیری آماری` (never `شکاف حاشیه‌ای صفر`) | Reserve `تحقق` strictly for `تحقق اهداف / آستانه‌ها` (never `تحقق می‌یابد` / `محقق می‌سازد`)

---

## 5. Architectural Scopes & Chapter Negative Boundaries

Each chapter has an immutable scientific scope (details in [chapter_boundaries.md](.agents/skills/thesis-chapter-architect/references/chapter_boundaries.md)):
- **فصل ۱**: Research Contract, Trilemma, Sub-problems 1--3, \lr{RQ1}--\lr{RQ6}, 6 Innovations, Alignment Matrix. ❌ NO code, proofs, empirical tables, or physical kinematics.
- **فصل ۲**: Mathematical Foundations (MDP, DRL, SMC), Ground Truth Testbeds (DeltaIoT, DARTSim). ❌ NO proposed algorithms (`RS-DRL`, `\rsdrlplus`), NO empirical results, NO literature critiques.
- **فصل ۳**: 5-Dimensional Critical Taxonomy, Synthesis Matrix (Table 3.1), Tripartite Gap. ❌ NO textbook summaries, NO proposed mechanics, NO thesis experimental data.
- **فصل ۴**: **100% DOMAIN-AGNOSTIC**. `RS-DRL`, `\rsdrlplus`, `\sgos`, `\caepv` (`\pgalr`), Propositions 1 & 2. ❌ NO testbed-specific numbers in definitions, NO inlined code function names, NO empirical tables.
- **فصل ۵**: DeltaIoT & DARTSim benchmarks, 2,000 flights, ablations, Wilcoxon/Cohen's $d$. ❌ NO mathematical re-derivations, NO unsupported assertions.
- **فصل ۶**: Mechanistic theorization, Pareto trade-offs, SE guidelines, 4-D validity threats, 3 future horizons. ❌ NO new empirical figures/tables, NO algorithm re-derivations.
- **پیوست‌ها**: A: UML Workflows; B: Algorithm Listings; C: Extended Logs; D: Reproducibility Package.

---

## 6. LaTeX, XePersian & BiDi Typography Guidelines

1. **BiDi Math Mode**: Typeset decimals, fractions, thousands commas, decibels, and units in math mode: `$70.5\%$`, `$137/200$`, `$2{,}000$`, `$0.485\,\text{ms}$`, `$-40\,\text{dB}$`.
2. **Heading Safety**: Wrap math/Latin macros in `\texorpdfstring{$...$}{...}` inside headings.
3. **Cross-References**: Keep bare (`شکل \ref{fig:...}`, `جدول \ref{tab:...}`, `بخش \ref{sec:...}`)—never wrap in `\lr{...}`. Always cite equation/relation/inequality numbers explicitly via `\ref{eq:...}` (never positional phrases such as `رابطه زیر`, `رابطه بالا`, `معادلات فوق`, `نامساوی زیر`, or `به صورت زیر` before equations).
4. **Footnotes**: Use `\LTRfootnote{...}` on **first mention globally**; never inside headings, captions, or tables.
5. **Mandatory Build Pipeline (`compile_thesis.ps1`)**: Never invoke `xelatex`/`bibtex` manually. Always use:
   ```powershell
   .\compile_thesis.ps1 -Quiet          # Full thesis (compact output)
   .\compile_thesis.ps1 -Chapter 4 -Fast -Quiet   # Single-chapter draft preview
   ```
   Acceptable build criteria (`verify_build.py`): `Undefined references: 0`, `Undefined citations: 0`, `Hyperref warnings: 0`, `Overfull \hbox > 10pt: 0`. Intermediate files are purged via `clean_build.py`.

---

## 7. Dynamic Rule Synchronization Protocol

When adding/refining rules:
1. Update the target `.tex` files.
2. Run `manage_catalog.py --add-rule ...` (updates `rules.json` and the target glossary shard) rather than bloating `AGENTS.md`.
3. Run `audit_terms.py` and `audit_prose.py` before committing/pushing.
