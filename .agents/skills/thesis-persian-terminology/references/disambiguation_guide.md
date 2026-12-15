# Persian Academic Terminology Disambiguation & Arbitration Guide

This guide establishes the epistemological criteria for evaluating polysemous, domain-sensitive, or controversial terminology in the doctoral dissertation.

---

## 1. Disambiguation Protocol: «سنتز» vs. Equivalents

The term **سنتز** (*Synthesis*) possesses multiple distinct technical meanings across computer software engineering, formal verification, machine learning, and general academic exposition. It MUST NOT be arbitrarily replaced with a single catch-all word.

### Categorization & Mandatory Usage Rules

| Context & Academic Construct | English Equivalent | Mandatory Persian Term | Strictly Prohibited / Avoided | Technical Justification |
| :--- | :--- | :--- | :--- | :--- |
| **Formal Synthesis / Controller / Policy Synthesis** | *Controller Synthesis*, *Policy Synthesis*, *Reactive Synthesis*, *Program Synthesis* | **`سنتز کنترل‌کننده`** / **`سنتز خط‌مشی / سیاست`** / **`سنتز صوری`** | ❌ `تولید کنترل‌کننده`, `ترکیب خط‌مشی`, `یکپارچه‌سازی صوری` | In formal methods, control theory, and automated software engineering, *Synthesis* specifically refers to the constructive algorithm generating an artifact that formally satisfies a temporal logic / quantitative specification ($\mathcal{M} \models \phi$). |
| **Architectural Pattern Name** | *Specification-Guided Offline Synthesis* (\sgos) | **`الگوی سنتز غیربرخط سیاست با هدایت مشخصه‌ها (\sgos)`** | ❌ Altering the canonical pattern name | Formal design pattern introduced as core Innovation 2 in the dissertation. |
| **Literature / Findings Synthesis** | *Research Synthesis*, *Evidence Synthesis*, *Synthesis Matrix* | **`جمع‌بندی پیشینه پژوهش`** / **`جدول مقایسه‌ای و ارزیابی جامع پیشینه پژوهش`** / **`تلفیق یافته‌ها`** | ❌ `سنتز ادبیات` (unqualified), `ماتریس ارزیابی و تلفیق پیشینه پژوهش` | In Chapter 3 headings, prefer transparent **`جمع‌بندی پیشینه پژوهش`** and **`جدول مقایسه‌ای و ارزیابی جامع پیشینه پژوهش`** over dense nominal stacks; use **`تلفیق یافته‌ها`** in Chapter 6 where cross-RQ synthesis is intended. |
| **Component / Service Composition** | *Service Composition*, *Component Composition* | **`ترکیب مؤلفه‌ها`** / **`ترکیب‌بندی معماری`** | ❌ `سنتز مؤلفه‌ها` | Putting pre-existing components together is *Composition* (`ترکیب / ترکیب‌بندی`), not *Synthesis*. |
| **Data / Information Fusion** | *Data Fusion*, *Sensor Fusion*, *Feature Synthesis* | **`تلفیق داده‌ها / تجمیع اطلاعات`** | ❌ `سنتز داده` | Combining multi-source sensory traces is *Fusion / Aggregation* (`تلفیق / تجمیع`), not *Synthesis*. |
| **System Integration** | *System Integration* | **`یکپارچه‌سازی سیستم`** | ❌ `سنتز سیستم` | Unifying disparate subsystems into an operational whole is *Integration* (`یکپارچه‌سازی`). |

---

## 2. Protocol for Other Nuanced Term Pairs

### 2.1 «استنتاج» vs «استنباط» vs «قیاس»
- **`استنتاج`** (*Inference / Deduction*): Direct algorithmic computation, forward pass, or rule deduction (e.g., `زمان استنتاج شبکه عمیق` $\rightarrow 0.485\,\text{ms}$, `موتور استنتاج صوری`).
- **`استنباط`** (*Abduction / Statistical Inference*): Probabilistic estimation from sample data (`استنباط آماری`).
- **`قیاس`** (*Analogy*): Comparing analogous systems.

