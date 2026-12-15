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
