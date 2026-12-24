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
| **Answering Research Questions** | **`پاسخ به پرسش‌های پژوهش`** | ❌ `آزمون[\s\u200c]+پرسش` | Research questions are answered (پاسخ به پرسش‌های پژوهش), not tested (آزمون) |
| **Explicit Chapter References** | **`فصل پنجم / فصل \ref{chap:...}`** | ❌ `فصل[\s\u200c]+(?:آینده|بعدی?|آتی)` | Always refer to chapters by explicit number or label instead of positional فصل آینده/بعدی/آتی |
| **CS/SE Method & Design Phrasing** | **`روش و معماری ارائه‌شده / نکته پیاده‌سازی / ضرورت طراحی`** | ❌ `(?:چارچوب|نکته|ضرورت)[\s\u200c]+روش[\s\u200c]*شناختی` | Prefer concrete CS/SE terms over humanities-style روش‌شناختی |
| **Figure Verb Accuracy (مدل‌سازی vs نشان داده شده)** | **`در شکل ... نشان داده شده است`** | ❌ `در\s+شکل[^\n]{0,40}مدل[\s\u200c]*سازی\s+شده` | Figures/plots show or illustrate results (نشان داده شده است), they do not model them |
| **Simultaneous / Concurrency Orthography** | **`هم‌زمان (یا کنترل همروندی در مبحث همروندی)`** | ❌ `هم\s?زمان(?:ی)?` | Enforce ZWNJ orthography هم‌زمان; never joined همزمان or space-separated هم زمان |
| **Depicts / Shows** | **`نشان می‌دهد`** | ❌ `به تصویر می‌?کشد` | Heavy journalistic compound; use simple CS/SE نشان می‌دهد |
| **Impose / Incur Calques** | **`ایجاد کردن / وارد کردن / نیاز داشتن / به همراه داشتن`** | ❌ `(?:تحمیل (?:تأخیر|پیچیدگی|سربار|بار محاسباتی|هزینه)|ارزیابی تحمیل)` | Avoid calqued تحمیل for computational overhead, delay, complexity, or evaluations |
| **Direct Usage Verbs** | **`استفاده می‌کند / به کار می‌گیرد`** | ❌ `(?<![آ-ی\u200c])بهره[\s\u200c]+(?:می[\s\u200c]*(?:برد|برند|گیرد|گیرند)|گیری)(?![آ-ی\u200c])` | Prefer direct CS/SE verbs over literary بهره می‌برد / بهره‌گیری |
| **Formulation and Planning Verbs** | **`تعریف / تولید / طراحی`** | ❌ `(?<![آ-ی\u200c])تدوین(?![آ-ی\u200c])` | Prefer concrete CS/SE verbs over administrative تدوین |
| **Design / Mechanism (vs تمهید)** | **`طراحی / سازوکار`** | ❌ `تمهید` | تمهید is literary/administrative; use CS/SE-standard طراحی or سازوکار |
| **Leads to / Results in (vs منجر)** | **`می‌انجامد / باعث ... می‌شود / ایجاد می‌کند`** | ❌ `منجر` | Replace stiff منجر شدن with simpler direct Persian verbs (می‌انجامد، باعث ... می‌شود، ایجاد می‌کند) |
| **Sufficiency Verb Simplification** | **`کافی است`** | ❌ `کفایت\s+می[\s\u200c]*کند` | Prefer simpler کافی است over formal کفایت می‌کند |
| **Simple Logical Connectors** | **`به این ترتیب / در نتیجه / بنابراین`** | ❌ `بدین\s+ترتیب` | Prefer simpler به این ترتیب / در نتیجه / بنابراین over bookish بدین ترتیب |
| **Exit from local optima / stagnation** | **`خروج / حل این مشکل`** | ❌ `برون[\s\u200c]*رفت` | Replace literary/economic برون‌رفت with simple CS/SE phrasing (خروج از این وضعیت / حل این مشکل) |
| **Negligible / Very Low** | **`بسیار کم / بسیار کوتاه / بسیار اندک`** | ❌ `بسیار[\s\u200c]+ناچیز` | Avoid pleonastic بسیار ناچیز; use precise CS/SE latency or probability terms |
| **Typical / Representative Value** | **`حدود (مقدار معمول)`** | ❌ `نمونه[\s\u200c]+نماینده` | Eliminate literal calque of representative sample |
| **Performance Degradation** | **`افت عملکرد`** | ❌ `زوال\s+عملکرد` | Use CS/SE-standard افت عملکرد instead of literary زوال عملکرد |
| **Static/Fixed Rules** | **`قواعد ثابت / قواعد ایستا`** | ❌ `قواعد\s+صلب` | Use CS/SE-standard قواعد ثابت/ایستا instead of mechanical calque قواعد صلب |
| **Theoretical vs Practical Motivation** | **`مسأله‌ای صرفاً نظری / چالش پژوهشی`** | ❌ `چالش\s+دانشگاهی\s+محض` | Avoid calqued چالش دانشگاهی محض in favor of simpler CS/SE phrasing |
| **Purpose Preposition (برای)** | **`برای`** | ❌ `به[\s\u200c]+منظور` | Replace bureaucratic به منظور / به‌منظور with simpler CS/SE برای |
| **Primary Goal (هدف اصلی)** | **`هدف اصلی`** | ❌ `هدف\s+اصلی\s+جامع` | Eliminate pleonastic جامع on هدف اصلی |
| **Multi-Second Latency (چند ثانیه زمان می‌برند)** | **`چند ثانیه زمان می‌برد / می‌برند`** | ❌ `ثانیه[\u200c ]*ها\s+طول\s+می[\u200c ]*کش` | Avoid literal English calque ثانیه‌ها طول می‌کشند (take seconds); use چند ثانیه زمان می‌برند |
| **بدون اختلال در عملکرد بلادرنگ** | **`بدون اختلال در عملکرد بلادرنگ`** | ❌ `بدون\s+ایجاد\s+اخلال\s+در\s+عملکرد` | Use CS/SE standard اختلال instead of legalistic/ECM-colliding اخلال |
| **بررسی/تحلیل انتقادی** | **`به‌شکل انتقادی / بررسی انتقادی`** | ❌ `نقادانه` | Use CS/SE standard بررسی/تحلیل انتقادی instead of literary نقادانه |
| **شکاف پژوهشی اصلی** | **`شکاف پژوهشی اصلی`** | ❌ `شکاف\s+پژوهشی\s+کلیدی` | Use simpler CS/SE شکاف پژوهشی اصلی instead of calqued کلیدی |
| **ارائه و اعتبارسنجی می‌کند** | **`ارائه و اعتبارسنجی می‌کند`** | ❌ `پیشنهاد\s+و\s+اعتبارسنجی\s+می‌کند` | Use standard CS/SE compound verb ارائه و اعتبارسنجی می‌کند |
| **Failure Analysis** | **`تحلیل علل شکست`** | ❌ `آسیب[‌ ]?شناسی` | Use CS/SE 'تحلیل علل شکست' instead of medical metaphor 'آسیب‌شناسی'. |
| **Scope Reference** | **`این محدوده`** | ❌ `محدوده فوق` | Avoid positional 'فوق'; use 'خارج از این محدوده' or explicit reference. |
| **Detailed Presentation** | **`تشریح`** | ❌ `ارائه تفصیلی` | Use direct active 'تشریح می‌کند' instead of bureaucratic 'به ارائه تفصیلی ... می‌پردازد'. |
| **Scope Restriction (محدود کردن)** | **`محدود کردن`** | ❌ `\\bتحدید\\b` | Avoid literary/legalistic تحدید; use simple CS/SE محدود کردن |
| **Research Article (مقاله پژوهشی)** | **`مقاله پژوهشی`** | ❌ `مقاله[\\s\\u200c]+پژوهشی[\\s\\u200c]+اصیل` | Avoid calqued اصیل in مقاله پژوهشی اصیل |
| **Clean separation of concerns** | **`جداسازی شفاف`** | ❌ `تفکیک تمیز` | Avoid literal calque of 'clean separation'; use SE-standard 'جداسازی شفاف'. |
| **Finally / Ultimately** | **`در نهایت`** | ❌ `نهایتاً` | Prefer simpler CS/SE-standard 'در نهایت' over literary 'نهایتاً'. |
| **High-frequency (noise)** | **`بسامد بالا`** | ❌ `بسامدبالا` | Use standard spaced orthography 'بسامد بالا' instead of joined 'بسامدبالا'. |
| **Formal Statement** | **`به صورت صوری`** | ❌ `بیان[\s\u200c]+صوری[\s\u200c]+ریاضی` | Eliminate pleonastic صوری ریاضی; use concise به صورت صوری |
| **Literary Metaphor (در دل)** | **`در یک محیط / در`** | ❌ `(?<![\w\u200c])در\s+دل(?![\w\u200c])` | Avoid literary metaphor در دل in technical CS/SE prose |
| **Domain Independence Phrasing (استقلال از دامنه در ...)** | **`استقلال از دامنه در ...`** | ❌ `استقلال\s+(?:از\s+دامنه\s+(?:راهکار|الگو|معماری)|راهکارهای\s+پیشنهادی\s+از\s+دامنه)` | Avoid splitting استقلال ... از دامنه or attaching Ezafe directly to دامنه |
| **Diagram / Figure Reference** | **`شکل / نمودار`** | ❌ `نمودار[\s\u200c]+مفهومی` | Avoid stiff/redundant نمودار مفهومی in figure references and captions |
| **Derivation Verb (Calque)** | **`به دست می‌آیند / استخراج می‌شوند`** | ❌ `مشتق[\s\u200c]+می[\s\u200c]*(?:شوند|شود|شده)` | Eliminate literal English calque of 'are derived from' outside calculus |
| **Direct Comparison Verb (vs. ارزیابی مقایسه‌ای)** | **`مقایسه می‌کند`** | ❌ `به[\s\u200c]+ارزیابی[\s\u200c]+مقایسه[\u200c\s]*ای[\s\u200c]+.+?می[\u200c\s]?پردازد` | Avoid bureaucratic nominalized wrapper به ارزیابی مقایسه‌ای ... می‌پردازد; use direct comparison verb |
| **Step-by-step Explanation (vs. گام‌به‌گام و ملموس)** | **`گام‌به‌گام`** | ❌ `گام[\s\u200c]*به[\s\u200c]*گام[\s\u200c]+و[\s\u200c]+ملموس` | Drop vague/literary ملموس next to گام‌به‌گام |
| **Sample Numerical Scenario** | **`سناریو(های) عددی نمونه`** | ❌ `سناریو(?:ی|های)[\s\u200c]+عددی[\s\u200c]+مرجع` | Avoid calqued مرجع on running/sample numerical scenarios to prevent confusion with معماری مرجع |
| **Scenario Size & Complexity** | **`اندازه و پیچیدگی متفاوت`** | ❌ `ساختار[\s\u200c]+و[\s\u200c]+ویژگی[\u200c\s]*های[\s\u200c]+محاسباتی[\s\u200c]+متفاوت` | Replace heavy vague 4-noun phrase with simple CS/SE phrasing |
| **Single QoS Constraint** | **`یک قید کیفیت خدمات`** | ❌ `قید[\s\u200c]+کیفیت[\s\u200c]+خدمات[\s\u200c]+تک[\s\u200c]*هدفه` | Avoid ambiguous modifier attachment and stacked Ezafe in قید کیفیت خدمات تک‌هدفه |
| **Excessive Simplification (ساده‌سازی بیش از حد)** | **`ساده‌سازی بیش از حد`** | ❌ `ساده[\s\u200c]*سازی[\s\u200c]*های\s+مصنوعی` | Avoid literal calque ساده‌سازی‌های مصنوعی; use simple CS/SE ساده‌سازی بیش از حد |
| **Repeated Training Runs** | **`اجرای مستقل آموزش`** | ❌ `آموزش\s+تکراری` | Use CS/ML-standard اجرای مستقل آموزش for repeated training runs across random seeds instead of ambiguous آموزش تکراری. |
| **Explicit Validity Axes** | **`اعتبار داخلی، اعتبار خارجی و اعتبار سازه`** | ❌ `اعتبار\s+داخلی\s*،\s*خارجی\s+و\s+سازه` | Repeat اعتبار explicitly across all three Threats to Validity axes for clarity. |
| **Complexity Reduction Verb** | **`کاهش دادن / کاهش یافتن`** | ❌ `تقلیل[\s\u200c]+(?:داده|می[\s\u200c]*دهد|دادن|یافته|می[\s\u200c]*یابد|یافتن)` | Avoid heavy/literary تقلیل for algorithmic complexity reduction; use simple CS/SE کاهش |
| **Cross-Domain Application Results** | **`نتایج اعمال بین‌دامنه‌ای`** | ❌ `یافته[\s\u200c]*های[\s\u200c]+انتقال[\s\u200c]+بین[\s\u200c]+دامنه[\s\u200c]*ای` | Align with existing اعمال بین‌دامنه‌ای rule (avoid stiff یافته‌های انتقال بین‌دامنه‌ای) |
| **فضای وفقی (به جای فضای تصمیم‌گیری)** | **`فضای وفقی / فضای عمل`** | ❌ `فضاهای?\s+تصمیم[\u200c\s]?گیری` | Avoid redundant 'فضای تصمیم‌گیری'; use standard CS/SE 'فضای وفقی' or 'فضای عمل'. |
| **ابعاد فضای عمل (به جای ابعاد تصمیم)** | **`بعد / ابعاد فضای عمل یا متغیر کنترلی`** | ❌ `(?:بعد|ابعاد)\s+تصمیم(?!\s*گیر)` | Standardize action-space dimension phrasing. |
| **فراپارامترها (به جای فراپارامترهای پایه)** | **`فراپارامترها`** | ❌ `فراپارامترهای\s+پایه` | Omit redundant 'پایه' on proposed hyperparameters. |
| **BiDi Numeric Unit Ranges** | **`$20$ تا $50$ میلی‌ثانیه / \lr{$5.0$--$5.5$\,m/s}`** | ❌ `\$[^$]+\$\s+تا\s+\$[^$]*\\text\{(?:ms|Hz|dB|m/s)\}[^$]*\$` | Prevent XePersian BiDi unit swapping (e.g. 20 تا ms 50) between RTL تا and math-mode units |
| **Empirical Evidence Echo** | **`شواهد تجربی ... مستند (از تکرار در یک جمله پرهیز شود)`** | ❌ `شواهد\s+تجربی[^.\n]{0,120}شواهد\s+تجربی` | Avoid duplicating شواهد تجربی within the same sentence |
| **Redundant Time Budget (بودجه)** | **`مهلت/محدودیت زمانی / زمان باقی‌مانده / افق کل آموزش / درصد زمان چرخه`** | ❌ `سقف\s+بودجه\s+زمانی\s+محدود|بازه\s+بودجه\s+زمانی\s+باقیمانده|افق\s+کل\s+بودجه\s+آموزش|درصد\s+بودجه\s+زمانی\s+چرخه` | Avoid stacked or calqued بودجه outside the canonical CA-EPV pattern name (بودجه زمانی مقید) |
| **Redundant Competitor (رقیب/رقبا)** | **`دیگر الگوریتم‌ها / روش‌های پایه و مورد مقایسه / روش‌های مبتنی بر هدف`** | ❌ `دیگر\s+الگوریتم[\u200c\s]+های\s+رقیب|روش[\u200c\s]+های\s+رقیب\s+و\s+پایه|روش[\u200c\s]+های\s+پایه\s+و\s+رقیب|\bرقبای\s+مبتنی\s+بر\s+هدف\b` | Avoid redundant رقیب/رقبا when stacked with دیگر/پایه or naming compared baselines |
| **Literary verb برمی‌انگیزد** | **`فعال نگه می‌دارد / باعث ... می‌شود`** | ❌ `برمی[\s\u200c]+انگیزد` | Avoid literary/emotional verb برمی‌انگیزد for RL policy gradients; use active CS/ML wording |
| **Nominalization اولویت‌بخشی** | **`در اولویت قرار دادن / اولویت دادن به`** | ❌ `اولویت[\s\u200c]+بخشی` | Unpack heavy nominalization اولویت‌بخشی into clear verb phrase |
| **Found (یافت‌شده / حذف حشو)** | **`یافت‌شده (یا حذف در موارد حشوآمیز مانند اولین بهینه محلی)`** | ❌ `یافت\s+شده\b` | Enforce ZWNJ in یافت‌شده and omit when redundant |
| **Redundant Empirical Measurement** | **`اندازه‌گیری`** | ❌ `اندازه‌گیری[\s\u200c]+تجربی` | Pleonasm: measurement is inherently empirical; drop redundant تجربی |
| **Redundant Empirical Instantiation** | **`نمونه‌سازی‌ها`** | ❌ `نمونه‌سازی[\s\u200c]*های[\s\u200c]+تجربی` | Architectural instantiations are not empirical; drop redundant تجربی |
| **Redundant Empirical Evidence & Results** | **`شواهد و نتایج`** | ❌ `شواهد[\s\u200c]+تجربی[\s\u200c]+و[\s\u200c]+نتایج` | Avoid heavy redundant تجربی alongside نتایج |
| **Active Assessment Verb (می‌سنجد)** | **`ارزیابی / محاسبه / اندازه‌گیری / بررسی می‌کند`** | ❌ `می[\s\u200c]*سنجد(?![آ-ی\u200c])` | Replace catch-all active verb می‌سنجد with exact, echo-free CS/SE verbs |
| **Self-Reference (رساله حاضر vs پژوهش حاضر)** | **`رساله حاضر`** | ❌ `پژوهش\s+حاضر` | Use رساله حاضر for self-references to this dissertation; keep پژوهش for پرسش‌های پژوهش, پیشینه پژوهش, شکاف پژوهشی, and external/future research |
| **Filler Calque 'in the form of' (در قالب)** | **`در / به / با / به صورت / به عنوان / تحت (حذف «قالب» زائد؛ حفظ «به قالب» برای فرمت فایل مانند TorchScript)`** | ❌ `در\s+قالب` | Remove filler English calque 'in the form of' (در قالب); preserve literal CS format usage 'به قالب'. |
| **Significance Level Pleonasm** | **`سطح معناداری آماری`** | ❌ `سطح[\\s\\u200c]+خطای[\\s\\u200c]+معناداری[\\s\\u200c]+آماری` | Eliminate pleonastic سطح خطای معناداری آماری; align with α significance level definition |
| **Section/Chapter Cross-References** | **`بخش~\ref{...} / فصل~\ref{...}`** | ❌ `(?:بخش\u200c?های?\s+(?:بعدی|بعد|قبلی|قبل|پیشین|پایانی)|(?:فصل\u200c?های|فصول)\s+(?:بعدی|قبلی|پیشین))` | Use explicit dynamic LaTeX \ref{...} cross-references instead of vague positional section/chapter references. |
| **Evaluation Collocations (ارزیابی vs. سنجش)** | **`ارزیابی`** | ❌ `سنجش\s+(?:مقیاس[\s\u200c]*پذیری|کارایی|پایداری|سهم|حفظ\s+سازگاری)` | Prefer CS/SE-standard ارزیابی over سنجش for scalability, efficiency, stability, ablation contribution, and constraint preservation |
