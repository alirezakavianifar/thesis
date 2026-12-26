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
9. **`refine-thesis`** (`.agents/skills/refine-thesis/`): Slash-command orchestrator (`/refine-thesis <terms | sentences | images>`) for multi-file extraction (`extract_batch.py`), 4-axis audit, Living Catalog sync, and full verification.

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
- `فهرست` (never `لیست`) | `مسأله` (never `مسئله` / `مساله`) | Clear, self-explanatory section/paragraph titles naming the target mechanism, metric, or testbed (never bare `چالش‌ها`, `مسیر سریع:`, or `نکات تحلیلی پیرامون...`)
- `معادله / معادلات` strictly for equations with unknowns to solve or canonical named equations (e.g., `معادلات بلمن`); `رابطه / روابط` (never `رابطه‌ی`) for defining formulas, set-builder definitions, selection rules, and equivalences (`\equiv`); `نامساوی` for $\le, \ge, <, >$ bounds (`eq:chernoff_bound`, `eq:complexity_bound`, `eq:app_invariant3_formal`)
- `ضریب مقیاس انحراف نسبی` (never `خطای کسری` / `ضریب مقیاس کسری` / `انحراف کسری`) | `ضریب توانی` (never `عبارت توان‌دار`) | `بدون سوگیری آماری` (never `شکاف حاشیه‌ای صفر`) | Reserve `تحقق` strictly for `تحقق اهداف / آستانه‌ها` (never `تحقق می‌یابد` / `محقق می‌سازد`) | `وزن‌دهی مجدد` (never `بازوزن‌دهی`)
- `پاسخ به پرسش‌های پژوهش` (never `آزمون پرسش‌های پژوهش`; reserve `آزمون` for `آزمون‌های فرضیه آماری` / `آزمون‌های محک`) | Explicit chapter numbers (`فصل پنجم`, `فصل~\ref{chap:evaluation}`) instead of positional `فصل آینده` / `فصل بعدی` / `فصل آتی` | Concrete CS/SE terms (`روش و معماری ارائه‌شده`, `نکته پیاده‌سازی`, `ضرورت طراحی`) over `چارچوب روش‌شناختی` / `روش‌شناختی`
- Reserve `مدل‌سازی` for mathematical/formal modeling (e.g., `MDP`, channel physics, Contextual Bandit); use `نشان داده شده است` for figures/plots, `بازنمایی می‌شود` for state/action vector encodings, and `تشریح / فرمول‌بندی` for existing simulators/testbeds
- `تابع ارزش حالت` / `تابع ارزش عمل` / `مقادیر $Q$` / `تقریب‌گرهای تابع ارزش` (never `مطلوبیت عمل-حالت`, inverted `عمل-حالت`, or redundant `مقدار ارزش حالت` / `ارزیابی ارزش`)
- `هم‌زمان` with ZWNJ (never `همزمان` / `هم زمان`; use `کنترل همروندی` for Concurrency Control) | `نشان می‌دهد` (never `به تصویر می‌کشد`) | `رسیدن پارامترها به مرزهای فیزیکی خود` (never `اشباع مرزهای فیزیکی پارامترها`) | Simple CS/SE verbs (`ایجاد کردن / وارد کردن / نیاز داشتن`) over calqued `تحمیل` (`تحمیل تأخیر/ارزیابی/پیچیدگی/سربار`)
- Direct CS/SE verbs (`استفاده می‌کند / به کار می‌گیرد`, `تعریف / تولید / طراحی`, `کاهش / افزایش می‌دهد`) over literary/vague `بهره می‌برد / بهره‌گیری`, `تدوین`, and `به ... می‌رساند`; reserve `نمای کلی` for SE architecture views (`System Overview / Context`)
- `موازی‌سازی` with ZWNJ (never `موازی سازی`) | `ماتریس کاندیداها` and `موازی‌سازی / پردازش موازی برداری (\lr{SIMD})` for 2D batch evaluation (never `تانسور کاندیداها` / `تانسوری`) | Standalone noun `کاندیدا / کاندیداها` vs. adjectival `گزینه‌های کاندید` (`تعداد کاندیداها`, never `پیچیدگی کاندیداها`) | `اثر محدودکننده مرزهای فیزیکی` (never `اثر انقباضی`)
- `پردازنده‌های گرافیکی (\lr{GPU})` (never `شتاب‌دهنده‌های سنگین`) | `ابعاد حساس` & `$m$ بعد با بیشترین حساسیت` (never `ابعاد حساسیت` / `بعد حساسیت برتر`) | `ابعاد فضای عمل` (over bare `ابعاد عمل`) | `کران ثابت روش پیشنهادی` (never `کران ثابت پیشنهادی`) | Reserve `حول` for geometric neighborhoods (`حول $a_0$`); use `بر پایه` for non-geometric calques (`حول یک مخزن` / `حول موازنه`) | Keep `گزاره` (`گزاره ۱` / `گزاره ۲`) for `Proposition`
- `کاهش می‌یابد` for beneficial candidate-count/search-space reductions (reserve `افت` for negative quality/performance/Q-value drops) | `گزینه گسسته / پیکربندی گسسته` for $|\mathcal{A}|$ action counts (reserve `حالت گسسته` for state space $\mathcal{S}$) | `گزینه‌های مرزی آسیب‌پذیر` (never `لب‌مرزی`) & simpler `افزودن` over `گنجاندن` | Standardize `دروازه اعتبارسنجی حاشیه ایمنی و تنش محیطی` / `دروازه تنش محیطی` (*Margin and Stress Gate*)
- `به بازه ... محدود می‌شود` (for value clipping/clamping; never `برش داده می‌شود`) | `با فاصله کافی از مرز آستانه` / `حاشیه اطمینان بالا` (never `فاصله مطمئن از مرز`) | `مؤلفه اصلی` (over `جزء ریاضی`) | `سیستم‌های نرم‌افزاری و فیزیکی-سایبری` (over `بسترهای نرم‌افزاری و فیزیکی`) & `مبنای صوری` (over `بستر صوری`) | Exact CS/SE verbs (`محاسبه / ارزیابی / مقایسه می‌شود`, `موازنه‌ای متعادل`) over catch-all `سنجیده`, and active `ارزیابی / محاسبه / اندازه‌گیری / بررسی می‌کند` over `می‌سنجد`
- `مرزهای ایمنی / مرزهای آستانه` (never `مرزهای بحرانی`) | `معماری دوسطحی \rsdrlplus` (omit self-promotional `پیشرفته` on the proposed architecture; keep `پیشرفته` only for external Ch. 2–3 RL literature) | Canonical `قاعده تصمیم‌گیری محافظت‌شده` (Prop. 2) with `مشروط به تنش محیطی` (never `مشروط به ریسک`)
- `طراحی / سازوکار` (never `تمهید`) | `مسیر تصمیم‌گیری برخط` (never `مسیر مستقیم تصمیم‌گیری` / `مسیر تصمیم‌گیری مستقیم`) | Direct Persian verbs (`می‌انجامد / باعث ... می‌شود / ایجاد می‌کند`) over `منجر می‌شود` | `عملکرد پایدار در بلندمدت` (over ambiguous `پایداری بلندمدت` in soft-QoS contexts)
- `نصف پهنای بازه اطمینان` (never `نیم‌عرض بازه اطمینان`) | Direct error-bound phrasing (`بیشینه احتمال آنکه مقدار واقعی ... خارج از بازه اطمینان قرار گیرد`, never stacked `احتمال خطای آماری خارج شدن احتمال حقیقی`)
- `ترکیب چند قید ایمنی / ترکیب عطفی قیود` (for logical conjunction of invariants; never `تجمیع چندقیدی`) | `دستیابی به اهداف عملکردی / بهبود عملکرد` (never `پیشروی بهینه`; reserve `پیشروی` for physical UAV flight)
- `\lr{UPPAAL-SMC}` in body prose (`وارسی مدل ناهمگام با \lr{UPPAAL-SMC}`, never bare `آپال` outside glossary/first-mention footnote) | `محاسبات پس‌انتشار گرادیان` / `به‌روزرسانی گرادیان` (never `گرادیانی` / `آموزش گرادیانی`) | `تبادل تجزیه‌ناپذیر اشاره‌گر` (`به‌صورت بدون قفل` / `(بدون قفل)`, never stacked `تبادل تجزیه‌ناپذیر بدون قفل اشاره‌گر`)
- `به‌روزرسانی` with ZWNJ and without inflated `جامع` (never `به روزرسانی` / `به‌روزرسانی جامع`) | `تزریق تصادفی پاداش خوش‌بینانه` with ZWNJ in `خوش‌بینانه` (never `خوش بینانه`) and `بافر بازپخش` (never `بازپخش تجارب گذشته`)
- `خروج از این وضعیت / حل این مشکل` (never literary `برون‌رفت / برون رفت`) | `تزریق پاداش خوش‌بینانه (با احتمال برنولی $\rho$)` (never `تزریق متغیر برنولی`)
- `الگوریتم‌های پایه یادگیری تقویتی` / `یادگیری تقویتی پایه` (never `الگوریتم‌های سنتی یادگیری تقویتی`) | `جداگانه / جدا از / متمایز` (over blanket `مجزا`) | `بسیار کم / کوتاه / اندک` (never pleonastic `بسیار ناچیز`) | `حجم محاسبات یادگیری` (over calqued `مقیاس محاسبات یادگیری`) & `حدود $0.3\,\text{ms}$` (never calqued `نمونه نماینده`)
- `در مقیاس بزرگ` (for infrastructures/networks, e.g., `زیرساخت‌های ابری در مقیاس بزرگ`) vs. `نسخه بزرگ‌مقیاس \lr{DeltaIoTv2}` / `\lr{DeltaIoTv2}` (never ZWNJ-less `بزرگ مقیاس`, `مقیاس بالا`, or `مقیاس بستر` / `مقیاس‌های مختلف بستر` — use `نسخه بستر`; precede `\lr{DeltaIoT}` and versioned `DeltaIoTv*` captions with `بستر`, allowing descriptive phrases like `بستر شبکه حسگر بی‌سیم \lr{DeltaIoT}`, and avoid `محیط \lr{DeltaIoT*}` or redundant `بستر`/`محیط` before `\lr{DARTSim}`) | `تغییر شرایط محیطی (رانش مفهومی)` / `رانش مفهومی` (never `تغییر توزیع محیطی`) | `نرخ خطای مجاز بسیار پایین` (for rates; reserve `کوچک` for scalar values like `مقادیر بسیار کوچک`) | `اینترنت اشیاء` (with hamza)
- `افت عملکرد` (for *performance degradation*; never literary `زوال عملکرد`) | `قواعد ثابت / ایستا` (never mechanical `قواعد صلب`) | `شرایط پیش‌بینی‌نشده` (over stacked `سناریوهای خارج از پیش‌بینی‌های اولیه`), `محیط‌های عملیاتی پیچیده` (over `محیط‌های پیچیده واقعی`), and `مسأله‌ای صرفاً نظری ... یک نیاز عملی و فوری است` (over `چالش دانشگاهی محض` / `ضرورتی عملی ... به شمار می‌آید`)
- `برای` (simpler CS/SE standard; over bureaucratic `به منظور` / `به‌منظور`) | `پارادایم اصلی` (over calqued `پارادایم اساسی`) | `تضمین کیفیت` (standard SE; over plural calque `تضمین‌های کیفیت`) | `ترکیب` for algorithmic/component combinations (reserve `تلفیق` for `تلفیق یافته‌ها` and `تلفیق ناهمگام`)
- `هدف اصلی` (never pleonastic `هدف اصلی جامع`) | `چارچوب دوسطحی` (never stacked `چارچوب معماری [دوسطحی]`) | Match lead-in counts directly to numbered lists (avoid vague `دو مرحله تکمیلی` before a 4-item list)
- `حذف شکست‌های فاجعه‌بار` (over loan-verb `فیلتر کردن شکست‌های فاجعه‌بار`) | `شبیه‌سازی پرهزینه فیزیکی` (over calqued `شبیه‌سازی سنگین فیزیکی`) | `نسخه کامپایل‌شده` (over calqued `پشته کامپایل‌شده`)
- `چند ثانیه زمان می‌برند` (never calqued `ثانیه‌ها طول می‌کشند`) | `بافر بازپخش مأموریت` (never hybrid `سوابق بازپخش`) | `نقض` & `نقض جزئی` (never legalistic `تخطی` or medical `خفیف`) | `ضریب تنزیل` (for $\gamma$, never `نرخ تنزیل`)
- `بدون اختلال در عملکرد بلادرنگ` & `مختل‌کننده عملکرد` (never `اخلال` / `اخلال‌گر` outside `اخلال‌گر الکترونیکی` *ECM*) | `بررسی انتقادی / تحلیل انتقادی` (never literary `نقادانه`) | `تاریخچه پژوهش` & `شکاف پژوهشی اصلی` (never `پیشینه پژوهش` / `ادبیات موجود` / `شکاف پژوهشی کلیدی` / `شکاف‌های تاریخچه`) | `ارائه و اعتبارسنجی می‌کند` (never `پیشنهاد و اعتبارسنجی می‌کند`)
- `حلقه کنترلی \lr{MAPE-K}` (never `حلقه مرجع \lr{MAPE-K}`) | `روش یادگیری / روش پیشنهادی` (never loanword `متدولوژی`) | `غیرمتمرکز` (standardize over `نامتمرکز`) | `نظریه` (over loanword `تئوری`) | `برطرف کردن / رفع کردن` (over informal `حل کردن` for imbalance/issues) | `الگوریتم‌های آکتور-کریتیک برای فضاهای عمل پیوسته` (avoid redundant `آکتور-کریتیک پیوسته`) & `ارزیابی و تأیید شده است` (never `به صورت تجربی اثبات شده است`)
- `تحلیل علل شکست` (over medical metaphor `آسیب‌شناسی`) | `شرایط عدم قطعیت` (over calqued `محیط‌های عدم قطعیت`) | `خارج از این محدوده` (over positional `برخلاف محدوده فوق`) | `سه گروه اصلی` & `ماتریس مقایسه‌ای` (avoid inflated `عمده`/`جامع`) | Direct `تشریح می‌کند` (over `به دقت تشریح می‌کند` / `به ارائه تفصیلی ... می‌پردازد`) & `شناسایی شکاف‌ها` (over `استخراج شکاف‌ها`)
- `محدود کردن` (never literary `تحدید`) | `مقاله پژوهشی` & `مجله بین‌المللی` (avoid calqued `اصیل` and self-promotional `معتبر`) | `ارزیابی تجربی` (over `اعتبارسنجی تجربی چندوجهی`) | `آزمون‌های فرضیه آماری` / `آزمون‌های آماری` (over calqued `آزمون‌های معناداری آماری`; preserve `سطح معناداری آماری` for $\alpha$) | ZWNJ in `ایمنی‌بخش`, `زیرفضای`, `بین‌المللی`, `چندوجهی`
- `تهدیدات اعتبار` (never `تهدیدات اعتباری`) | `یادگیری مادام‌العمر` (never pleonastic `یادگیری مداوم مادام‌العمر` / `یادگیری پیوسته مادام‌العمر`) | `فضای عمل / فضاهای عمل` (never `فضای اقدام / فضاهای اقدام`) | `سه مسیر پژوهشی آتی` (avoid inflated `افق توسعه کلیدی`) | `شبکه‌های ناهمگن` (consistent with Ch. 6)
- `دینامیک فیزیکی` (over stacked `دینامیک فیزیکی واقعی` to avoid `واقعیت ... واقعی` echo) | `الزامات چندگانه قابلیت اعتماد` (never misplaced `الزامات قابلیت اعتماد چندگانه`) | `کاربردهای واقعی` (over calqued `دامنه‌های واقعی`) | `اعتبار خود را از دست می‌دهند` / `تصمیمات دیرهنگام و نامعتبر` (never legalistic `منقضی`) | `شرایط واقعی زمان اجرا` (over calqued `واقعیت‌های جاری`) | Joined `میکروسرویس` & `غیرخودوفق` and ZWNJ `بی‌سیم` & `شبیه‌ساز`
- `صف‌ها` / `وزن‌ها` (never Arabic broken plurals `صفوف` / `اوزان`) | `ذی‌نفعان` with ZWNJ (never `ذینفعان`) | `روش` (never calqued `روش‌شناسی`) | `گفته می‌شود` / `رخ می‌دهد` / `شکست می‌خورند` (over literary `اطلاق می‌شود` / `پدیدار می‌شود` / `دچار شکست می‌شوند`)
- `باید / باعث می‌شود` (over literary `ناگزیر / ناگزیرند`) | `ناشی می‌شود / ایجاد می‌شود` (over `سرچشمه می‌گیرد`) | `شبیه‌سازی مونت‌کارلو` (over stacked `شبیه‌سازی‌های آماری مونت‌کارلو`) | `مدل‌های احتمالی تصمیم‌گیری متوالی` (over `تصمیم‌گیری ترتیبی`) & `مشاهده‌پذیری جزئی` (over `مشاهده‌پذیری ناقص`)
- `روش‌های کاوش رایج` / `کاوش تصادفی رایج` (never `کاوشگری سنتی`) | `تثبیت` (never pleonastic `تثبیت و انجماد`) | `به صورت صوری` (never pleonastic `به بیان صوری ریاضی`) | `بافر بازپخش تجربیات` (never `لایه بازپخش تجربیات`) | `احتمال انتقال حالت` / `تابع احتمال انتقال حالت` (over `پویایی احتمالی انتقال حالت`)
- `حالت دریافت` (for `rx` state, consistent with `ارسال، دریافت و گوش‌دادن فعال`; never `حالت گیرندگی`) | `گوش‌دادن [فعال]` (with ZWNJ; never literary `استماع`)
- `شبیه‌ساز غیرمرجع` (over calqued `محیط شبیه‌سازی دلخواه`), `شبیه‌ساز \lr{DARTSim}` / `شبیه‌سازی پرواز ۶ درجه آزادی` (over wordy `محیط شبیه‌سازی مأموریت`), `در یک محیط متخاصم` (never literary `در دل`), and `استقلال از دامنه در ...` (never `استقلال راهکارهای پیشنهادی از دامنه` or *Ezafe* on `دامنه`)
- `فضای عمل گسسته ۶۰گانه` (never `فضای عمل ترکیبی` for discrete DARTSim configurations), direct `شکل \ref{...}` / `عوامل اثرگذار بر ...` (avoid `نمودار مفهومی`), `الگوی پارامتری الزامات` (avoid 3-*Ezafe* `الگوی پارامتری تعریف الزامات`), and `به دست می‌آیند / استخراج می‌شوند` (never calqued `مشتق می‌شوند` outside calculus)
- `سطوح دشواری سناریوها` (over *Ezafe*-heavy `طیف دشواری سناریوها`), `بازپخش می‌شوند` (never pleonastic `به صورت بازپخش ... بازآفرینی می‌شوند`), `ناپایداری ارتباطات بین‌فرآیندی` (over 5-noun *Ezafe* `محدودیت‌های پایداری ارتباطات بین‌فرآیندی` and hamza-less `فرایندی`), and omit vague `محسوس` / `به‌طور محسوسی` (`همگرایی سریع‌تر یادگیری`, `کاهش می‌دهد`)
- `مدل‌ها و روش‌های ریاضی` (over calqued `ابزارهای ریاضی` for MDP/POMDP + search), and omit redundant `گسسته` next to explicit integer counts/sets (`۸ اقدام`, `۶۰ پیکربندی`, `۴۰۹۶ گزینه`, `۱۵ سطح سرعت`, `۳ سطح توان`, `شاخص سطح توان $\{0, \ldots, 15\}$`, `یک گام`) — reserving `گسسته` for scope definitions and contrasts with `پیوسته`
- Omit redundant `(چندمُد)` after `دارای قله‌های محلی متعدد` (never `چندمد`/`چندمُد`); use `ایجاد توازن میان کاوش و بهره‌برداری` (never `ترکیب بهینه‌ی کاوش و بهره‌برداری`), `در یک سیاست ... ثابت باقی می‌ماند` (never calqued `منجمد شده`), and `نوسانات تداخل رادیویی` in wireless/IoT contexts (over `تغییرات تداخل محیطی`)
- `سطح تداخل بی‌سیم` & `تداخل رادیویی متغیر` (over `شدت تداخل بی‌سیم` / `تداخلات متغیر`), `موازنه‌ای دشوار میان ... و ...` / `حفظ پایداری` (never `دچار موازنه‌ای ... ناپایدار` or `از اهداف پایداری منحرف شود`), `پژوهش بنیادین / پژوهش اولیه` (never literary `پیشگامانه`), and `انطباق پویای سیستم‌های نرم‌افزاری` (over `انطباق پویای نرم‌افزارها`)
- `کارایی نمونه` (without scare quotes; *Sample Efficiency*), and restrict `برخط` to genuine online-vs-offline/background contrasts (never `برخطی`, `فیلتر ایمنی [صوری] برخط`, `کارکرد برخط`, `تأخیر برخط`, `سرعت همگرایی برخط`, or `اعتبارسنجی برخط \lr{UPPAAL-SMC}` for asynchronous post-execution verification)
- `اعتبارسنجی صوری در زمان اجرا` (never unprepositioned `اعتبارسنجی صوری زمان اجرا`), `کران‌های زمانی` (never `کران‌های زمان اجرا`), `اندازه‌گیری‌های تأخیر` (never `اندازه‌گیری‌های زمان اجرا`), and avoid repeating `زمان اجرا` in the same sentence or after `فرمان‌های بازپیکربندی`
- `ساده‌سازی بیش از حد` (never calqued `ساده‌سازی‌های مصنوعی`), `توابع مانع کنترلی هرزمانی (\lr{CBF})` (preserve `هرزمانی` for *Anytime*; never `هم‌زمانی`), and singular `گواهی ایمنی در زمان اجرا` / `تضمین ریاضی ایمنی` (avoid stacked plural `گواهی‌های ایمنی` / `تضمین‌های تحلیلی ایمنی`)
- Keep `اعتبار سازه` (*Construct Validity*) and clarify that it verifies whether evaluation metrics match the intended concepts (noting the `DARTSim`-vs-hardware boundary); restrict `۶ درجه آزادی` (*6-DOF*) to the glossary and first technical `DARTSim` setup footnote (clarifying 3 translational + 3 rotational axes, distinct from action-space dimension), using `دینامیک پرواز` / `شبیه‌ساز \lr{DARTSim}` everywhere else
- `جمع‌آوری داده پیش از استقرار` / `جمع‌آوری داده‌های پیشین` for pre-deployment dataset collection (never `تجمیع پیشین داده(‌)ها` or Arabic `تجميع`); preserve `تجمیع` strictly for mathematical/vector aggregation (Ch. 4, Ch. 5, Appendices)
- `نتایج اعمال بین‌دامنه‌ای` (never `یافته‌های انتقال بین‌دامنه‌ای`) and `اقدام پایه تولیدشده در مرحله ۱ ($a_0$)` (over stacked `اقدام پایه مرحله ۱`)
- `مقایسه زوجی نرخ بقا` (never stacked `آزمون‌های مقایسه زوجی بقای فیزیکی`), `پارامتر قابل تنظیم` (never incomplete `پارامتر تنظیم`), `بقای پرواز` in simulated `DARTSim` flights (never `بقای پرواز فیزیکی`), and `نسخه بدون کامپایل (پایتون)` / `پایتون بدون کامپایل` (never ambiguous `نسخه پایتون`)
- `حفظ سازگاری با قیود` (never double-negative `عدم تضعیف سازگاری`, non-standard `یکنوایی قیدی`, or `عدم تضعیف صوری`; keep standalone `یکنوایی` for mathematical monotonicity), `ضریب رفع تساوی حاشیه` / `ضریب رفع تساوی` (never literary `گره‌گشایی تساوی [حاشیه]` or bare `گره‌گشایی`), and ZWNJ `پالایش‌شده` in `تصمیمات پایه و پالایش‌شده` (keeping `تصمیم` consistent within the clause)
- Reserve `اثبات` / `اثبات‌شده` strictly for genuine mathematical proofs (MMKP reduction, PBRS, Propositions 1 & 2); use `تأیید تجربی` / `نشان می‌دهد` / `کران پایین/بالای تحلیلی` for empirical findings and parameterized bounds (never pleonastic `تضمین اثبات‌شده` or banned `اثبات صوری`)
- Standardize ZWNJ `هم‌خوانی` / `ناهم‌خوان` / `ناهم‌خوانی` (keeping `سازگار/ناسازگار` strictly for constraint satisfaction); use `حذف بازه میانی محور عمودی` instead of opaque `محور شکسته` / `برش در محور عمودی`; avoid gratuitous aerospace jargon in CS/SE prose (`سروو`, `جفت‌شدگی‌های آیرودینامیکی`, `Aerodynamic Stall` for overspeed, `بازه ایمن آیرودینامیکی`, `پسار آیرودینامیکی`, `شهپر و سکان`), and distinguish `واحد درصد` (*percentage points*) from relative `%` drops
- Standardize the flight corridor constraint triad as **`آسان ($v_1$) / متوسط ($v_2$) / سخت ($v_3$)`** (never `سطح ملایم` or `سطح/شرایط سخت‌گیرانه` for $v_3$); name the spiked quantity (`جهش سرعت`, never bare `جهش شدید`); use `روش‌های رقیب و مرجع‌های کنترلی` (never calqued `روش‌های رقیب بیرونی` or echoing plural `مبناهای مقایسه`, keeping singular `مبنای مقایسه`)
- Spell `بارگذاری` with `ذ` (never `بارگزاری`); replace heavy `پرسش‌های احتمالاتی زمان‌مقید` with `فرمول‌های \lr{MITL}`; prefer simple verbs (`قرار داده شوند`, `تغییر می‌دهند`, `انتخاب می‌شوند`, `در نظر گرفته می‌شود`) over filler `تنظیم`; omit redundant `واقعی` after `فیزیکی` (`دینامیک فیزیکی سیستم`, `حاشیه/متناظر فیزیکی`) and on simulated replay logs/learning curves (reserve `واقعی` for ground-truth $M_k^*$, $p_j$, $\mathcal{J}^*$, real hardware vs. simulator, and `کاربردهای واقعی` / `دنیای واقعی`)
- Replace imprecise `بازآرایی بلادرنگ` (in soft-QoS `DeltaIoT`) with `تصمیم‌گیری` / `بازپیکربندی`, stacked `پاداش ترکیبی ضربی` with `پاداش ترکیبی`, misleading `قیود پنهان` (for explicit `UPPAAL-SMC` constraints) with `قیود کیفی`, and vague `گام‌های لازم` with `گام‌های آموزشی تا آستانه`; avoid redundant `سیگنال` before `پاداش`/`بازخورد` and prefer `درخواست انجام تطبیق` over `سیگنال ضرورت انجام تطبیق`
- Use `متعارض` (*conflicting*, allowing Pareto trade-offs) uniformly instead of `متضاد` (*contradictory*) for competing goals/requirements/constraints, and drop overstated `کامل` in `استقلال کامل از دانش دامنه` (`استقلال از دانش دامنه`)
- Write hyperparameter names in their original English form wrapped in `\lr{...}` (e.g., `\lr{Learning Rate}`, `\lr{Discount Factor}`, `\lr{Batch Size}`, `\lr{Replay Buffer Capacity}`, `\lr{Target Sync Interval}`) in hyperparameter tables and calibration sections (`tab:hyperparameter_catalog_thesis`, `tab:pattern_hyperparameters`, `tab:app_full_hyperparams`, `\ref{subsec:param_calibration}`), rather than translating them to Persian
- Enforce strict 3-way separation: **`بستر`** strictly for experimental testbeds (`\lr{DeltaIoT}`, `\lr{DARTSim}`), **`محیط`** strictly for physical/operational/RL/container environments (never `محیط‌های خودوفق/بلادرنگ`, `محیط‌های بهینه‌سازی چندهدفه`, `محیط بازپخش غیربرخط`, or `محیط فیزیکی-سایبری \lr{DARTSim}`), and **`فضا`** strictly for mathematical/state/action/adaptation/3D flight spaces (never `در فضای \lr{DeltaIoTv1}`, `فضاهای آستانه‌محور`, bare `فضای تصمیم`, `تمامی فضا`, or `فضاهای حالت و اقدام`)
- Prefer CS/SE-standard **`ارزیابی`** over `سنجش` for scalability, efficiency, stability, ablation contribution, constraint preservation, and `معیارهای ارزیابی عملکرد` (merging duplicate `ارزیابی` in the same clause), and use **`اندازه‌گیری`** for scalar intensity or latency metrics (`اندازه‌گیری شدت تلاطم`, `تأخیر ... اندازه‌گیری شد`)
- Use **`حالت برعکس / وضعیت برعکس`** for logical or outcome reversals (never bare `عکس`, which reads as *photograph/image* in Persian); standardize **`در حالی که`** (without ZWNJ; never `در حالی‌که`) strictly for true simultaneous/parallel contrast, prefer simpler **`؛ اما`** for adversative contrast, and never open a `\footnote{...}` with `در حالی که`
- **`حافظه اصلی`** (for physical system RAM, e.g., `$64$ گیگابایت حافظه اصلی \lr{DDR4}`) and **`حافظه پویا`** (for *Dynamic Heap Allocation*, e.g., `1.7 KB` / `7.12 MB`); never redundant colloquial `حافظه رم`
- **`خروجی حسگر(ها) / داده‌های حسگر`** (never archaic `قرائت حسگر(ها)`); **`تغییرات محیطی / تغییرات خروجی حسگر`** (never `تغییرپذیری` outside software product lines); **`سلول پیشِ‌رو`** (never misleading `سلول حسگر` for spatial/path lookahead grid cells); **`پیوندهای بی‌سیم / پیوند $e$`** (omit redundant `ارتباطی`); disambiguate bare `بدون هدایت` as **`بدون هدایت مشخصه‌های صوری`** when referring to missing formal-spec guidance