### 2.2 «ترکیب» vs «ترکیب‌بندی» vs «تلفیق» vs «ادغام / تجمیع / تعبیه»
- **`ترکیب`** (*Combination*): Combining mathematical terms, weights, or objectives ($\alpha \cdot r_{\text{ext}} + \beta \cdot r_{\text{int}}$).
- **`ترکیب‌بندی`** (*Composition / Choreography*): Structural arrangement of microservices, patterns, or architectural layers.
- **`تلفیق`** (*Integration / Fusion*): Harmonious fusion of distinct paradigms or learning mechanisms (e.g., `تلفیق روش‌های صوری و یادگیری تقویتی`, `تلفیق شکل‌دهی پاداش با بازپخش تجربه`, `تلفیق حلقه‌های کنترلی خودمختار با روش‌های تصمیم‌گیری هوشمند`).
- **`ادغام` vs `تجمیع` vs `تعبیه`** (*Merging* vs *Aggregation* vs *Embedding*): Reserve `ادغام` for literal merging of records or table rows (`ادغام ردیف یکسان`); use `تجمیع` for packing heterogeneous sensory/control variables into a state vector ($s_t$); use `تعبیه` for placing an asynchronous thread or verification unit within a feedback loop.

### 2.3 «روش» vs «رویکرد» vs «معماری» vs «چارچوب» vs «الگو»
These five levels are **strictly non-interchangeable** across the dissertation:
- **`رویکرد`** (*Approach / Paradigm / Strategy Family*): Broad conceptual paradigms, research orientations, or taxonomy families grouping multiple concrete algorithms (e.g., `رویکرد سیستم‌های خودوفق`, `رویکردهای مبتنی بر یادگیری ماشین نظارت‌شده`, `رویکردهای مبتنی بر جستجوی برخط`, `رویکردهای پایه یادگیری تقویتی`, `رویکردهای ترکیبی متوالی`, `دو رویکرد اصلی مدل‌سازی`, `رویکرد ارزیابی و معیارهای تجربی`), plus the mandated safety-shielding paradigm **`رویکرد فیلتر ایمنی زمان اجرا`** (*Runtime Safety Shielding*).
- **`روش`** (*Method / Concrete Algorithm*): Specific, operationalized algorithms, named techniques, or concrete benchmarked competitors/baselines (e.g., `روش \lr{RS-DRL}`, `روش‌های \mursdrl و \cmrsdrl`, `روش پایه \lr{$\epsilon$-greedy DQN}`, `روش‌های \lr{HER} و \lr{Soft HER}`, `روش \lr{PBRS}`, `روش \lr{DLASER+}`, `روش \lr{ML4EAS}`, `روش \lr{XDA-II}`, `روش جستجوی جامع`, `روش هولم-بونفرونی`). Never call named algorithms (`RS-DRL`, `MU-RS-DRL`, `CM-RS-DRL`, `Soft HER`, `$\epsilon$-greedy DQN`) `رویکرد`, and never attach `پایه‌ای`, `پایه`, `Foundational`, or `سطح نخست/اول` qualifiers to `RS-DRL`.
- **`معماری`** (*Architecture*): Structural software/system designs, reference architectures, and internal concurrency/planner topologies: **`معماری دوسطحی \rsdrlplus`** (never `روش \rsdrlplus` or `رویکرد \rsdrlplus`), `معماری تفکیک زمانی`, `معماری سه‌لایه‌ای کرامر و مگی`, `معماری داخلی برنامه‌ریز`, `معماری چندریسمانی`, `معماری همروندی بدون قفل`, and `معماری شبکه` (MLP). Never apply `معماری` to standalone `RS-DRL`, design patterns (`\sgos`), or RL algorithms (`DQN`, `SAC`).
- **`چارچوب`** (*Framework*): Strictly reserved for three well-defined scopes: (1) the overarching two-tier dissertation construct **`چارچوب معماری دوسطحی`** (encompassing both `روش \lr{RS-DRL}` and `معماری \rsdrlplus`), (2) theoretical/mathematical/evaluation frameworks (`چارچوب فرآیندهای تصمیم‌گیری مارکوف`, `چارچوب ارزیابی پنج‌بعدی`, `چارچوب مقادیر شاپلی`), and (3) external named software/verification frameworks (`چارچوب \lr{ActivFORMS}`, `چارچوب \lr{Stable-Baselines3}`, `چارچوب \lr{TUNE-II}`, `چارچوب \lr{SASS}`, `چارچوب \lr{FEMOSAA}`, `چارچوب \lr{RLMC}`, `چارچوب \lr{ML4EAS}` when introducing the framework in Ch. 3 vs `روش \lr{ML4EAS}` in Ch. 5 benchmarks). Never use `چارچوب` as a preposition (`در چارچوب بودجه زمانی` $\rightarrow$ `در سقف بودجه زمانی`).
- **`الگو`** (*Design/Architectural Pattern*): Specifically reserved for **`الگوهای معماری \sgos و \caepv`**, `الگوی تفکیک زمانی وظایف`, and `الگوی همسایگی`. For collective benchmark/overview references spanning both `روش \lr{RS-DRL}` and `معماری \rsdrlplus` (or all 12 compared rows in Ch. 5), use **`راهکار دوسطحی` / `راهکار(های) تصمیم‌گیری`**.

