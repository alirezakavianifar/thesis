---
name: thesis-scholarly-writing
description: >-
  Audits, refines, and humanizes academic Persian prose for the doctoral dissertation. Use when drafting or polishing thesis sections, eliminating AI hype words, conversational fillers, or empty rhetorical padding, and converting bullet lists into scholarly narrative paragraphs (Anti-Bullet Fatigue).
---

# Doctoral Scholarly Writing & Humanization Skill

This skill enforces high-impact doctoral prose standards modeled after top European and North American computer software engineering dissertations (e.g. Dr. Omid Gheibi, KU Leuven).

## Scholarly Prose Guidelines

### 1. Reader-Centricity & Cognitive Cadence
- Evaluate modified prose from the perspective of a rigorous external doctoral examiner.
- **CS/SE Standard First, Simplicity Second**: Use words and phrasing commonly established in Software Engineering and Computer Science first, and among valid options always select the **simplest, easiest-to-understand** words and sentence structures for the reader.
- If a sentence is long, convoluted, breathy, or causes excessive cognitive load, break it down into clean, balanced declarative clauses.
- Use natural sentence cadence and authoritative academic Persian.

### 2. Elimination of AI Hype Words & Promotional Rhetoric
Scholarly authority stems from mathematical proof and empirical benchmarks, never promotional rhetoric.
- ❌ **100% Strictly Purged**:
  - `نوین` $\rightarrow$ Use `پیشنهادی`, `مدرن`, `پیشرفته`, or `جدید`.
  - `انقلابی`, `شگفت‌انگیز`, `دگرگون‌ساز`.
  - `چشمگیر` $\rightarrow$ Use `به طور قابل‌ملاحظه‌ای`, `شدید`, or report exact quantitative deltas ($23.22\%$).
  - `فوق‌العاده` $\rightarrow$ Use `با رواداری محدود`, `بسیار باریک`, or state the quantitative bound.
  - Casual prefix `فوق` (`فوق‌سریع`, `فوق‌العاده`).

### 3. Elimination of Conversational Fillers & Rhetorical Padding
Strip away conversational throat-clearing:
- ❌ **Banned Fillers**:
  - `شایان ذکر است که`
  - `لازم به یادآوری است که`
  - `بدیهی است که`
  - `همان‌طور که می‌دانیم`
  - `نکته جالب توجه این است که`
- ✔️ **Approved**: Direct, assertive declarative sentences.

### 4. Elimination of Redundant Calques & Stiff Pseudo-Philosophy
- ❌ Do NOT add `استاندارد` casually (e.g. `یادگیری تقویتی عمیق استاندارد` $\rightarrow$ `یادگیری تقویتی عمیق`).
- ❌ Avoid opaque, pseudo-philosophical calques such as `چرایی ناکارآمدی رویکردهای یکنواخت پیشین` (use `سنتی` or `تک‌سطحی`).
- ❌ Avoid artificial rhetorical qualifiers such as `موازنه عمیق` or `پیچیدگی عمیق` (use `برقراری موازنه` or `موازنه چندمعیاره/دقیق`).

### 5. The Anti-Bullet Fatigue Protocol
- Do NOT use fragmented `itemize` / `enumerate` bullet lists for standard expository paragraphs, taxonomies, or walkthroughs.
- Convert descriptive lists into flowing narrative paragraphs structured with bold inline headings: `\paragraph{عنوان مشخص:}`.
- Bullet and enumerated lists are **strictly reserved** for:
  1. Formal Research Questions (`RQ1` to `RQ6`).
  2. Core Architectural Innovations (Innovation 1 to 6).
  3. Formal mathematical induction and proof steps (Propositions 1 & 2).
  4. Formal baseline algorithm taxonomies and empirical threats to validity.

### 6. Verb Simplification & Anti-Bureaucratic Prose
- Replace ornate, bureaucratic, or needlessly compound Persian verbs with crisp, standard forms:
  - `می‌گردد / گردید` $\rightarrow$ `می‌شود / شد` (never `نگردید`; use `نشد`).
  - `می‌نماید / نمود` $\rightarrow$ `می‌کند / کرد` (or direct simple verbs like `نشان می‌دهد`, `محاسبه می‌کند`).
  - `می‌سازد` (when used as a generic auxiliary) $\rightarrow$ `می‌کند` / `فراهم می‌کند` / `ایجاد می‌کند`.
  - Heavy compounds (`انجام می‌پذیرد`, `تحقق می‌یابد`, `بهره می‌گیرد`, `به تصویر می‌کشد`, `مورد استفاده قرار می‌گیرد`, `دارا هستند`, `به طول می‌انجامد`, `بدل شود`) $\rightarrow$ `انجام می‌شود`, `استفاده می‌کند`, `نشان می‌دهد`, `استفاده می‌شود`, `دارند`, `طول می‌کشد`, `تبدیل شود`.
- Use simple copulas (`است`, `هستند`, `دارد`, `دارند`) instead of `می‌باشد`, `محسوب می‌شود`, or `قرار دارد` **with care so sentence meaning and aspect are preserved**.
- In Persian CS dissertations, use simple impersonal passive (`می‌شود`, `شده است`) for methodological steps and proofs, and simple active (`نشان می‌دهد`, `خلاصه می‌کند`, `ارزیابی می‌کند`) when the grammatical subject is a figure, table, algorithm, or module/component.

### 7. Anti-Redundant Demonstrative (`این`) Discipline
- Eliminate English-calque anaphoric shell fillers (`این امر`, `این موضوع`, `این کار`, `این ویژگی`, `این قابلیت`) by merging clauses (`که...`, `؛ وضعیتی که...`) or using a concrete subject.
- Avoid stacking meta-structural self-references (`این رساله`, `این پژوهش`, `این فصل`, `این بخش`) within the same paragraph; retain a single anchor and vary with `رساله حاضر`, `پژوهش حاضر`, `بخش اول/دوم`, or direct chapter/figure names.
- Break consecutive sentence-starter echoes (`این ...` / `در این ...`) and repeated `این <noun>` determiners (`این مسیر`, `این بردار`, `این روش`) when the referent is already explicit.
- Preserve idiomatic connectives (`با این حال،`, `با این وجود،`, `از این رو،`, `در غیر این صورت`) and genuine numerical/contrastive deixis (`این دو`, `این سه`, `این سه‌گانه`).

---

## Automated Prose Audit Runbook

To scan for banned hype words, fillers, and bullet list density:
```powershell
python .agents/skills/thesis-scholarly-writing/scripts/audit_prose.py
```