---

## 5. Architectural Scopes & Chapter Negative Boundaries

Each chapter has an immutable scientific scope (details in [chapter_boundaries.md](.agents/skills/thesis-chapter-architect/references/chapter_boundaries.md)):
- **فصل ۱**: Research Contract, Trilemma, Sub-problems 1--3, \lr{RQ1}--\lr{RQ6}, 6 Innovations, Alignment Matrix. ❌ NO code, proofs, empirical tables, or physical kinematics.
- **فصل ۲**: Mathematical Foundations (MDP, DRL, SMC), Ground Truth Testbeds (DeltaIoT, DARTSim). ❌ NO proposed algorithms (`RS-DRL`, `\rsdrlplus`), NO empirical results, NO literature critiques.
- **فصل ۳**: 5-Dimensional Critical Taxonomy, per-approach summary tables, Synthesis Matrix (Table 3.1), Tripartite Gap. ❌ NO textbook summaries, NO proposed methods/mechanics (`RS-DRL`, `\rsdrlplus`, `SG-OS`, `CA-EPV`, `r_smc`, Ch. 4–5 refs), NO thesis experimental data.
- **فصل ۴**: **100% DOMAIN-AGNOSTIC**. `RS-DRL`, `\rsdrlplus`, `\sgos`, `\caepv` (`\pgalr`), Propositions 1 & 2. ❌ NO testbed-specific numbers in definitions, NO inlined code function names, NO empirical tables.
- **فصل ۵**: DeltaIoT & DARTSim benchmarks, 2,000 flights, ablations, Wilcoxon/Cohen's $d$. ❌ NO mathematical re-derivations, NO unsupported assertions.
- **فصل ۶**: Mechanistic theorization, Pareto trade-offs, SE guidelines, 4-D validity threats, 3 future horizons. ❌ NO new empirical figures/tables, NO algorithm re-derivations.
- **پیوست‌ها**: A: UML Workflows; B: Algorithm Listings; C: Extended Logs; D: Reproducibility Package.

