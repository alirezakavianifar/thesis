# RL, Optimization & Mathematical Terms Glossary

| Concept | Mandatory Persian Term | Strictly Banned / Avoided | Specific Rule & Rationale |
| :--- | :--- | :--- | :--- |
| **Batch / Mini-batch** | **`دسته / دسته‌های کوچک داده`** | ❌ `بچ`, `مینی‌بچ` | Standard Iranian AI/DRL terminology. |
| **Replay Buffer** | **`بافر بازپخش`** | ❌ `میانگیر بازپخش` | Never confuse with `بافر حاشیه اطمینان`. |
| **Confidence Margin** | **`حاشیه اطمینان` / `فاصله مطمئن`** | ❌ `فاصله اطمینان` (non-statistical) | Reserve `فاصله اطمینان` for statistical *Confidence Interval*. |
| **Severe Violations** | **`شکست‌های چندقیدی شدید` / `انحراف(ات) شدید`** | ❌ `چندگانه حاد`, `انحراف(ات) حاد` | Avoid medical/geometric `حاد` in RL/control. |
| **Surrogate Model** | **`مدل جانشین`** | ❌ bare `جانشین` (`فضای جانشین`) | Always include `مدل` before `جانشین`. |
| **Range vs Domain** | **`بازه / محدوده مقادیر`** | ❌ `دامنه` (for numeric intervals) | Reserve `دامنه` for CS domain (`مستقل از دامنه`). |
| **Policy** | **`سیاست`** | ❌ `خط[\s\u200c]*مشی` | Standardize RL/adaptive policy on سیاست instead of administrative خط‌مشی |
| **Equation vs. Relation vs. Inequality** | **`معادله`** (فقط برای معادلات دارای مجهول یا معادلات نام‌دار بلمن)<br>**`رابطه`** (فرمول‌های تعریفی، مجموعه‌ها، قواعد انتخاب، هم‌ارزی‌ها)<br>**`نامساوی`** (کران‌های $\le, \ge, <, >$) | ❌ `رابطه‌ی`<br>❌ `تعریف معادله`<br>❌ کاربرد `معادله` برای نامساوی‌ها، تعاریف مجموعه‌ای و فرمول‌های تعریفی | Reserve `معادله` strictly for equations with unknowns to solve or named Bellman equations; never use `معادله` interchangeably with `رابطه` or `نامساوی`. |
| **Relative Deficit & Scale Factor** | **`ضریب مقیاس انحراف نسبی / انحراف نسبی`** | ❌ `(?:ضریب[\s\u200c]+مقیاس[\s\u200c]+(?:خطای[\s\u200c]+)?کسری|خطای[\s\u200c]+کسری|انحراف[\s\u200c]+کسری)` | Use انحراف نسبی instead of کسری/خطای کسری for constraint deficit to avoid collision with surrogate error |
| **Power Factor** | **`ضریب توانی / جمله توانی`** | ❌ `عبارت[\s\u200c]+توان[\s\u200c]*دار` | Replace literal power-term calque عبارت توان‌دار with standard Persian ضریب توانی / جمله توانی |
| **Zero Statistical Bias (McNemar)** | **`بدون سوگیری آماری`** | ❌ `شکاف[\s\u200c]+حاشیه[\u200c ]*ای[\s\u200c]+صفر` | Replace opaque McNemar marginal-gap calque شکاف حاشیه‌ای صفر with بدون سوگیری آماری |
| **Reweighting** | **`وزن‌دهی مجدد`** | ❌ `بازوزن[\u200c\s]*دهی` | Avoid literal re- prefix calque بازوزن‌دهی for reweighting |
| **Action-Value Function (Q)** | **`مقادیر \\$ / ارزش عمل`** | ❌ `مطلوبیت[\s\u200c]+عمل-حالت|ارزش[\s\u200c]+عمل-حالت` | Avoid conflating Q-value with مطلوبیت or using inverted عمل-حالت; use مقادیر Q or ارزش عمل |
| **Vectorized Candidate Matrix (SIMD)** | **`ماتریس کاندیداها / پردازش موازی برداری`** | ❌ `تانسور\s+کاندیداها|(?:موازی[\s\u200c]+سازی|پردازش\s+موازی)\s+تانسوری` | 2D candidate matrix evaluated via CPU SIMD uses ماتریس کاندیداها and پردازش موازی برداری, not تانسور/تانسوری |
| **Candidate Count** | **`تعداد کاندیداها`** | ❌ `پیچیدگی\s+کاندیداها` | Candidates have count (تعداد کاندیداها), not complexity |
| **GPUs vs Heavy Accelerators** | **`پردازنده‌های گرافیکی (\lr{GPU})`** | ❌ `شتاب[\s\u200c]*دهنده[\s\u200c]*های\s+سنگین` | Replace literal heavy accelerators calque with explicit GPU hardware term |
| **Relaxed Operating Point** | **`نقطه عملیاتی با سخت‌گیری کمتر`** | ❌ `نقطه\s+عملیاتی\s+آسوده[\s\u200c]*تر` | Avoid calque آسوده‌تر for Relaxed Point; use با سخت‌گیری کمتر |
| **Confidence Interval Half-Width** | **`نصف پهنای بازه اطمینان`** | ❌ `نیم[\s\u200c]+عرض` | Avoid literal calque نیم‌عرض (half-width); use نصف پهنای بازه اطمینان |
| **Multi-Constraint Conjunction** | **`ترکیب چند قید ایمنی / ترکیب عطفی قیود`** | ❌ `تجمیع[\s\u200c]+چند[\s\u200c]*قیدی` | Avoid dense calque تجمیع چندقیدی for logical conjunction of safety invariants; use ترکیب چند قید ایمنی |
| **Performance Goal Attainment** | **`دستیابی به اهداف عملکردی / بهبود عملکرد`** | ❌ `پیشروی[\s\u200c]+بهینه` | Avoid literary/vague RL metaphor پیشروی بهینه in domain-agnostic prose; reserve پیشروی for physical UAV motion |
| **Gradient-Based Update / Backpropagation** | **`مبتنی بر گرادیان / پس‌انتشار گرادیان / به‌روزرسانی گرادیان`** | ❌ `گرادیانی` | Avoid calqued adjective گرادیانی; use standard CS/SE phrasing |
| **Stochastic Optimistic Reward Injection** | **`خوش‌بینانه`** | ❌ `خوش[\s]+بینانه` | Enforce ZWNJ in خوش‌بینانه (تزریق تصادفی پاداش خوش‌بینانه) |
| **Bernoulli Optimistic Reward Injection** | **`تزریق پاداش خوش‌بینانه با احتمال برنولی`** | ❌ `تزریق[\s\u200c]+متغیر[\s\u200c]+برنولی` | Avoid compressed/inaccurate 'injecting a Bernoulli variable'; specify optimistic reward injection with Bernoulli probability |
| **Baseline RL Algorithms** | **`الگوریتم‌های پایه یادگیری تقویتی`** | ❌ `الگوریتم[\s\u200c]+های[\s\u200c]+سنتی[\s\u200c]+یادگیری[\s\u200c]+تقویتی` | Align baseline RL terminology with یادگیری تقویتی پایه and avoid سنتی on RL |
| **Learning Computation Volume** | **`حجم محاسبات یادگیری`** | ❌ `مقیاس[\s\u200c]+محاسبات[\s\u200c]+یادگیری` | Replace stiff calque مقیاس محاسبات یادگیری with standard حجم محاسبات یادگیری |
| **Component Combination (ترکیب vs. تلفیق)** | **`ترکیب`** | ❌ `تلفیق[\s\u200c]+(?:شکل[\s\u200c]*دهی[\s\u200c]+(?:تصادفی[\s\u200c]+)?پاداش|حلق[هە][\s\u200c]*های[\s\u200c]+کنترلی|سنتز[\s\u200c]+غیربرخط)` | Use ترکیب for algorithmic/component combinations; reserve تلفیق for تلفیق یافته‌ها and تلفیق ناهمگام |
| **Mission Replay Buffer (بافر بازپخش مأموریت)** | **`بافر بازپخش / داده‌های ثبت‌شده`** | ❌ `سوابق\s+بازپخش` | Avoid hybrid calque سوابق بازپخش; use بافر بازپخش (Replay Buffer) or داده‌های ثبت‌شده (traces) |
| **Discount Factor (ضریب تنزیل)** | **`ضریب تنزیل`** | ❌ `نرخ\s+تنزیل` | In RL/MDP, gamma is Discount Factor (ضریب تنزیل), not financial discount rate (نرخ تنزیل) |
| **Theory** | **`نظریه`** | ❌ `تئوری` | Use نظریه یادگیری تقویتی instead of loanword تئوری |
| **Conventional RL Exploration** | **`روش‌های کاوش رایج / کاوش تصادفی رایج`** | ❌ `کاوشگری[\s\u200c]+سنتی` | Avoid non-RL کاوشگری and banned سنتی; use standard CS/RL phrasing |
| **Weight Stabilization** | **`تثبیت`** | ❌ `تثبیت[\s\u200c]+و[\s\u200c]+انجماد` | Eliminate synonym-pair pleonasm and literal freezing metaphor |
| **Experience Replay Buffer** | **`بافر بازپخش تجربیات`** | ❌ `لایه[\s\u200c]+بازپخش[\s\u200c]+تجربیات` | Use standard بافر بازپخش تجربیات instead of لایه بازپخش تجربیات |
| **State Transition Probability** | **`احتمال انتقال حالت / تابع احتمال انتقال حالت`** | ❌ `پویایی[\s\u200c]+احتمالی[\s\u200c]+انتقال[\s\u200c]+حالت` | Replace 4-word Ezafe stack with simple CS/RL phrasing |
| **Temporal Difference (TD)** | **`تفاضل زمانی`** | ❌ `تفاوت\s+زمانی` | Standardize Temporal Difference (TD) as تفاضل زمانی across all chapters |
| **Current Policy (On-Policy RL)** | **`سیاست جاری`** | ❌ `بدنه\s+سیاست` | Avoid non-standard RL metaphor بدنه سیاست; use سیاست جاری |
| **Stabilization Mechanisms** | **`سازوکارهای پایدارسازی پیچیده‌تر`** | ❌ `سازوکارهای\s+پایدارسازی\s+(?:بسیار\s+)?سنگین[\u200c\s]*تر` | Avoid literal English calque سنگین‌تر (heavier) for stabilization mechanisms; use پیچیده‌تر |
| **Discrete Action Space (DARTSim)** | **`فضای عمل گسسته`** | ❌ `فضای[\s\u200c]+عمل[\s\u200c]+ترکیبی` | Avoid hybrid continuous-discrete ambiguity for discrete DARTSim actions |
| **Passing Input Vector to Model** | **`با دادن بردار ... به عنوان ورودی به`** | ❌ `با[\s\u200c]+ارائه[\s\u200c]+بردار` | Avoid stiff ارائه for passing a vector to a neural network or inference unit |
| **Initial 12D State Vector** | **`بردار حالت ۱۲ بعدی اولیه`** | ❌ `بردار[\s\u200c]+(?:وضعیت|حالت)[\s\u200c]+۱۲[\s\u200c]+بعدی[\s\u200c]+خام` | Energy is already normalized in eq:app_state_vector_12d; avoid imprecise خام and align to بردار حالت |
| **Multiplicative Reward Combination** | **`ضرب ... در ... / حاصل‌ضرب ...`** | ❌ `ترکیب[\s\u200c]+ضربی` | Avoid dense calque ترکیب ضربی (multiplicative combination); use simple ضرب ... در ... or حاصل‌ضرب |
| **Prior Data Collection (vs. Aggregation)** | **`جمع‌آوری داده پیش از استقرار / جمع‌آوری داده‌های پیشین`** | ❌ `تجم(?:ی|ي)ع[\s\u200c]+پیشین[\s\u200c]+داده(?:[\s\u200c]*ها)?` | Use جمع‌آوری (data collection) instead of تجمیع (aggregation) for pre-deployment dataset collection; enforce Persian ی and ZWNJ داده‌ها |
| **Stage-1 Nominal Action Phrasing** | **`اقدام پایه تولیدشده در مرحله ۱ ($)`** | ❌ `اقدام[\s\u200c]+پایه[\s\u200c]+مرحله[\s\u200c]*[۱1]` | Unpack stacked noun phrase اقدام پایه مرحله ۱ for clarity |
| **Pareto Front (جبهه بهینگی پارتو)** | **`جبهه بهینگی پارتو / موازنه بهینه پارتو`** | ❌ `کران[\s\u200c]*های\s+بهینگی\s+پارتو` | Use Pareto front or Pareto trade-off instead of Pareto optimality bounds |
| **Normalized Interval Pleonasm** | **`بازه $... [0, 1]$`** | ❌ `بازه\s+نرمال\u200c?شده\s+\$[^$]*\[0,\s*1\]` | Avoid redundant نرمال‌شده directly before explicit [0, 1] interval |
