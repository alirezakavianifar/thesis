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
| **Problem (Orthography)** | **`مسئله`** | ❌ `\bمساله\b` | Enforce hamza orthography مسئله over مساله |
| **Parallelization (ZWNJ)** | **`موازی‌سازی`** | ❌ `موازی\s+سازی` | Use ZWNJ in موازی‌سازی |
| **Online Decision Path** | **`مسیر تصمیم‌گیری برخط`** | ❌ `مسیر[\s\u200c]+مستقیم[\s\u200c]+تصمیم[\s\u200c]*گیری|مسیر[\s\u200c]+تصمیم[\s\u200c]*گیری[\s\u200c]+مستقیم` | Standardize wordy مسیر مستقیم تصمیم‌گیری / مسیر تصمیم‌گیری مستقیم to مسیر تصمیم‌گیری برخط |
| **Long-Term Steady-State Performance** | **`عملکرد پایدار در بلندمدت`** | ❌ `پایداری[\s\u200c]+بلند[\s\u200c]*مدت` | Avoid ambiguous پایداری بلندمدت in soft-QoS contexts; use عملکرد پایدار در بلندمدت |
| **Asynchronous UPPAAL-SMC Model Checking** | **`وارسی مدل ناهمگام با \lr{UPPAAL-SMC}`** | ❌ `ارزیابی\s+ناهمگام\s+آپال` | Use canonical \lr{UPPAAL-SMC} and exact formal-methods phrasing in body prose instead of bare آپال |
| **Lock-Free Atomic Pointer Swap** | **`تبادل تجزیه‌ناپذیر اشاره‌گر (به‌صورت بدون قفل)`** | ❌ `تبادل\s+تجزی[هە][\u200c\s]?ناپذیر\s+بدون\s+قفل\s+اشار[هە][\u200c\s]?گر` | Avoid stacked 3-modifier Ezafe calque separating تبادل from اشاره‌گر |
| **Algorithm & Weight Update** | **`به‌روزرسانی`** | ❌ `به[\s]+روزرسانی|به[\s\u200c]+روزرسانی[\s\u200c]+جامع` | Use ZWNJ in به‌روزرسانی and avoid inflated qualifier جامع |