### 2.4 «تبادل» vs «جابه‌جایی» vs «انتقال / گذار / موازنه»
- **`تبادل`** (*Exchange / Atomic Swap*): Reserved for two-way data exchange interfaces (`رابط‌های تبادل داده`) and lock-free pointer swapping (`تبادل تجزیه‌ناپذیر اشاره‌گر` / `تبادل تجزیه‌ناپذیر اشاره‌گر وزن‌ها`). Never confuse pointer exchange with weight copying (`انتقال وزن‌ها`) or coordinate moves (`جابه‌جایی`).
- **`جابه‌جایی`** (*Coordinate Move / Displacement*): Reserved for discrete $\pm 1$ steps along coordinate axes in the local search neighborhood (`جابه‌جایی ۱-گامی`, `جابه‌جایی‌های محلی`). Do not rotate interchangeably with `انحراف` (reserved for constraint/estimation deviations) or `حرکت`, and never use `جابه‌جایی` for statistical *Distribution Shift* (`تغییرات توزیع داده‌ها`).
- **`انتقال` vs `گذار`** (*Transfer / Transmission / Markov Probability* vs *RL Experience Tuple*): Use `گذار` exclusively for RL experience tuples $(s, a, r, s')$ stored in replay buffers; reserve `انتقال` for Markov transition probability (`تابع احتمال انتقال حالت`), packet transmission (`انتقال پیام`), periodic target-network copying (`انتقال به شبکه هدف`), and cross-domain transfer (`انتقال بین‌دامنه‌ای`).
- **`موازنه` vs `مصالحه`** (*Trade-off*): Standardize 100% on **`موازنه`** (`موازنه‌های مهندسی`, `منحنی موازنه پارتو`, `تحلیل موازنه`), eliminating `مصالحه` across all chapters.

### 2.5 «خودوفق» vs «خودوفقی» vs «انطباق» vs «تطبیق» vs «وفقی»
These five morphological forms are **strictly non-interchangeable** across the dissertation:
- **`خودوفق`** (*Self-Adaptive* — compound adjective): Modifies systems, controllers, and architectures (`سیستم‌های خودوفق`, `کنترل‌کننده خودوفق`, `معماری تصمیم‌گیری خودوفق`). Never use `خودتطبیق‌پذیر`, `خودسازگار`, or `سیستم‌های خودوفقی`.
- **`خودوفقی`** (*Self-Adaptation* — abstract noun): Refers exclusively to the overarching paradigm, discipline, or architectural capability (`پارادایم خودوفقی`, `حوزه خودوفقی`, `قابلیت خودوفقی`, `زیربنای نظری خودوفقی`). Never use `خودتطبیقی`, `خودسازگاری`, `خودوفق‌سازی`, or `خودوفقی` as a modifier for strategies/goals (`راهبردهای انطباق`, `اهداف وفقی`).
- **`انطباق`** (*Adaptation* [structural/process] **and** *Conformance* [verification] — verbal noun):
  1. *Structural/Architectural Adaptation*: Used for fixed architectural nouns, processes, and decisions (`چرخه انطباق`, `فرآیند انطباق`, `حلقه انطباق`, `طرح انطباق`, `سیاست انطباق`, `فرمان انطباق`, `مسئله انطباق`, `گام انطباق`, `تصمیمات انطباق`, `انطباق پیش‌نگرانه`, `انطباق چندهدفه`).
  2. *Conformance / Specification Satisfaction*: Used for formal specification or surrogate-model compliance (`انطباق با مشخصه‌ها`, `انطباق با اهداف کیفیت خدمات`, `انطباق با مدل‌های جانشین`, `نرخ انطباق`, `آستانه انطباق`, `بردار انطباق`).
  Never use `فضای انطباق` (use `فضای وفقی`), `ضرورت انطباق` (use `ضرورت انجام تطبیق`), `عدم انطباق` for *Unadapted* (use `عدم/بدون انجام تطبیق`), or `انطباقی`.
- **`تطبیق` / `انجام تطبیق`** (*Adapting to* / *Executing Adaptation* / *Comparative Matching*):
  1. *Dynamic Adapting*: Active adapting *to* changes or drift (`تطبیق با تغییرات`, `تطبیق با رانش مفهومی`, `تطبیق با شرایط جدید`, `خود را با محیط تطبیق دهند`).
  2. *Execution / Triggering / Baseline Absence*: `انجام تطبیق`, `ضرورت انجام تطبیق`, `عدم/بدون انجام تطبیق` (*Unadapted*), `زمان انجام تطبیق`, `مراحل انجام تطبیق`, `ناکامی در انجام تطبیق`, `نوبت انجام تطبیق`.
  3. *Comparative Matching*: `تحلیل تطبیقی`, `آزمون‌های محک تطبیقی`, `تطبیق دادن وضعیت با اهداف`.
  Never use `مدیریت تطابق`, `تطبیق پویا`, `فرآیند انجام تطبیق`, or `تحلیل انطباقی`.

### 2.6 «واحد» vs «مؤلفه» vs «بخش / عنصر»
These structural granularity terms are **strictly non-interchangeable** across the dissertation:
- **`واحد`** (*Unit / Functional Subsystem*): Reserved for functional/runtime subsystems and `MAPE-K` control blocks (`واحد پایش`, `واحد تحلیل`, `واحد برنامه‌ریزی`, `واحد اجرا`, `واحد یادگیری`, `واحد اعتبارسنجی صوری`, `واحد استنتاج شبکه عصبی عمیق / DQN`, `واحدهای کنترل‌کننده`), plus numeric singularity/measurement (`یک اقدام واحد`, `واحد درصد`). Note: In Ch. 2 (`\lr{Monitor/Analyze/Plan/Execute/Knowledge Component}`), standard Kephart & Chess English footnotes are retained while Persian prose strictly uses `واحد`.
- **`مؤلفه`** (*Component / Vector Dimension*): Strictly written with hamza (`مؤلفه`, never `مولفه`) and reserved exclusively for (1) mathematical vector/tuple dimensions (`مؤلفه‌های بردار حالت $s_t$`, `مؤلفه‌های پیکربندی $cf$ و مشاهداتی $of$`, `مؤلفه گسسته $j$-ام از بردار عمل $a$`), and (2) formal CBSE software components in Kramer & Magee's *Component Control Layer* (`لایه کنترل مؤلفه‌ها`, `مؤلفه‌های نرم‌افزاری`). Never use `مؤلفه` for `MAPE-K` blocks (`واحد`) or as a generic placeholder noun.
- **`بخش` / `عنصر`** (*Section / Part* vs *Architectural Element*): Reserve `بخش` for document sections (`بخش اول`) and non-architectural portions; use `عنصر معماری` / `اجزای معماری` for architectural elements (e.g., *Ablation Study*, pattern contract tables).
- **`وفقی`** (*Adaptive* — relative adjective): Modifies decision spaces, options, actions, goals, agents, and algorithms (`فضای وفقی`, `گزینه وفقی`, `اقدامات وفقی`, `اهداف وفقی`, `عامل وفقی`, `الگوریتم وفقی`). Never substitute `انطباقی` or `تطبیق‌پذیر`.

### 2.7 «معادله» vs «رابطه» vs «نامساوی» vs «فرمول»
These four mathematical expression terms are **strictly non-interchangeable** across the dissertation:
- **`معادله` / `معادلات`** (*Equation* / *System of Equations*): Strictly reserved for (1) equalities (`=`) containing unknown(s) to be solved (`معادله اول`, `معادله دوم`, `دستگاه معادلات خطی` in Ch. 2), and (2) canonical named mathematical equations (`معادله معروف بلمن`, `معادله بهینگی بلمن`, `معادلات بلمن`). Never apply `معادله` to inequalities, defining metric/reward formulas, set-builder definitions, piecewise selection rules, or limit equivalences.
- **`رابطه` / `روابط`** (*Mathematical Relation / Defining Formula / Rule* — never archaic `رابطه‌ی`): Standard umbrella for closed-form metric/loss/reward definitions (`eq:rsdrl_mult_reward`, `eq:dqn_loss_rsdrlplus`, `eq:recoverability_margin`, `eq:utility_incentive`, `eq:norm_conf_buffer`, `eq:shap_projection`, `eq:margin_gate`, `رابطه پولییاک`), set-builder definitions (`eq:xai_neighborhood`), temporal/statistical specifications (`eq:pctl_query`, `eq:smc_acceptance_rule`, `eq:r_smc_conjunction`), piecewise selection rules (`eq:alr_selection`), and limit equivalences (`eq:subsumption_limit`).
- **`نامساوی`** (*Inequality*): Strictly used for mathematical inequalities ($\le, \ge, <, >$), including `eq:chernoff_bound`, `eq:complexity_bound`, `eq:app_invariant3_formal`, and strict analytical bounds (`نامساوی اکید`).
- **`فرمول`** (*Explicit Closed-Form Formula / Symbolic Expression*): Reserved for explicit closed-form transition/reward functions (`فرمول صریح تابع انتقال`), tabular update expressions (`فرمول به‌روزرسانی`), model-checking formula solving (`فرمول‌های پیچیده`), and named statistical formulas (`فرمول دوجمله‌ای دقیق`).

---

## 3. Automated Arbitration Workflow with Academic MCPs

When evaluating an unstandardized or disputed term:
1. **Local Context Extraction**: Run `extract_term_context.py` to extract all occurrences with surrounding lines.
2. **Academic Verification via MCP**:
   - Query `semantic_scholar_search_papers` using `s2-mcp-server` to inspect title/abstract usage in top-tier venues (ACM TOSEM, IEEE TSE, ICSE, CAV).
   - Query `arxiv-mcp-server` for current preprint conventions in `cs.SE` and `cs.AI`.
3. **Structured Reporting**: Produce the 5-column table (`Occurrence`, `Current Term`, `Context & Intended Meaning`, `Academic Evaluation`, `Recommended Alternative`).
4. **Codification**: Add the approved resolution to this guide and update `AGENTS.md`.
