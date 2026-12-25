# Core Architecture & System Invariants Glossary

| Concept | Mandatory Persian Term | Strictly Banned / Avoided | Specific Rule & Rationale |
| :--- | :--- | :--- | :--- |
| **System** | **`سیستم`** | ❌ `سامانه` | 100% purged across the thesis. |
| **Real-Time** | **`بلادرنگ`** | ❌ `زمان واقعی`, `زمان‌حقیقی`, `بی‌درنگ` | Never stack `برخط بلادرنگ` or apply to Soft-QoS DeltaIoT. |
| **Self-Adaptive** | **`سیستم‌های خودوفق` / `خودوفقی`** | ❌ `خودتطبیق‌پذیر`, `خودتطبیقی`, `خودسازگار` | `انطباق` for structural nouns (`چرخه انطباق`), `وفقی` for spaces/options. |
| **Tier-1 Method** | **`روش \lr{RS-DRL}`** | ❌ `چارچوب/پایه‌ای RS-DRL` | Never attach `Foundational` or `سطح نخست`. |
| **Two-Tier Arch** | **`معماری دوسطحی \rsdrlplus`** | ❌ `تعمیم‌یافته` (repetitive) | Patterns: `الگوهای \sgos و \caepv`. |
| **Architectural Contracts** | **`قراردادهای معماری`** | ❌ deep Ezafe chains in captions | Anchor with `\LTRfootnote{Architectural Contracts}` on first mention. |
| **Async Feedback Completion & Timing Bottleneck** | **`تکمیل ناهمگام گذارها / تطبیق ناهمگام بازخورد`** | ❌ `همبسته[\s\u200c]*سازی` | Replace opaque correlation calque همبسته‌سازی with clear CS/SE phrasing |
| **MAPE-K Monitor Unit** | **`واحد پایش`** | ❌ `حلقه[\s\u200c]+پایش` | MAPE-K is the control loop; Monitor is an architectural unit (واحد پایش) inside it |
| **MAPE-K Plan Unit** | **`واحد برنامه‌ریزی`** | ❌ `\bبرنامه[\s\u200c]*ریز\b` | Use واحد برنامه‌ریزی for the MAPE-K Plan architectural unit rather than bare برنامه‌ریز |
| **List (Catalog / Inventory)** | **`فهرست`** | ❌ `\bلیست\b` | Replace English loanword لیست with standard Persian فهرست |
| **Problem (Orthography)** | **`مسأله`** | ❌ `مس[ئا]له` | Enforce hamza orthography مسأله over مسئله and مساله |
| **Parallelization (ZWNJ)** | **`موازی‌سازی`** | ❌ `موازی\s+سازی` | Use ZWNJ in موازی‌سازی |
| **Online Decision Path** | **`مسیر تصمیم‌گیری برخط`** | ❌ `مسیر[\s\u200c]+مستقیم[\s\u200c]+تصمیم[\s\u200c]*گیری|مسیر[\s\u200c]+تصمیم[\s\u200c]*گیری[\s\u200c]+مستقیم` | Standardize wordy مسیر مستقیم تصمیم‌گیری / مسیر تصمیم‌گیری مستقیم to مسیر تصمیم‌گیری برخط |
| **Long-Term Steady-State Performance** | **`عملکرد پایدار در بلندمدت`** | ❌ `پایداری[\s\u200c]+بلند[\s\u200c]*مدت` | Avoid ambiguous پایداری بلندمدت in soft-QoS contexts; use عملکرد پایدار در بلندمدت |
| **Asynchronous UPPAAL-SMC Model Checking** | **`وارسی مدل ناهمگام با \lr{UPPAAL-SMC}`** | ❌ `ارزیابی\s+ناهمگام\s+آپال` | Use canonical \lr{UPPAAL-SMC} and exact formal-methods phrasing in body prose instead of bare آپال |
| **Lock-Free Atomic Pointer Swap** | **`تبادل تجزیه‌ناپذیر اشاره‌گر (به‌صورت بدون قفل)`** | ❌ `تبادل\s+تجزی[هە][\u200c\s]?ناپذیر\s+بدون\s+قفل\s+اشار[هە][\u200c\s]?گر` | Avoid stacked 3-modifier Ezafe calque separating تبادل from اشاره‌گر |
| **Algorithm & Weight Update** | **`به‌روزرسانی`** | ❌ `به[\s]+روزرسانی|به[\s\u200c]+روزرسانی[\s\u200c]+جامع` | Use ZWNJ in به‌روزرسانی and avoid inflated qualifier جامع |
| **Large-Scale Infrastructure & Missing ZWNJ** | **`بزرگ‌مقیاس / در مقیاس بزرگ`** | ❌ `بزرگ\s+مقیاس` | Require ZWNJ in بستر بزرگ‌مقیاس or natural Persian در مقیاس بزرگ for infrastructures |
| **Concept Drift (vs تغییر توزیع محیطی)** | **`تغییر شرایط محیطی (رانش مفهومی) / رانش مفهومی`** | ❌ `تغییر[\s\u200c]+توزیع[\s\u200c]+محیطی` | Avoid calqued تغییر توزیع محیطی for Concept Drift |
| **Low Error Rate (vs بسیار کوچک)** | **`نرخ خطای مجاز بسیار پایین`** | ❌ `نرخ[\s\u200c]+خطا(?:ی)?[\s\u200c]+(?:قابل[\s\u200c]+قبول|مجاز)?[\s\u200c]*بسیار[\s\u200c]+کوچک` | Rates are پایین/کم, not کوچک (calque of very small error rate) |
| **Core Paradigm (پارادایم اصلی)** | **`پارادایم اصلی`** | ❌ `پارادایم[\s\u200c]+اساسی` | Replace calqued پارادایم اساسی with simpler پارادایم اصلی |
| **Quality Assurance (تضمین کیفیت)** | **`تضمین کیفیت`** | ❌ `تضمین[\s\u200c]*های[\s\u200c]+کیفیت(?![\s\u200c]+خدمات)` | Replace plural calque تضمین‌های کیفیت with standard SE تضمین کیفیت |
| **Two-Tier Framework (چارچوب دوسطحی)** | **`چارچوب دوسطحی`** | ❌ `چارچوب\s+معماری` | Avoid double-noun stack چارچوب معماری; use چارچوب دوسطحی for the overarching two-tier framework |
| **Catastrophic Failure Exclusion** | **`حذف شکست‌های فاجعه‌بار`** | ❌ `فیلتر\s+کردن\s+شکست(?:‌های)?\s+فاجعه‌بار` | Use simpler CS/SE-standard حذف شکست‌های فاجعه‌بار instead of loan-verb فیلتر کردن شکست‌های فاجعه‌بار |
| **Constraint Violation (نقض)** | **`نقض`** | ❌ `\bتخطی` | Avoid legalistic تخطی; use CS/SE standard نقض (constraint/requirement violation) |
| **Minor Violation (نقض جزئی)** | **`نقض جزئی / نقض‌های جزئی`** | ❌ `نقض[\u200c ]*(?:های\s+)?خفیف` | Avoid medical/colloquial خفیف on violations; use CS/SE standard نقض جزئی |
| **MAPE-K Control Loop** | **`حلقه کنترلی / چرخه انطباق`** | ❌ `حلقه مرجع` | Use حلقه کنترلی MAPE-K instead of حلقه مرجع |
| **Methodology** | **`روش / روش پیشنهادی`** | ❌ `متدولوژی` | Use simple CS/SE روش instead of loanword متدولوژی |
| **Decentralized** | **`غیرمتمرکز`** | ❌ `نامتمرکز` | Standardize Decentralized to غیرمتمرکز |
| **Uncertainty Conditions** | **`شرایط عدم قطعیت`** | ❌ `محیط‌های عدم قطعیت` | Use standard 'شرایط عدم قطعیت' instead of Ezafe calque 'محیط‌های عدم قطعیت'. |
| **Slotted Network Structure (TDMA)** | **`تقسیم زمانی (در TDMA) یا مبتنی بر شیارهای زمانی`** | ❌ `شیاربندی[\s\u200c]*شده` | Heavy passive-participle calque شیاربندی‌شده for slotted; use ساختار تقسیم زمانی شبکه (TDMA) or شیارهای زمانی |
| **Online / Runtime Discipline** | **`در زمان اجرا / برخط`** | ❌ `برخطی`، `فیلتر ایمنی برخط`، `کارکرد برخط`، `تأخیر برخط`، `سرعت همگرایی برخط` | Avoid awkward `برخطی` or redundant/calqued `برخط`; use `زمان اجرا` / `تصمیم‌گیری` or omit when obvious. |
| **Sample Efficiency** | **`کارایی نمونه`** | ❌ `«کارایی نمونه»` (scare quotes) | Standard Persian RL/SE equivalent for *Sample Efficiency* without scare quotes. |
| **Internal Architecture (vs. سلسله‌مراتبی درونی)** | **`داخلی`** | ❌ `سلسله[\s\u200c]*مراتبی[\s\u200c]+درونی` | Avoid pleonasm with دوسطحی and literary درونی; align with معماری داخلی |
| **Unforeseen Conditions Orthography** | **`پیش‌بینی‌نشده`** | ❌ `پیش[\s\u200c]+بینی\s+نشده` | Enforce ZWNJ in compound adjective پیش‌بینی‌نشده |
| **Unforeseen Conditions Phrasing** | **`شرایط پیش‌بینی‌نشده`** | ❌ `سناریوهای[\s\u200c]+پویای[\s\u200c]+پیش[\s\u200c]+بینی[\s\u200c]+نشده` | Avoid stacked modifier phrase سناریوهای پویای پیش‌بینی‌نشده; standardize to شرایط پیش‌بینی‌نشده |
| **Soft QoS Goals (اهداف نرم کیفیت خدمات)** | **`اهداف نرم کیفیت خدمات`** | ❌ `نیازمندی[\s\u200c]*های\s+نرم\s+کیفیت\s+خدمات` | Simpler CS/SE phrasing avoiding software-requirement ambiguity of نیازمندی‌های نرم |
| **Real-Time Runtime Tautology** | **`بلادرنگ`** | ❌ `بلادرنگ\s+در\s+زمان[\s\u200c]*اجرا` | Avoid tautological pairing of بلادرنگ (real-time) with در زمان اجرا (at runtime) |
| **DeltaIoT Testbed Wrapper (`بستر`)** | **`بستر \lr{DeltaIoT}`** / **`بستر \lr{DeltaIoTv*}`** / **`سه/دو نسخه بستر \lr{DeltaIoT}`** *(descriptive phrases like `بستر شبکه حسگر بی‌سیم \lr{DeltaIoT}` allowed)* | ❌ `(?:بستر|محیط)\s+\\lr\{DARTSim\}|محیط\s+\\lr\{(?:DeltaIoT|DeltaIoTv1|DeltaIoTv1\.1|DeltaIoTv2)\}`<br>❌ `مقیاس(?:[\u200c\s]*های\s+مختلف)?\s+بستر` | Use `بستر` (not `محیط`, to avoid collision with `تنش محیطی`/`محیط عملیاتی`) before `\lr{DeltaIoT}` and versioned `DeltaIoTv*` captions/mentions; use `نسخه بستر` instead of `مقیاس بستر`; omit redundant wrapper word before `\lr{DARTSim}` |
| **Redundant نسخه/شبکه before DeltaIoTv*** | **`\lr{DeltaIoTv1} / \lr{DeltaIoTv1.1} / \lr{DeltaIoTv2}`** | ❌ `(?:نسخه|شبکه(?:\s+حسگر(?:\s+بی‌سیم)?)?)\s+\\lr\{DeltaIoTv(?:1\.1|1|2)\}` | Avoid redundant نسخه or شبکه directly before versioned DeltaIoTv* testbed names (keep Ch. 2 release descriptors like نسخه بزرگ‌مقیاس) |
| **Experimental Setup** | **`تنظیمات آزمایش`** | ❌ `پیکربندی[\s\u200c]+آزمایشگاهی` | Avoid literal calque پیکربندی آزمایشگاهی for software/simulation-based evaluation setup; use تنظیمات آزمایش to distinguish from system/control پیکربندی |
| **Metric (معیار) vs. Index (شاخص)** | **`معیار / معیارهای`** | ❌ `شاخص(?:\s+کیفی|\s+قید|\s+مطلوبیت\s+عملکرد|\s+عملکردی|\s+نرمال[\u200c ]*شده\s+عملکرد\s+کل|\s+مقدار\s+\\$|\s+موفقیت\s+پرواز|\s+\\\text\{norm\}\$|\s+\\textbf\{(?:مصرف\s+انرژی|اتلاف\s+بسته‌ها|تأخیر\s+ارسال)\}|[\u200c ]*های\s+(?:کیفی|سه‌گانه\s+کیفیت\s+خدمات))` | Use معیار for QoS, performance, utility, and evaluation metrics; retain شاخص for stress/XAI/effect-size/math/prominent contexts |
| **Singular DeltaIoT Wrapper** | **`شبکه حسگر بی‌سیم \\lr{DeltaIoT}`** | ❌ `شبکه[\u200c\s]*های\s+حسگر\s+(?:توزیع[\u200c\s]*شده|بی[\u200c\s]*سیم)\s+\\lr\{DeltaIoT\}` | DeltaIoT is a singular testbed; avoid plural شبکه‌های before \\lr{DeltaIoT} |
| **DeltaIoT Sentence Placement** | **`در \\lr{DeltaIoT}`** | ❌ `(?:سیستم\s+کنترلی|مدل)\s+\\lr\{DeltaIoT\}` | Avoid ambiguous مدل/سیستم کنترلی directly before \\lr{DeltaIoT}; use در \\lr{DeltaIoT} |
| **DeltaIoTv2 Option Count Format** | **`\\lr{DeltaIoTv2} ($4{,}096$ گزینه)`** | ❌ `\\lr\{DeltaIoTv2\}\s+\$4\{,\}096\$تایی` | Avoid informal تایی suffix directly after DeltaIoTv2 |
| **Two-Tier Architecture (RS-DRL+)** | **`معماری دوسطحی`** | ❌ `ساختار[\s\u200c]+دوسطحی` | Use canonical معماری دوسطحی for RS-DRL+, never ساختار دوسطحی |
