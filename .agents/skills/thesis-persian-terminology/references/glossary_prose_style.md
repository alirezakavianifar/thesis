# Scholarly Prose, Style & Orthography Glossary

| Concept | Mandatory Persian Term | Strictly Banned / Avoided | Specific Rule & Rationale |
| :--- | :--- | :--- | :--- |
| **Hype & Fillers** | **Direct quantitative claims** | ❌ `نوین`, `انقلابی`, `چشمگیر`, `حیاتی`, `فوق‌العاده` | Report exact metrics instead of adjectives. |
| **Simple Variety** | **`مختلف` / `متفاوت`** | ❌ `گوناگون` / `گوناگونی` | Simpler, standard CS/SE Persian. |
| **Simple Verbs** | **`می‌شود / شد`**, **`می‌کند / کرد`** | ❌ `می‌گردد`, `نگردید`, `می‌نماید` | Active verbs for figures/tables; passive for proofs. |
| **Formal Verification** | **`اعتبارسنجی صوری`** / **`وارسی مدل`** | ❌ `راستی‌آزمایی صوری`, `مدل‌چکینگ` | Consistent across all chapters. |
| **ZWNJ & Hamza** | **`حلقه‌بسته`**, **`قابل‌اعتماد`**, **`تأخیر`**, **`مأموریت`**, **`مؤلفه`** | ❌ spaced compounds / missing hamza | `۶۰گانه`, `برخلاف` joined without space. |
| **Non-judgmental & SE Register** | **`بدون بررسی خطای تقریب` / `تصادفی محض` / `بدون قید`**, **`وابسته به خبره`**, **`پیکربندی انتخاب‌شده`** | ❌ `کورکورانه`, `دست‌ساز`, `کنترلی برگزیده` | Replace anthropomorphic/artisanal/literary modifiers with exact, simple CS/SE wording. |
| **Goal Attainment vs Bureaucratic Verbs** | **`فراهم می‌کند / پوشش می‌دهد / انجام می‌شود`** | ❌ `تحقق[\s\u200c]+می[\s\u200c]*یابد|محقق[\s\u200c]+می[\s\u200c]*(?:سازد|کند)` | Avoid bureaucratic تحقق می‌یابد / محقق می‌سازد; reserve تحقق for تحقق اهداف / آستانه‌ها |
| **Explicit Equation References** | **`رابطه / معادله / نامساوی \ref{eq:...}`** | ❌ `(?:رابطه|روابط|معادله|معادلات|نامساوی|نامساوی‌های|فرمول|فرمول‌های|فرمول‌بندی|تساوی)\s+(?:\S+\s+){0,2}?(?:زیر|فوق|بالا|ذیل|پیشین|قبلی|بعدی|آتی|زیرین|بالایی)` | Never use relative positional math references (رابطه زیر, معادلات فوق, نامساوی زیر); always cite the equation number via \ref{eq:...} |
