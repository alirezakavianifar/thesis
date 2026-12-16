# CPS, Concurrency & Avionics Glossary

| Concept | Mandatory Persian Term | Strictly Banned / Avoided | Specific Rule & Rationale |
| :--- | :--- | :--- | :--- |
| **Thread / Process** | **`ریسمان`** / **`فرآیند`** | ❌ `نخ`, `پردازه` | `ریسمان‌امن` for Thread-Safe. |
| **Concurrency Control** | **`کنترل همروندی بدون قفل`** | ❌ `مدیریت همزمانی` | `شرایط رقابتی` for Race Conditions. |
| **Atomic Pointer Swap** | **`تبادل تجزیه‌ناپذیر اشاره‌گر`** | ❌ `اشاره‌گر اتمیک` | Reserve `تجزیه‌ناپذیر` for concurrency primitives. |
| **Actuators vs Operators** | **`محرک‌ها`** / **`عملگرها`** | ❌ ambiguous `عملگرها` on hardware | Physical actuators vs mathematical operators. |
| **Avionics / Sensors** | **`الکترونیک پروازی`** / **`حسگر`** | ❌ `اویونیک`, `سنسور` | `سقوط پهپاد` for UAV crash. |
| **Reality Gap** | **`شکاف واقعیت میان مدل‌های جانشین و دینامیک فیزیکی واقعی`** | ❌ `فیزیک اجرا` | Use `فیزیک پرواز` in DARTSim contexts. |
| **Actuator Interfaces** | **`محرک‌ها و بخش‌های اجرایی سیستم مدیریت‌شونده`** | ❌ `لایه[\s\u200c]*محرک` | Avoid phantom actuator layer; use محرک‌ها و بخش‌های اجرایی سیستم مدیریت‌شونده |
| **Torn Reads** | **`خواندن ناقص`** | ❌ `خواندن[\s\u200c]*بریده` | Replace literal Torn Reads calque خواندن بریده with CS/concurrency term خواندن ناقص |
| **Parameter Physical Bounds** | **`رسیدن پارامترها به مرزهای فیزیکی خود`** | ❌ `اشباع مرزهای فیزیکی` | Boundaries do not saturate; parameters reach their physical bounds |
| **Physical Bounds Limiting Effect** | **`اثر محدودکننده مرزهای فیزیکی`** | ❌ `اثر\s+انقباضی\s+مرزهای\s+فیزیکی` | Prefer plain CS/SE phrasing اثر محدودکننده over انقباضی |
| **Costly Physical Simulation** | **`شبیه‌سازی پرهزینه فیزیکی`** | ❌ `شبیه‌سازی\s+سنگین\s+فیزیکی` | Avoid literal English calque سنگین (heavy) in physical simulation; use پرهزینه |
