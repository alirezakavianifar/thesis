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
