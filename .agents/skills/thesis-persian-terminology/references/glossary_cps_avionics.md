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
| **Active Listening State (DeltaIoT)** | **`گوش‌دادن فعال`** | ❌ `(?<![آ-ی\u200c])استماع(?![آ-ی\u200c])` | Replace literary استماع with standard CS/SE گوش‌دادن فعال |
| **Non-Reference Simulator (شبیه‌ساز غیرمرجع)** | **`شبیه‌ساز غیرمرجع`** | ❌ `محیط[\s\u200c]+شبیه[\s\u200c]*سازی[\s\u200c]+دلخواه` | Avoid literal calque محیط شبیه‌سازی دلخواه for arbitrary simulation environment; use شبیه‌ساز غیرمرجع |
| **DARTSim Simulator Naming** | **`شبیه‌ساز \lr{DARTSim}`** | ❌ `محیط[\s\u200c]+شبیه[\s\u200c]*سازی[\s\u200c]+م[اأ]موریت` | Avoid wordy محیط شبیه‌سازی مأموریت; use شبیه‌ساز \lr{DARTSim} or شبیه‌سازی پرواز |
| **SEAMS vs DARTSim Disambiguation** | **`\lr{DARTSim}`** | ❌ `(?:محیط\s+شبیه‌سازی|فرمول‌بندی|مدل(?:\s+اصلی)?|نسخه|مشخصات\s+مرجع)[^.\n]{0,20}\\lr\{SEAMS\}` | SEAMS is a conference venue, not a simulator/model name; use \lr{DARTSim} for closed-loop simulator/model/formulation |
| **Closed-Loop Collocations (حلقه‌بسته)** | **`فیزیک پرواز / شبیه‌ساز \lr{DARTSim} / پروازهای حلقه‌بسته`** | ❌ `(?:محیط‌های|فیزیک\s+پرواز|شبیه‌ساز)\s+حلقه‌بسته` | Avoid attaching حلقه‌بسته to environments, physics, or the simulator software; use حلقه‌بسته for flight/simulation (`پروازهای حلقه‌بسته` / `شبیه‌سازی حلقه‌بسته`). |
| **Parametric Requirement Patterns** | **`الگوی پارامتری الزامات`** | ❌ `الگوی[\s\u200c]+پارامتری[\s\u200c]+تعریف[\s\u200c]+الزامات` | Break 3-Ezafe noun stack in parametric requirement patterns |
| **Packet Forwarding & Relay Nodes** | **`بازارسال‌شده / گره‌های واسط / بازارسال می‌کنند`** | ❌ `رله[\s\u200c]+(?:شده|کننده|می[\u200c\s]?کنند)` | Avoid telecom loanword رله for WSN/IoT packet forwarding; use بازارسال / گره‌های واسط |
| **Singular DeltaIoT WSN Testbed** | **`بستر شبکه حسگر بی‌سیم \\lr{DeltaIoT}`** | ❌ `بستر[\s\u200c]+شبکه[\u200c\s]*های[\s\u200c]+حسگر[\s\u200c]+بی[\u200c\s]*سیم[\s\u200c]+\\lr\{DeltaIoT\}` | DeltaIoT is a singular wireless sensor network testbed; avoid plural شبکه‌های |
| **Linear Topology (WSN)** | **`با آرایش خطی`** | ❌ `در[\s\u200c]+توپولوژی[\s\u200c]+خطی` | Replace loanword/calque در توپولوژی خطی with simpler WSN phrasing با آرایش خطی |
| **Mathematical Safety Guarantee (تضمین ریاضی ایمنی)** | **`تضمین ریاضی ایمنی`** | ❌ `تضمین[\s\u200c]*های\s+تحلیلی\s+ایمنی` | Avoid stacked plural تضمین‌های تحلیلی ایمنی; use simpler تضمین ریاضی ایمنی |
| **Runtime Safety Certificate (گواهی ایمنی در زمان اجرا)** | **`گواهی ایمنی`** | ❌ `گواهی[\s\u200c]*های\s+ایمنی` | Prefer singular generic گواهی ایمنی در زمان اجرا over stiff plural گواهی‌های ایمنی |
| **Anytime Control Barrier Functions (توابع مانع کنترلی هرزمانی)** | **`توابع مانع کنترلی هرزمانی`** | ❌ `توابع\s+مانع\s+کنترلی\s+هم[\s\u200c]*زمانی` | Anytime Control Barrier Functions (CBF) is هرزمانی, never هم‌زمانی |
| **Real-Time Deadline Satisfaction** | **`در بازه ... قرار می‌گیرد / مهلت ... را برآورده می‌کند`** | ❌ `می[\s\u200c]*گنجد` | Avoid literary/spatial می‌گنجد for real-time deadline satisfaction; use CS/SE standard phrasing |
| **Log-Normal Shadowing & Obstacle Modeling** | **`سایه‌افکنی`** | ❌ `سایه\s+افکنی` | Enforce ZWNJ in سایه‌افکنی (Log-Normal Shadowing) |