---

## 6. LaTeX, XePersian & BiDi Typography Guidelines

1. **BiDi Math Mode**: Typeset decimals, fractions, thousands commas, decibels, units, and **all hyperparameter and experimental result numbers** (counts, percentages, percentiles, seeds, space sizes, deadlines) in math mode so they render as English digits under XePersian: `$70.5\%$`, `$137/200$`, `$2{,}000$`, `$4{,}096$`, `$0.485\,\text{ms}$`, `$-40\,\text{dB}$`, `صدک $95$`. Keep dates (`بهمن ۱۴۰۵`), historical years, and structural ordinals (`فصل ۴`, `مرحله ۱`, `گزاره ۲`) in Persian.
2. **Heading Safety**: Wrap math/Latin macros in `\texorpdfstring{$...$}{...}` inside headings.
3. **Cross-References**: Keep bare (`شکل~\ref{fig:...}`, `جدول~\ref{tab:...}`, `بخش~\ref{sec:...}`, `فصل~\ref{...}`)—never wrap in `\lr{...}`. Always cite equation/relation/inequality, section, and chapter numbers explicitly via `\ref{...}` (never positional phrases such as `رابطه زیر`, `رابطه بالا`, `معادلات فوق`, `نامساوی زیر`, `به صورت زیر` before equations, or `بخش بعدی/قبلی/پیشین/پایانی` and `فصل‌های بعدی/پیشین`).
4. **Footnotes**: Use `\LTRfootnote{...}` on **first mention globally**; never inside headings, captions, or tables. Enforce strict `1..N` order in `commands.tex`: Persian one per line (`\setRTL`, no mid-word English hyphenation), *consecutive* `\LTRfootnote`s merged with ASCII `, ` (`\char44` under `\resetlatinfont`); never force Persian above English or pack all footnotes into one paragraph.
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
