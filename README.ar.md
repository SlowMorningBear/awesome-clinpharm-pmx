# موارد الحرائك الدوائية السريرية والقياسات الدوائية (ClinPharm وPMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Deutsch](README.de.md) | [Русский](README.ru.md) | [日本語](README.ja.md) | **العربية** | [فارسی](README.fa.md)

> دليل متعدد اللغات يضم **370 مستودعًا مفتوح المصدر على GitHub** في الحرائك الدوائية السريرية والقياسات الدوائية وتطبيقات الذكاء الاصطناعي في هذين المجالين. يجمع أدوات وشيفرات بحثية ومجموعات بيانات ومواد تعليمية.

أوصاف المشاريع مترجمة آليًا.

---

## المحتويات

- [1. سير العمل والمحررات وتنسيق المهام](#section-1)
- [2. محركات مفتوحة المصدر لنماذج NLME والمعادلات التفاضلية العادية](#section-2)
- [3. إعداد البيانات ومعايير CDISC وضبط الجودة](#section-3)
- [4. التحليل غير الحجيري والتكافؤ الحيوي وIVIVC والانحلال](#section-4)
- [5. تشخيص النماذج والتصور وإعداد التقارير آليًا](#section-5)
- [6. علم الأدوية السريري التنظيمي وC-QTc وتحديد الجرعة والتعرض–الاستجابة وFIH](#section-6)
- [7. الجرعات الدقيقة الموجهة بالنماذج (MIPD) ومراقبة مستويات الأدوية (TDM) وPTA لمضادات الميكروبات وTCI](#section-7)
  - [7.1 محركات MIPD عامة والتحقق من صلاحيتها](#section-7-1)
  - [7.2 حرائك وديناميكيات مضادات الميكروبات وPTA/CFR وTDM](#section-7-2)
  - [7.3 مثبطات المناعة والأدوية ذات المؤشر العلاجي الضيق والحاسبات السريرية](#section-7-3)
  - [7.4 التخدير بالتسريب الموجه بالتركيز وعلاج فرط جرعة الأفيونات وPK/PD للغلوكوز والإنسولين](#section-7-4)
  - [7.5 التتبع متعدد الحجيرات والمعايرة الديناميكية](#section-7-5)
- [8. نمذجة PBPK وIVIVE والتداخلات الدوائية والفئات الخاصة](#section-8)
- [9. الأدوية البيولوجية وTMDD وADC وCAR-T والاستمناع وQSP](#section-9)
- [10. الذكاء الاصطناعي وML وSciML وRL في علم الأدوية السريري والقياسات الدوائية](#section-10)
  - [10.1 وكلاء LLM وMCP وRAG واستخراج المعرفة](#section-10-1)
  - [10.2 PINN والمعادلات التفاضلية العصبية وUDE وSciML](#section-10-2)
  - [10.3 التعلم المعزز والعميق للجرعات الدقيقة ومراقبة مستويات الأدوية](#section-10-3)
  - [10.4 أتمتة القياسات الدوائية والمتغيرات المصاحبة بالتعلم الآلي والبيانات الاصطناعية](#section-10-4)
  - [10.5 التنبؤ بالحرائك الدوائية البشرية وADME بالتعلم الآلي والعميق](#section-10-5)
- [11. بيانات الحرائك الدوائية السريرية المفتوحة والمعايير المرجعية والأدلة](#section-11)
- [12. كتب تعليمية مفتوحة وورش عمل متعددة اللغات](#section-12)

---

<a name="section-1"></a>

## 1. سير العمل والمحررات وتنسيق المهام

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — مجموعة أدوات CLI الأساسية التي تعمل على أتمتة سير عمل NONMEM (bootstrapping، SCM، VPC، SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — محرك تنفيذ واجهة سطر الأوامر (CLI) متعدد الأنظمة الأساسية وغير المجدول لتشغيل NONMEM (محلي، Slurm، SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — حزمة R لإدارة تشغيل NONMEM وتتبع أصل النموذج وسجلات التشغيل القابلة للتكرار.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — يوسّع إمكانات `bbr` لإدارة نماذج القياسات الدوائية البايزية وتشغيلها وتلخيصها باستخدام Stan وNONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — محلل R منخفض المستوى ومُسلسل لقراءة وتحرير تدفقات التحكم NONMEM برمجيًا.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — أتمتة وثائق التحقق من صحة البرامج التنظيمية (الخطط، ومصفوفات التتبع، وملخصات الاختبار) لحزم R.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — مدير تبعية CLI لتثبيت ورعاية بيئات حزمة R المعزولة والقابلة للتكرار.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — واجهة R سلسة لتشغيل عمليات محاكاة NONMEM مباشرة من تدفقات التحكم في التقدير الموجودة دون تعديلات يدوية.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — جسر متعدد المحركات يترجم نماذج `nlmixr2`/`rxode2` إلى NONMEM وMonolix وPKNCA وPopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — يوزع ويحول تدفقات ومخرجات التحكم NONMEM إلى نماذج `rxode2` أو `nlmixr2`.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — استيراد وترجمة نماذج Monolix `.mlxtran` والنتائج إلى كائنات `rxode2`/`nlmixr2`.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — يبني نماذج القياس الدوائي برمجيًا من كتل بناء R ويجمعها في تدفقات التحكم NONMEM.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — تعمل الحزمة التعريفية والمثبت على توحيد حزم R الدوائية مفتوحة المصدر وتطبيقات Shiny من Certara.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — واجهة R قابلة للبرمجة على طراز Tidyverse لتشغيل محرك تقدير Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — أتمتة بناء نموذج Monolix والبحث الإحصائي المتغير وتقييم التقارب من R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — يحول RStudio إلى بيئة تطوير نموذج NONMEM متكاملة ومبنية على البرنامج النصي مع مسارات عمل موصولة عبر الأنابيب.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — أدوات مساعدة Fast Go CLI لتحليل ملفات الإخراج NONMEM `.lst` وإدارة عمليات الإرسال قيد التشغيل.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — واجهة المستخدم الرسومية لسطح المكتب PyQt6 عبر الأنظمة الأساسية (بديل Pirana) للتصفح والمقارنة وتشغيل سير عمل NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — أدوات مساعدة لإرسال ومراقبة وإدارة وظائف Slurm HPC مباشرة من R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — ملفات Dockerfiles المجتمعية لعمليات نشر NONMEM وPsN متعددة الإصدارات القابلة للتكرار.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — إعداد Docker عبر الأنظمة الأساسية والبرامج النصية المجمعة للتنفيذ المتوازي لـ NONMEM وPsN وMPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — غلاف R خفيف الوزن لاستدعاء NONMEM مباشرة من نصوص R النصية.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — ملحق VS Code لملفات التحكم NONMEM مع تمييز بناء الجملة والمقتطفات وتلميحات أدوات CN/EN ثنائية اللغة.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — يقدم ملحق VS Code ذكاء اللغة والتشخيصات ومستندات التمرير لـ NMTRAN/NONMEM.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — مكون إضافي مخصص لتسليط الضوء على بناء جملة Vim/Neovim لتحرير تدفقات التحكم NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — يوفر الوضع الرئيسي Minimalist Emacs تسليط الضوء على بناء الجملة ودعم التحرير لـ NONMEM.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — دليل التثبيت باللغة الصينية والنصوص البرمجية لأدوات NONMEM وPsN وPirana وR PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — منضدة عمل PopPK المحلية الأولى (بديل Pirana) لـ NONMEM+PsN مع نسب النموذج والتشخيصات وإعداد التقارير.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — منضدة عمل NONMEM باللغة الفرنسية لإنشاء دفق التحكم وإدارة التشغيل والمؤامرات التشخيصية وVPCs وإعداد التقارير.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — حزمة R من جامعة سارلاند لإطلاق NONMEM واسترجاع نتائج التشغيل على نظامي التشغيل Windows وLinux.

---

<a name="section-2"></a>

## 2. محركات مفتوحة المصدر لنماذج NLME والمعادلات التفاضلية العادية

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — إطار R مفتوح المصدر لنمذجة PK/PD NLME للسكان (FOCE-I، SAEM، nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — أداة حل ODE عالية السرعة مجمعة على شكل C ومحاكي التجارب السريرية مع جداول أحداث على نمط NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — مكتبة منسقة لنماذج PopPK/PD السريرية المنشورة والبيولوجية/TMDD لـ `nlmixr2` و`rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — يضيف تمهيد التشغيل، واختيار المتغير المتدرج، والتناسبات المشروطة مسبقًا لـ `nlmixr2`.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — DSL موجزة لتحديد مصفوفات التغاير المشترك للكتلة المثلثية السفلية (IIV/IOV) في `nlmixr2` و`rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — محاكاة ODE هرمية سريعة مجمعة بلغة C++‎ في لغة R مع بناء جملة مستوحى من NONMEM لـ PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — المستودع الرسمي المصاحب لقوالب `mrgsolve` ODE الجاهزة للتشغيل بما في ذلك نماذج TMDD وPBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — يسرع عمليات المحاكاة `mrgsolve` واسعة النطاق عبر التنفيذ المتوازي المقسم باستخدام `parallel` أو `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — يخزن `mrgsolve` مخرجات المحاكاة في مجموعات بيانات Apache Arrow لتقليل حمل الذاكرة على نطاق واسع.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — تم تجميع C++ ODE ومحاكي PK/PD التحليلي المصمم خصيصًا للجرعات السريرية الدقيقة.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — إطار عمل نمذجة R شامل ينشئ عمليات محاكاة وتقديرات وتقارير Word/PPT وتطبيقات لامعة.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — مكتبة القياسات الدوائية Python وأداة تطوير النماذج الآلية (AMD) عبر NONMEM و`nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — غلاف R الرسمي حول Pharmpy لتطوير النماذج الآلية ومعالجة تدفق التحكم.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — مكتبة ملحقة Stan توفر حلول مجزأة/ODE وأحداث NMTRAN لـ Bayesian PopPK/PD.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — تنفيذ R مفتوح المصدر لخوارزمية SAEM لنمذجة PK/PD لسكان NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — حزمة المحاكاة والتصور الطولية PopPK/PD التي تتفاعل مع Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — نمذجة PopPK/PD غير البارامترية والبارامترية ومحرك الجرعات بايزي المدعوم من Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — مكتبة Rust عالية الأداء لمحاكاة PK/PD التحليلية/ODE/SDE وNCA ونماذج DSL.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — محرك حسابي Core Rust يطبق خوارزميات تقدير PopPK غير البارامترية (NPAG، NPOD، NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — محرك Rust NLME مفتوح المصدر يدعم FOCE/FOCEI وSAEM وأخذ عينات الأهمية و`.ferx` DSL.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — إطار عمل Python الأصلي لآلية ODE PK/PD وQSP واستدلال Bayesian MIPD الهرمي.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — الانحدار غير الخطي لـ 1 و 2 مقصورة IV / خارج الأوعية الدموية PK مع اختيار نموذج AICc والكشف الخارجي.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — إطار عمل Python PopPK الآلي مع تهيئة المعلمات، ونماذج 1/2 مقصورة، وNCA، وGOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — مجموعة أدوات NumPy خفيفة الوزن فقط PK/PD لـ NCA، وتركيب IV/فموي مكون من مقصورة واحدة، ونمذجة Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — مكتبة PK مجزأة قابلة للتثبيت (`dtp-pkmodel`) مع حل SciPy ODE والتخطيط المقارن.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — يوسع النمذجة المستندة إلى قواعد PySB باستخدام وحدات ماكرو المجال لنماذج PK/PD المكونة من 1 و2 و3 حجرات.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — منصة متعددة اللغات (Julia core + Python API/CLI) لمحاكاة PK/PD وNLME وNCA وBE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — إطار عمل Julia NLME مفتوح المصدر يجمع بين ODEs الميكانيكية ونماذج Markov وNeural ODEs وVPCs.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — جهاز محاكاة جوليا خفيف الوزن وعالي السرعة لـ PK متعدد الأجزاء تحت جرعات الحقن والبلعة.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — تطبيق MATLAB SimBiology GUI مفتوح المصدر لمحاكاة PK/PD، ومسح المعلمات، والتركيب، وNCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — يحاكي تحليليًا ملفات تعريف PK المجزأة الخطية ويحسب بدقة $C_{\max}$ و$T_{\max}$ وAUC و$t_{1/2}$.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — تطبيق ويب صيني خفيف الوزن Streamlit لتركيب معلمات PK المجزأة التفاعلية من بيانات Excel.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — تطبيق نمذجة وتصور PK المجزأ القائم على المستعرض والمدعوم من WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — استوديو WebGPU/Wasm العلمي القائم على المتصفح مع المكونات الإضافية لمحاكاة PK المضمنة وDDI وTDM.

---

<a name="section-3"></a>

## 3. إعداد البيانات ومعايير CDISC وضبط الجودة

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — إعداد مجموعة بيانات NONMEM الشاملة، ومراقبة الجودة الهيكلية (`NMcheckData`)، وتتبع الاستبعاد، ودمج المخرجات.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — حسابات دوائية أساسية خفيفة الوزن (المساحة تحت المنحنى شبه المنحرف، السيرة الذاتية%) للملخصات الاستكشافية والمحاكاة.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — مجموعة أدوات تجميع البيانات لدمج مجالات التجارب السريرية في مجموعات بيانات PMx جاهزة للنمذجة.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — مدير مواصفات مجموعة بيانات PMx المستند إلى YAML للتحقق الآلي ووضع العلامات وإنشاء `define.pdf`.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — يحسب بسرعة الوقت بعد الجرعة الأخيرة (TAD) وكمية الجرعة الأحدث عبر سجلات الجرعات المعقدة.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — صندوق أدوات pharmaverse المعياري لبناء مجموعات بيانات CDISC ADaM بما في ذلك `ADPC` و`ADPP` و`ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — مجموعة أدوات R العملية لمعالجة بيانات PMx، ورياضيات PK ذات الشكل المغلق، وتحليل مخرجات PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — يقوم بتوزيع ملفات قائمة NONMEM في معلمات مرتبة وجداول تشخيصية، بما في ذلك OFV وأرقام الحالة وانكماش ETA.

---

<a name="section-4"></a>

## 4. التحليل غير الحجيري والتكافؤ الحيوي وIVIVC والانحلال

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — محرك R شامل لـ NCA كثيف ومتفرق مع تحويل الوحدات والتضمين ودعم CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — تطبيق pharmaverse Shiny التفاعلي لـ NCA السريري مع تحديد مرئي $\lambda_z$ وتصدير نص R قابل للتكرار.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — حزمة R NCA ذات القوة الصناعية متوافقة مع صيغ Phoenix WinNonlin واتفاقيات CDISC SDTM.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — منشئ تقارير PDF و RTF NCA ذو النمط التنظيمي مبني على `NonCompart`.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — واجهة ويب لامعة تفاعلية بدون تعليمات برمجية لتشغيل تحليل PK غير المجزأ.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — التحليل الإحصائي للتكافؤ الحيوي وتقدير حجم العينة عبر التصميمات المتقاطعة التي تكرر SAS PROC GLM/MIXED.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — تطبيق لامع تفاعلي يدمج التحليل غير المجزأ لـ PK مع إحصائيات التكافؤ الحيوي.
- [cran/bear](https://github.com/cran/bear) `(R)` — متوسط ​​التكافؤ الحيوي (ABE) والتحليل الإحصائي المقارن للتوافر الحيوي للتصاميم المتقاطعة والمتوازية.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — حزمة R متوافقة مع معايير الصناعة لطاقة التكافؤ الحيوي وحسابات حجم العينة (TOST، RSABE، ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — حزمة تقييم التكافؤ الحيوي ABEL المتوافقة مع EMA لتكرار التصميمات المتقاطعة للأدوية شديدة التباين.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — حزمة Pure-Python لمعالجة البيانات الدوائية وإحصائيات التكافؤ الحيوي المتوازي/المتوازي.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — مكتبة Julia NCA عالية الأداء مناسبة لتطوير الأدوية ومحاكاة التجارب واسعة النطاق بعد المعالجة.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — حزمة جوليا لتقييم التكافؤ الحيوي التنظيمي باستخدام التأثيرات المختلطة والنماذج الخطية المعممة.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — مكتبة تحليل Pure-Python PK/PD تدعم NCA وNONMEM/ADNCA I/O وتركيب المنحنى وBE وDDI.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — سير عمل IVIVC الميكانيكي القائم على PBPK والذي يربط توزيع حجم الجسيمات وحركية الذوبان بـ PK عن طريق الفم في الجسم الحي.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — ينفذ المستوى الخطي A IVIVC عبر التفكيك العددي والتعامل مع شبكات الوقت غير المتكافئة.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — إطار عمل Python IVIVS الذي يجمع بين انحلال GI، وPK ODEs المجزأة، وتجارب مونت كارلو للتنبؤ بـ BE.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — مقارنة ملف تعريف الذوبان المحاذاة لـ FDA/EMA باستخدام عامل التشابه ($f_2$) وbootstrap $f_2$ 90% CIs.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — اختبار تشابه ملف تعريف الانحلال غير البارامتري بما في ذلك اختبارات $f_1$ و$f_2$ وbootstrap $f_2$ وMCR و$T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — النصوص المرجعية الإحصائية باللغة الصينية لدراسات التكافؤ الحيوي.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — البرنامج المساعد Scipion من إسبانيا للتركيب المجزأ، NCA، قوة التكافؤ الحيوي، تشابه الذوبان وسير عمل IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — يحاكي توزيعات الطاقة وحجم العينة لتصميمات التكافؤ الحيوي ذات المرحلتين مع القرارات المؤقتة.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — يستخدم المحاكاة لتقييم الخصائص التشغيلية لتصميمات التكافؤ الحيوي التكيفية ذات المرحلتين.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — حزمة أبحاث جامعة لشبونة تنفذ مقاييس تشابه f₂ لـ Cmax وAUC وملامح التركيز في دراسات التكافؤ الحيوي التجريبية.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — يناسب النماذج المختلطة للتكافؤ الحيوي للتصميم المكرر، مع أمثلة عملية ودليل التحقق من الصحة.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — يعرض امتداد IBM SPSS قوة PowerTOST وحجم العينة وحسابات السيرة الذاتية من فاصل الثقة.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — حزمة Open Systems Pharmacology R لتقييمات التكافؤ الحيوي الافتراضية باستخدام نماذج PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — تطبيق Radboudumc Shiny لـ NCA واختبار التكافؤ الحيوي وتخطيط الدراسة وتصدير التحليلات القابلة للتكرار.

---

<a name="section-5"></a>

## 5. تشخيص النماذج والتصور وإعداد التقارير آليًا

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — إطار عمل تشخيصي حديث قائم على `ggplot2` لمؤامرات جودة NONMEM/NLME ومؤامرات VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — مساعدات بناء نماذج NONMEM الكلاسيكية التي توفر تشخيصات GOF القائمة على الشبكة، وVPCs، ومؤامرات فحص المتغيرات المشتركة.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — الجسور `nlmixr2` تناسب الكائنات في قواعد البيانات `xpose` القياسية (`xpdb`) لتشخيصات GOF.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — إجراءات فحص تنبؤية تشخيصية ومرئية أصلية تعتمد على `ggplot2` لـ `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — التخطيط التشخيصي وإعداد التقارير الموحدة لـ GOF المتوافق مع ISoP عبر Monolix وNONMEM و`nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — مخططات تشخيصية موحدة وجاهزة للنشر وملائمة للقياسات الدوائية.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — محرك VPC سريع `data.table` يدعم VPCs المحذوفة/بدون سلة (AQR/LOESS) وpcVPC والرقابة على BLQ.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — حزمة R مرنة لإجراء فحوصات تنبؤية بصرية مستمرة وفئوية ومن وقت لآخر عبر الأنظمة الأساسية.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — الفحص التنبئي الخلفي القائم على المحاكاة (PPC) لتقييم نماذج PopPK/PD عبر مقاييس التعرض NCA.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — مؤامرات الغابات المتغيرة الآلية مع عدم اليقين مباشرة من مخرجات NONMEM `.cov` أو PsN bootstrap أو SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — يُنشئ قطع غابات ذات تأثير متغير قابل للتخصيص مباشرةً من معلمات النموذج وعمليات المحاكاة `mrgsolve`.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — حزمة R وتطبيق Shiny لإنتاج قطع غابات موحدة ذات تأثير متغير في تقارير PopPK/PD (انظر أيضًا [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — تساعد رسومات Novartis الاستكشافية (`ggplot2`) في PK/PD القابل للتكرار وتخطيط استجابة التعرض.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — منشئ جدول ملخص LaTeX للنشر والتقديم مصمم خصيصًا لتقارير القياسات الدوائية.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — يقوم بتوزيع أدلة تشغيل NONMEM ومواصفات YAML لإنشاء جداول تقدير معلمات نظيفة وجاهزة للتقرير.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — أتمتة حفظ المخططات والجداول باستخدام مسارات البرنامج النصي المصدر والطوابع الزمنية لإمكانية التتبع التنظيمي.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — امتداد تحليل حساسية المعلمة المحلية والرسومية لنماذج `mrgsolve` PK/PD وQSP.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — منشئ تقارير Microsoft Word وPowerPoint الآلي الذي يحركه YAML يناسب نموذج `nlmixr2`.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — منضدة عمل لامعة PMx معيارية تجمع بين تبادل البيانات ومحاكاة PKNCA و`rxode2` وإعداد تقارير Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — منصة لامعة تفاعلية تعمل بالطاقة `mrgsolve` لمحاكاة PopPK/PD في الوقت الفعلي واستكشاف السكان الافتراضي.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — منصة التصور النموذجي (لامعة) مع التحرير المباشر `mrgsolve` وNCA وتحليل الحساسية والتركيبة السكانية لـ NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — مولد معلوماتي آلي للقياسات الدوائية من فئة النشر من مخرجات نموذج NONMEM IRT.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — مرآة مصدر CRAN للبرامج التي يقودها Inserm لأخطاء توزيع التنبؤ الطبيعية وتشخيص نماذج التأثيرات المختلطة غير الخطية.

---

<a name="section-6"></a>

## 6. علم الأدوية السريري التنظيمي وC-QTc وتحديد الجرعة والتعرض–الاستجابة وFIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — تطبيق مراجعة الصيدلة السريرية التفاعلية التابع لإدارة الغذاء والدواء الأمريكية (FDA) يستوعب بيانات CDISC SDTM/ADaM لمراجعات PK/السلامة الآلية.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — يعمل على تبسيط نمذجة الورق الأبيض Concentration-QTc (C-QTc) من Garnett: المعالجة المسبقة، وEDA، وتركيب LME، والتشخيص.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — البرنامج التعليمي العملي القابل للتكرار لتحليل C-QTc الذي ينفذ نمذجة LME بالورق الأبيض من Garnett وتنبؤات ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — إدارة الغذاء والدواء الأمريكية الرسمية CiPA في مجموعة سلامة القلب السيليكو لحركية HERG، وBaesian Hill MCMC، وعمليات المحاكاة المحتملة للعمل.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — نماذج الانحدار اللوجستي الافتراضية (BLRM) مع اقتراض EXNEX وEWOC لتصعيد المرحلة الأولى الفردية/المركبة.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — إطار عمل موجه للكائنات لتصعيد الجرعة في المرحلة الأولى المستندة إلى النموذج بما في ذلك CRM وBLRM وتصميمات نقطة النهاية المزدوجة.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — القواعد النحوية المعيارية لتحديد قواعد إيقاف السلسلة ومحاكاة تصميمات اكتشاف الجرعة BOIN وmTPI-2 وCRM وTITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — منهجية MCP-Mod المعتمدة من الناحية التنظيمية للتخطيط والتصميم الأمثل وتحليل الاستجابة للجرعة في تجارب المرحلة الثانية.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — تصميم الفاصل الزمني الأمثل (BOIN) لتجارب المرحلة الأولى للعامل الفردي والمركب في إطار مشروع أوبتيموس.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — تعمل المرحلة الأولى/الثانية من BOIN-ET بمساعدة النموذج على تحسين الفعالية والسمية بشكل مشترك لتحديد الجرعة البيولوجية المثلى.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — مجموعة من تصميمات التجارب السريرية الافتراضية في RStan بما في ذلك CRM وTITE-CRM وEffTox المرحلة الأولى/الثانية السلسة.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — تصميمات طريقة إعادة التقييم المستمرة (CRM) ذات المعلمة الواحدة والمعلمتين ومحاكاة خصائص التشغيل.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — حزمة R التأسيسية للمرحلة الأولى من اكتشاف الجرعة عبر CRM وTime-to-Event CRM (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — أدوات نمذجة الاستجابة للجرعة الافتراضية والاحتمالية القصوى Emax مصممة خصيصًا لتحليلات نطاق الجرعة للمرحلة الثانية.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — مجموعة أدوات نمذجة التعرض والاستجابة البايزية عبر ستان لنقاط النهاية الثنائية/المستمرة ومخططات غابة القرار.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — خط أنابيب المحاكاة المنهجية الذي يوضح التحيز المربك للتعرض في تحليلات الأورام ER و TTE.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — مكتبة نماذج TGI وER للأورام المنسقة مع النقل إلى NONMEM وSBML و`rxode2` وPumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — مجموعة أدوات بايثون لتركيب منحنى نمو الورم طعم أجنبي قبل السريرية وحساب TGI% / %T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — منصة محاكاة التجارب السريرية (CTS) التي لا تعتمد على المحرك والتي تدعم كلا من الواجهتين الخلفيتين `rxode2` و`mrgsolve`.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — التصميم التجريبي الأمثل لنماذج NLME باستخدام مصفوفة معلومات فيشر (FIM) لتحسين أخذ العينات والجرعات.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — حزمة التصميم الأمثل لـ FIM السكانية التي تدعم المتغيرات المشتركة، وIOV، وتحسين Fedorov-Wynn/PSO.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — تطبيق PHUSE Shiny يلخص هوامش التعرض للسموم ذات الجرعة المتكررة والترجمة عبر الأنواع لتبرير جرعة FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — القياس التماثلي وأداة التنبؤ بمعلمات PK الفسيولوجية من الحيوان إلى الإنسان لإسقاط FIH المبكر.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — تطبيق Shiny التفاعلي للتحقق من صحة طريقة التحليل الحيوي التي تغطي الانتقائية والخطية والمثلية وLOD/LOQ.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — تطبيق ويب Python لمختبرات التحليل الحيوي الخاضعة للتنظيم لتقييم منحنيات معايرة LC-MS متعددة الأيام ومقاييس التحقق من الصحة.

---

<a name="section-7"></a>

## 7. الجرعات الدقيقة الموجهة بالنماذج (MIPD) ومراقبة مستويات الأدوية (TDM) وPTA لمضادات الميكروبات وTCI

<a name="section-7-1"></a>

### 7.1 محركات MIPD عامة والتحقق من صلاحيتها

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — محرك حوسبة Bayesian TDM/MIPD مفتوح المصدر معتمد من المستشفى مع خادم CLI وREST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — واجهة المستخدم الرسومية لسطح المكتب السريري لتفسير تركيزات الأدوية وحساب تعديلات الجرعة الفردية عبر Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — مستودع XML مفتوح لنماذج أدوية PK السكانية للأدوية ذات المؤشر العلاجي الضيق التي يستخدمها Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — روابط Python لـ `tucuxi-core` تمكن تنبؤات PK المكتوبة وتقييم TDM بأثر رجعي.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — حزمة MIPD المستندة إلى `rxode2` لتقدير MAP-Bayesian وتحسين جرعة AUC/الحوض المستهدف.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — محرك تقدير MAP-Bayesian خفيف الوزن وسريع مبني على نماذج `mrgsolve` PopPK لـ TDM السريرية.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — قوالب تطبيق R Shiny جاهزة للنشر لإنشاء حاسبات Bayesian TDM التي تعمل بالطاقة `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — محرك تقدير المعلمات MAP-Bayesian المعياري الذي يعمل مباشرة على نماذج `PKPDsim`.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — استنتاج MCMC البايزي الكامل عبر ستان / تورستن لقياس عدم اليقين الخلفي في تنبؤات الجرعات الفردية.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — معادلات الصيدلة السريرية الموحدة لوظيفة الكلى، واصفات وزن الجسم، ورياضيات PK الأساسية.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — يقيم الدقة التنبؤية والتحيز لنماذج PK/PD السكانية على مجموعات بيانات TDM التاريخية في ظل التنبؤ بايزي.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — يحاكي نقاط نهاية PK/PD السريرية ومقاييس تحقيق الهدف بموجب بروتوكولات تجربة MIPD التكيفية.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — إطار تقييم خارجي قابل للتكرار لقياس نماذج PopPK/PD المنشورة على مجموعات TDM في المستشفيات المحلية.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — الكود والمواد المصاحبة CC0 للتقييم المنشور لـ `posologyr` لتخصيص الجرعة على أساس النموذج.

<a name="section-7-2"></a>

### 7.2 حرائك وديناميكيات مضادات الميكروبات وPTA/CFR وTDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — متصفح غير متصل بالإنترنت PWA لجرعات فانكومايسين AUC باستخدام Sawchuk-Zaske، وBayesian MAP المكون من جزأين، والتنبيهات السريرية.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — تطبيق vancomycin TDM Shiny الكوري يطبق نموذج الجرعات PopPK Bayesian المكون من جزأين.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — تطبيق Shiny مفتوح المصدر لمحاكاة جرعات الفانكومايسين PopPK وأتمتة TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — مجموعة أدوات Excel/VBA المنشورة في المستشفى للجرعات التجريبية للفانكومايسين وشبه المنحرف AUC24/MIC على المستوى المزدوج.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — مونوريبو محاكي الجرعات البايزي اللامع الذي يتميز بوحدات الميروبينيم والبيبيراسيللين-تازوباكتام MIPD.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — تطبيق ويب تفاعلي سريري TDM/MIPD Shiny (جامعة برن) لجرعات فلوكلوكساسيللين الشخصية.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — سير عمل محاكاة مونت كارلو PK/PD القابل للتكرار لتقييم منطقة التجارة التفضيلية المشتركة وCFR للسيفتازيديم-أفيباكتام.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — حاسبة جرعات الحركية الدوائية لأمينوغليكوزيد غير شبه منحرف خفيفة الوزن تعتمد على المستعرض بواسطة صيدلي معرف.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — حاسبة جرعات الجنتاميسين التعليمية توضح قواعد الجرعات الدوائية السريرية وفحوصات السلامة.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — مستودع نموذج ريفامبيسين PopPK مفتوح المصدر ومحاكي جرعات لامع تفاعلي `mrgsolve`.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — بيئات المحاكاة المتوافقة مع صالة الألعاب الرياضية تعمل على نمذجة تحقيق هدف PK/PD للمضادات الحيوية والديناميات البكتيرية.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — محاكاة مضادات الميكروبات في المستشفيات التعليمية مع مخططات وقت التركيز ومؤشرات PK/PD مثل AUC/MIC والوقت فوق MIC.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — كود دراسة مونت كارلو لتقييم تقدير المساحة تحت المنحنى للفانكومايسين البايزي مع المرضى الافتراضيين والتنفيذ المرجعي لنموذج جوتي.

<a name="section-7-3"></a>

### 7.3 مثبطات المناعة والأدوية ذات المؤشر العلاجي الضيق والحاسبات السريرية

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — `mapbayr` تطبيق لامع يعمل بالطاقة لجرعات دقيقة مستنيرة من بوسولفان لدى مرضى HSCT عند الأطفال.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — التنبؤ بايزي ومحاكاة الجرعات التكيفية لعلاج صيانة إينفليإكسيمب في مرض التهاب الأمعاء (انظر أيضًا [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — تقدير تركيزات بلازما الديجوكسين وحالة النطاق العلاجي من المتغيرات الفسيولوجية وتاريخ الجرعات.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — مجموعة شاملة من الآلات الحاسبة لصيدلية المستشفى تغطي المنطقة تحت المنحنى للفانكومايسين والأمينوجليكوزيدات والفينيتوين والهيبارين وNICU TPN.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — حاسبة الجرعات المعتمدة على الوزن للأطفال من جانب العميل (ملغ ومل) تعتمد على إرشادات NZF.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — جهاز محاكاة تدريب ICU CRRT تفاعلي مع مراقبة أجزاء الترشيح في الوقت الفعلي وآلة حاسبة مدمجة لجرعات الأدوية.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — دعم القرار السريري الكامل، تطبيق ويب يجمع جرعات الوزن المعدلة للكلى وآلات حاسبة لمعدل التسريب الوريدي.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — نظام الفحص التلقائي للوصفات الطبية السريرية مفتوح المصدر (PASS) مع تنبيهات متدرجة وفحوصات DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — مجموعة من 24 أداة صيدلية سريرية تعتمد على المتصفح للصيادلة اليابانيين، بما في ذلك الآلات الحاسبة لجرعات الكلى.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — الحساب الآلي للجرعات المكافئة من الأدوية ذات المؤثرات العقلية باستخدام معايير الطب النفسي اليابانية.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — SPA من جانب العميل لإجراء حسابات الحركية الدوائية ثنائية الأسية ومقارنات منحنى Plotly متعدد الأنظمة.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — مرجع الطب المصري ثنائي اللغة مع جرعة الأطفال وأدوات التفاعل الدوائي.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — تطبيق تعليمي للرعاية الحرجة لمقارنة تقديرات وظائف الكلى واستكشاف تعديلات الجرعة الكلوية لأدوية مختارة.

<a name="section-7-4"></a>

### 7.4 التخدير بالتسريب الموجه بالتركيز وعلاج فرط جرعة الأفيونات وPK/PD للغلوكوز والإنسولين

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — مكتبة Python مفتوحة المصدر لنمذجة TIVA/TCI PK/PD (Schnider وMarsh وMinto وEleveld وGepts) وصيغ LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — محاكاة PWA غير المتصلة بالإنترنت لـ TCI/TIVA للبروبوفول والريميفنتانيل مع نمذجة تفاعل PD المزدوج للدواء.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — محاكاة PK/PD للتخدير متعدد الأدوية (BIS، MAP، النتاج القلبي) تعمل كمعيار للتحكم في الحلقة المغلقة/RL.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — نموذج محاكاة استجابة المريض TIVA الشامل لأربعة أدوية، ومضخات TCI، والضغط الجراحي، وديناميكيات السوائل.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — تنفيذ خوارزميات معدل ضخ TCI وتحديث بايزي مغلق الحلقة للبروبوفول والريميفنتانيل PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — محاكاة PK متعددة الأجزاء من Python تحسب معدلات ضخ مضخة TCI ومنحنيات البلازما مقابل موقع التأثير.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — محاكي PK/PD وTCI المخدر القائم على المستعرض والمكون من 3 أقسام غير متصل بالإنترنت مع نطاقات التباين وتنبؤ BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — محاكاة PWA غير المتصلة بالإنترنت لـ rocuronium PK والحصار العصبي العضلي (TOF) عبر 5 نماذج سريرية تم التحقق من صحتها.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — محاكي TCI في موقع التأثير لـ remimazolam الذي ينفذ نموذج Masui (2022) PK مع تصدير CSV.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — محاكاة تفاعلية لموقع تأثير البروبوفول TCI مبنية على إطار عمل Eleveld (2018) PK/PD.
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — العرض التجريبي التفاعلي لمحاكاة الحرائك الدوائية للتسريب FastAPI + Svelte IV ("Dr. Dosis") مع تصور المضخة.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — نموذج PK/PD الآلي لإدارة الغذاء والدواء الأمريكية (FDA) يحاكي اكتئاب الجهاز التنفسي الناجم عن المواد الأفيونية وأنظمة إنقاذ النالوكسون.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — تقوم مكتبة C# وواجهة برمجة التطبيقات (API) بتحليل إشارات الوصفات الطبية ذات النص الحر لحساب الحد الأقصى اليومي لمكافئات المورفين مليجرام (MME).
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — تنفيذ بايثون لمحاكاة UVA/Padova Type 1 لمرض السكري الجلوكوز والأنسولين PK/PD المعتمدة من إدارة الغذاء والدواء.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — يحاكي ديناميكيات التمثيل الغذائي للجلوكوز والأنسولين البشري والأنسولين PK لاختبار البنكرياس الاصطناعي ذي الحلقة المغلقة.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — تحديد معلمات UVA/Padova الجلوكوز والأنسولين PK/PD الشخصية والتنبؤ بها من سجلات المراقبة المستمرة للغلوكوز والمضخة.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — تدريس محاكاة اقتران البروبوفول والريميفنتانيل PK/PD لنموذج الدورة الدموية Windkessel لتصور ضغط الدم وBIS أثناء تحريض التخدير.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — جهاز محاكاة أبحاث Remimazolam TCI الذي ينفذ نموذج Eleveld، بما في ذلك BIS المتوقعة وMOAA/S وتأثيرات المستقلب النشط.

<a name="section-7-5"></a>

### 7.5 التتبع متعدد الحجيرات والمعايرة الديناميكية

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — جهاز تعقب PK للخصوصية يضم 4 أجهزة تقدير لمعايرة مستوى الدم (MAP، EKF، OU-Kalman) وتكامل MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — يقوم محرك Swift PK الأصلي بتنفيذ حركية المستودع ثلاثية الأقسام وثنائية الطور ونماذج امتصاص متعددة المسارات.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — يدعم متتبع Web PK حركية التقليب، وامتصاص سلسلة مكونة من 3 أقسام، ومعايرة Bayesian/EKF.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — محاكي ويب محلي متعدد اللغات لمنحنيات وقت التركيز المكونة من 3 أقسام في الوقت الفعلي وتصور الجامعة الأمريكية بالقاهرة.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — مجموعة أدوات Flutter غير المتصلة بالإنترنت عبر الأنظمة الأساسية مع محاكاة منحنى PK للتراكب متعدد الأجزاء والجدول الزمني للجرعات.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — محاكاة المتصفح من جانب العميل لاستراديول PK المكون من 3 أقسام واستدلال بايزي في ظل أنظمة الجرعات التعسفية.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — محاكي سطح مكتب Windows لملفات تعريف وقت التركيز ضمن جداول وتركيبات مختلفة لجرعات الهرمونات والببتيد.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — دفاتر ملاحظات استكشافية تجمع بين الإشارات التي يمكن ارتداؤها وPK المبسطة لتقدير عدم التطابق بين الطلب الفسيولوجي والتعرض للأدوية.

---

<a name="section-8"></a>

## 8. نمذجة PBPK وIVIVE والتداخلات الدوائية والفئات الخاصة

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — منصة رائدة مفتوحة المصدر لنمذجة PBPK لكامل الجسم مع علم وظائف الأعضاء للبالغين والأطفال والمجموعات السكانية الخاصة.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — المحاكاة الحيوية متعددة النطاقات وأداة QSP/PBPK الميكانيكية المكملة لـ PK-Sim لشبكات التفاعل المخصصة.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — المحرك الحسابي الأساسي وهياكل البيانات ونواة المحاكاة المشتركة عبر مجموعة OSP.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — واجهة R برمجية لمحاكاة مجموعة PK-Sim/MoBi مقطوعة الرأس، وعمليات مسح المعلمات، وإعداد التقارير.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — واجهة MATLAB برمجية لمحاكاة الدُفعات وتحديد المعلمات لنماذج PK-Sim وMoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — أتمتة سير عمل التأهيل الموحد والتشخيصات والتقارير التنظيمية لنماذج OSP PBPK/QSP.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — تقدير المعلمات البرمجية وتحسينها وتحليل عدم اليقين لنماذج PK-Sim وMoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — إطار تصور R كائني التوجه (`tlf`) للجداول والقوائم وأرقام التأهيل الموحدة.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — حزمة المرافق المشتركة التي توفر إجراءات التحقق من الصحة والتحقق من النوع والمساعد عبر حزم OSP R.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — مكتبة تمت مراجعتها من قبل النظراء لنماذج مواد PBPK مفتوحة المصدر المؤهلة وتقارير التقييم.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — يقوم المستودع المركزي بالتجميع التلقائي لتقارير تأهيل PBPK على مستوى النظام الأساسي (DDIs، وطب الأطفال، والناقلون).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — خطة تأهيل PBPK من الدرجة التنظيمية ومجموعات البيانات التي تقيم التفاعلات الدوائية بين الأدوية والعقاقير بوساطة CYP3A4.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — حزمة مؤهلات OSP الرسمية للتحقق من صحة قياس الأطفال وتكوين إنزيم CYP3A4 من الرضع إلى المراهقين.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — نموذج PBPK لكامل الجسم وتقرير تقييم للفانكومايسين مع التركيز على تصفية الكلى بوساطة GFR.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — تم التحقق من صحة نموذج PBPK لكامل الجسم من voriconazole الذي يلتقط التمثيل الغذائي غير الخطي وتأثيرات CYP2C19 / CYP3A4.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — نمذجة PBPK لكامل الجسم للتفاعلات الجينية الدوائية الحرجة سريريًا بين فوريكونازول وتاكروليموس.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — إطار PBPK للحمل لكامل الجسم يتضمن فسيولوجيا الحمل ونقل المشيمة بين الأم والجنين.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — اللبنات الأساسية للرضاعة PBPK لمحاكاة نقل الدواء إلى حليب الثدي والتعرض الجهازي للرضع.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — مستودع نماذج PBPK وDDI/DDGI الذي تمت مراجعته من قبل النظراء والذي تحتفظ به جامعة سارلاند.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — يدمج تقدير معلمات SAEM NLME مع نماذج PBPK/QSP لكامل الجسم من OSP Suite.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — حزمة سير عمل R موحدة لإدارة مشاريع OSP Suite PBPK/QSP متعددة السيناريوهات عبر قوالب Excel.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — البرامج النصية الرسمية لـ Certara R للتحكم برمجيًا في Simcyp Simulator وتحليل مخرجات PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — سير عمل R عالي الإنتاجية (`SimRFlow`) يستعلم عن خصائص ChEMBL/PubChem لتشغيل دفعة Simcyp PBPK.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — حزمة الحركية السمية عالية الإنتاجية (`httk`) لنمذجة PBPK العامة، ومعاملات التقسيم، وIVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — منصة لامعة تفاعلية (`PLETHEM`) تدمج `httk` و`deSolve` لقياس الجرعات العالية الإنتاجية PBPK وIVIVE وقياس الجرعات العكسية.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — ينفذ ويقيس طرق معامل تقسيم الأنسجة ($K_p$) (Rodgers & Rowland، Berezhkovskiy، إلخ) في `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — يوفر مستودع ورش العمل التدريب العملي على قوالب التعليمات البرمجية `mrgsolve` ودراسات الحالة لكامل الجسم PBPK وQSP.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — الكود المصاحب لنمذجة `mrgsolve` PBPK/QSP بما في ذلك النصوص البرمجية الشفافة لحساب Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — سير عمل نمذجة PBPK الهرمي مفتوح المصدر باستخدام Julia (Turing.jl)، وStan/Torsten، وR.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — نموذج PBPK مفتوح المصدر لكامل الجسم (PBPKedu) مكتوب بشفافية في `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — إطار محاكاة وإعداد تقارير Python مبني على `libRoadRunner` لنماذج SBML PBPK القابلة للتكرار.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — نموذج SBML PBPK لكامل الجسم من الجليميبيريد يصمم بشكل واضح القصور الكلوي وتليف الكبد وعلم الوراثة CYP2C9.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — نموذج PBPK/PD SBML المقترن للداباجليفلوزين الذي يقيم اختلال الكبد الكلوي وإفراز الجلوكوز في البول.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — نموذج PBPK ثنائي Python / R عن طريق الفم يلتقط عملية التمثيل الغذائي الكبدي للمرور الأول وحساسية ربط البروتين ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — يعمل سير عمل MathWorks الرسمي على سد واصفات Python/RDKit مع MATLAB SimBiology لمحاكاة الامتصاص عن طريق الفم.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — نموذج MATLAB SimBiology/SBML PBPK لكامل الجسم للمستحضرات الصيدلانية الإشعاعية التي تستهدف PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — أداة النمذجة الفسيولوجية / PBPK الأكاديمية القائمة على R لمحاكاة DDIs الأيضية والنقل.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — تحليل الحساسية العالمية المدرك للارتباط لنماذج PK-Sim وMoBi، بما في ذلك نقاط نهاية PK العددية وملفات تعريف التركيز والوقت الكاملة.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — يبني نماذج PBPK/PD المعيارية لكامل الجسم في SBML من خلال الجمع بين علم وظائف الأعضاء المشترك والمكونات الخاصة بالمركب.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — سير عمل PBBM الشفهي الذي يربط تقييم الذوبان، ونماذج الذوبان في المختبر ومحاكاة PBPK، مع مثال حقيقي.

---

<a name="section-9"></a>

## 9. الأدوية البيولوجية وTMDD وADC وCAR-T والاستمناع وQSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — نماذج البيولوجيا ذات الكود الأول/mAb PBPK لكامل الجسم مع إعادة تدوير FcRn والأوعية اللمفاوية في Julia وR.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — نموذج PBPK لكامل الجسم لمركب الأجسام المضادة والأدوية (ADC) BAY-794620 الذي يلتقط التصرف الجزيئي.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — النمذجة الآلية لمعايير الربط، وPK، وإمكانية التعريف، والتحكم الأمثل لمشتركي الخلايا التائية ثنائية الخصوصية (TCEs).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — نموذج PBPK متعدد المقاييس لعلاج السرطان BiTE المشفر بـ mRNA والذي يلتقط الاتجار والترجمة والأجسام المضادة PK.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — إطار عمل SimBiology PBPK لتوصيل الجسيمات الدهنية النانوية (LNP) وعلاجات الأجسام المضادة المشفرة بالـ mRNA.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — منصة اكتشاف circRNA ذات العينات الصغيرة التي تتميز بأول نموذج circRNA PK آلي مكون من 6 أقسام (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — نموذج محاكاة PDE مقترن ثلاثي الأبعاد الزماني المكاني لاستنفاد CAR-T وهروب المستضد ونقص الأكسجة في الأورام الصلبة.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — خط أنابيب Pure-Python ODE لحركية قتل هدف المستجيب CAR-T، واستنفاد الخلايا التائية، والتنبؤ بالاستجابة.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — منصة عالية الأداء تعتمد على الوكيل لنمذجة الاتجار بـ CAR-T والتسلل وقتل الأورام العضوية.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — أداة آلية تابعة لإدارة الغذاء والدواء الأمريكية تتنبأ بتكاثر الخلايا التائية خارج الجسم الحي ومخاطر مناعة MHC-II/ADA للبيولوجيا.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — مجموعة جوليا مفتوحة المصدر تعيد بناء نماذج حركية الخلايا PK/PD وQSP وCAR-T المنشورة والتحقق من صحتها.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — تعمل مجموعة أدوات BMS MATLAB على توحيد سير عمل SimBiology QSP وتحليل الحساسية العالمية ومعايرة VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — يتيح تطبيق Genentech SimBiology GUI إمكانية معايرة نموذج QSP القابل للتكرار وتوليد السكان الافتراضيين والتشخيصات.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — إطار العمل السكاني الافتراضي لشركة Pfizer QSP مع أخذ عينات من Metropolis-Hastings ومعايرة فعالية علاج الأورام الطولية.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — منصة QSP الآلية متعددة النطاق لعلم الأورام المناعية تعمل على نمذجة التفاعلات المناعية للورم وعلاجات نقاط التفتيش.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — مكتبة حلول ODE الصلبة المُسرّعة بواسطة وحدة معالجة الرسومات من NVIDIA BioNeMo لإجراء عمليات محاكاة QSP VPop فائقة السرعة وواسعة النطاق.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — تعمل شبكة التفاعل الرمزي (DSL) على تجميع نماذج QSP الميكانيكية في حلول ODE/SDE/قفز عالية الأداء.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — إطار عمل Python القائم على القواعد للإشارات البيوكيميائية المعيارية ونماذج QSP التي تولد شبكات التفاعل وODEs.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — تجمع بيولوجيا أنظمة Python وبيئة QSP بين تعريفات نماذج الأنتيمون ومحاكاة libRoadRunner SBML.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — محاكي المسار المعقد مفتوح المصدر يدعم المحاكاة الحتمية/العشوائية وتقدير المعلمات لـ SBML QSP.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — يقوم مترجم COSBI وجامعة ترينتو بترجمة نماذج MATLAB العلمية إلى لغة C المحسنة لعمليات محاكاة QSP المتكررة.

---

<a name="section-10"></a>

## 10. الذكاء الاصطناعي وML وSciML وRL في علم الأدوية السريري والقياسات الدوائية

<a name="section-10-1"></a>

### 10.1 وكلاء LLM وMCP وRAG واستخراج المعرفة

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — منصة وكيلة مفتوحة المصدر تعرض وظائف القياسات الدوائية R مثل REST APIs وخادم MCP لمجالات LLM.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — يدمج Claude Code في سير عمل القياسات الدوائية لتحليل PK للسكان وبرمجته باستخدام الذكاء الاصطناعي.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — خادم MCP لـ RStudio IDE يسمح لوكلاء LLM بتشغيل نصوص R الدوائية والتقاط المخططات التشخيصية.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — تم تطوير المكتبة المنسقة لتدفقات التحكم NONMEM PopPK/PD وتصحيح أخطائها بالاشتراك مع LLMs كمعيار للترميز.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — مجموعة وكلاء LLM مفتوحة المصدر (بما في ذلك Talk2BioModels) للاستعلام عن نماذج علم صيدلة الأنظمة ومحاكاتها.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — خادم MCP يربط وكلاء LLM مباشرة بملصقات الأدوية المفتوحة FDA و FAERS و Orange Book و Purple Book.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — يقوم مساعد RAG المحلي بفهرسة الوثائق الفنية لـ PK-Sim وMoBi والعناصر الأساسية لاستكشاف أخطاء PBPK وإصلاحها.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — يقوم خادم Python MCP القياسي بتغليف خوارزميات PK متعددة الأجزاء لتسجيل جرعات وكيل الذكاء الاصطناعي والاستعلامات.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — يساعد البرنامج الإضافي Claude Code علماء الصيدلة السريريين في صياغة بروتوكولات المرحلة الأولى (FIH وSAD/MAD وDDI) وICFs.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — وقت تشغيل وكيل LangGraph لـ DDI المبني على الأدلة، وعلم الصيدلة الجيني (PGx)، وADR، وذكاء تصنيف إدارة الغذاء والدواء.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — خطوط أنابيب لاستخراج المعرفة، وضبط ماجستير إدارة الأعمال، ووضع معايير للتنبؤ بالتفاعل بين الدواء والدواء (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — يقوم تطبيق Hybrid RAG بتحليل ملصقات الأدوية الرسمية لإدارة الغذاء والدواء (FDA) والإحالة المرجعية لإشارات FAERS من أجل الأسئلة والأجوبة المتعلقة بالسلامة السريرية.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — يقوم وكيل RAG المستقل لـ LangGraph + ChromaDB بالإسناد الترافقي إلى تسميات FDA وPubMed وإرشادات لاستعلامات DDI.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — نظام LLM متعدد الوكلاء المعزز بـ RAG من Genentech يستفسر عن قواعد المعرفة الطبية الحيوية لاستدلال الملكية الجزيئية.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — يقوم مُصنف النص الثنائي NLP/ML تلقائيًا بفحص الأدبيات الطبية الحيوية لدراسات معلمات PK في الجسم الحي.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — يقوم بتوزيع حزمة PMDA اليابانية الرسمية بإدراج ملفات XML لاستخراج معلمات PK ورسم منحنيات التركيز المقدرة.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — خط أنابيب تعدين النصوص بمساعدة LLM يعمل على توحيد بيانات PK متعددة المصادر (> 1000 دواء) مع نماذج التنبؤ بنصف العمر.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — توفر واجهة برمجة تطبيقات اليقظة الدوائية REST فحصًا للوصفات الطبية وتحليل التفاعل بين الأدوية والعقاقير PK.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — LLM متعدد الوسائط في مجال الطب الحيوي وإطار عمل الوكيل يتميز بتنبؤ ADMET المدمج وأدوات تحليل DDI.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — عامل تصميم الأدوية باللغة الطبيعية الذي يدمج ADMET-AI من أجل التصفية والامتصاص والتمثيل الغذائي وفحص السمية.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — تطبيع أسماء الأدوية باستخدام RxNorm واستخراج أدلة التفاعل من ملصقات الأدوية الخاصة بإدارة الغذاء والدواء، باستخدام [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — مشروع تدريسي بجامعة باري يجمع بين ميزات علم وجود ChEBI والغابات العشوائية لتصنيف شدة التفاعل بين الأدوية.

<a name="section-10-2"></a>

### 10.2 PINN والمعادلات التفاضلية العصبية وUDE وSciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — يطبق ODEs العصبية على التنبؤ السريري لـ PK عبر أنظمة الجرعات غير المرئية، والتي يتم قياسها مقابل NLME وLSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — قاعدة بيانات ODE العصبية للتنبؤ بوقت تركيز PK الطولي مع المتغيرات المشتركة للمريض.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — إطار عمل ODE عصبي قابل للتفسير مع أوزان مدربة مسبقًا للتنبؤ بمنحنيات PK المستندة إلى البيانات والقابلة للتعميم.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — خط أنابيب PMx للسكان من طرف إلى طرف يجمع بين المحولات و ODEs العصبية والتأثيرات العشوائية VAE مع VPCs.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — نماذج المقصورة العميقة التي تجمع بين قيود ODE المجزأة والشبكات العصبية للتعلم المتغير.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — ورشة عمل PAGE الرسمية توضح تقنية DeepPumas (DeepNLME) التي تقوم بدمج ODEs وUDEs العصبية في نماذج PopPK/PD.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — يقوم مستودع Fraunhofer SCAI بمقارنة SciML مع PopPK الميكانيكي وML الكلاسيكي للتنبؤ بـ PK للأورام.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — الشبكات العصبية المستنيرة بنموذج المقصورة (PINNs/fPINNs) تلتقط الانتشار الشاذ وPK/PD المتغير بمرور الوقت.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — معيار الشبكة العصبية المستنيرة بالفيزياء (CMT-PINN) المجزأة المفتوحة والقابلة للتكرار على بيانات PK العامة في الجسم الحي.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — يعمل على تسريع معايرة السكان الافتراضية لـ QSP من خلال اقتران استدلال NLME بنماذج ML البديلة.

<a name="section-10-3"></a>

### 10.3 التعلم المعزز والعميق للجرعات الدقيقة ومراقبة مستويات الأدوية

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — تم تدريب RL العميق (`smdbcq`) دون اتصال بالإنترنت على بيانات تجربة COMBINE-AF لتحسين جرعات الوارفارين المتسلسلة.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — قطاع الطرق متعدد الأذرع السياقي (Linear-UCB) RL لجرعات الوارفارين الفردية مع السمات السريرية والنمط الوراثي.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — نصوص التعلم الآلي تتنبأ بجرعات صيانة الوارفارين المستقرة باستخدام المتغيرات الدوائية والسريرية.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — يدمج PBPK السكاني مع التعلم المعزز لتحسين جرعات البينازبريل في الأفواج التي تعاني من اختلال كلوي.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — يقترن جهاز محاكاة PDE للورم ثلاثي الأبعاد مع Gymnasium/SB3 من أجل RL العميق الموجه بالفيزياء لجرعات العلاج الكيميائي الشخصية.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — الشبكة العصبية المتكررة (PK-RNN-V) تستفيد من جرعات السجل الصحي الإلكتروني الطولي/سجلات المختبر للتنبؤ بفانكومايسين TDM.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — الانحدار الذاتي الهجين RNN + رأس PK الميكانيكي المكون من جزأين (PKRNN-2CM) للتنبؤ بالفانكومايسين القابل للتفسير.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — خط أنابيب ML مع إمكانية شرح SHAP للتنبؤ بجرعات الفانكومايسين الأولية لتحقيق الهدف AUC (400-600 مجم · ساعة / لتر).
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — اهتمام شامل/خط أنابيب LSTM مدرك للوقت مع زيادة البيانات الاصطناعية للتنبؤ بحوض التاكروليموس.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — خط أنابيب التعلم العميق المعياري GRU وتطبيق Streamlit للتنبؤ بحوض التاكروليموس وتعديلات الجرعة.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — تتنبأ الشبكة العصبية المتكررة بمسارات زمن الثرومبوبلاستين الجزئي (aPTT) أثناء العلاج بالهيبارين الوريدي.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — كود مصاحب للورق يقارن أساليب التعلم الآلي ومخطط قياسات Pmetrics لتقدير جرعة دابتوميسين الأولية.

<a name="section-10-4"></a>

### 10.4 أتمتة القياسات الدوائية والمتغيرات المصاحبة بالتعلم الآلي والبيانات الاصطناعية

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — أتمتة الاختيار الهيكلي والمتغير المشترك لـ NONMEM/NLME PopPK/PD باستخدام GA وRF وGBRT وعمليات Gaussian وPSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — يعمل إطار عمل CPT:PSP AutoML من Genentech على تبسيط النمذجة الشاملة وإمكانية التفسير لعلم الصيدلة السريرية.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — يطبق قيم SHAP على نماذج ML لاستنتاج الأشكال الوظيفية الرياضية المثالية للمتغيرات المشتركة للمريض في نمذجة PK.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — يستخدم اختيار الميزات العصبية Stochastic Gates القابلة للتمييز لأتمتة وتسريع فحص المتغيرات المشتركة PopPK.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — نموذج الانحدار الرمزي العصبي لاكتشاف بنية المتغير الدوائي الآلي.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — معايير ML مقابل PMx / GWAS التقليدية من أجل احتساب واختيار المتغير المشترك SNP عالي الأبعاد في PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — يقوم بتقييم مولدات بيانات المرضى الاصطناعية التي تحافظ على الخصوصية (Avatar، VAE، CTGAN) لمجموعات الصيدلة السريرية.

<a name="section-10-5"></a>

### 10.5 التنبؤ بالحرائك الدوائية البشرية وADME بالتعلم الآلي والعميق

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — إطار عمل نوفارتيس للتعلم العميق يتنبأ بملامح زمن تركيز البلازما الكاملة وPK المجزأ من SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — خط أنابيب ML ذو مرحلتين يجمع بين الواصفات الكيميائية وPK الحيواني المتوقع للتنبؤ بـ CL وVdss وt1/2 وfu البشري.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — تم تدريب منصة GNN السريعة المستندة إلى Chemprop على معايير TDC التي تتنبأ بأكثر من 40 خاصية ADMET وPK على نطاق واسع.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — إطار التعلم العميق متعدد الوسائط مع الاهتمام المتبادل للبنية التحتية للتنبؤ بـ PK البشري عن طريق الفم (CL/F، Vz/F، t1/2، AUC، F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — يجمع بين GNNs (Chemprop/D-MPNN) ومجموعة ML مع سير عمل PBPK للتنبؤ بـ PK للجزيء الصغير البشري.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — أشجار القرار المعززة بالتدرج تتنبأ بمعلمات IV PK البشرية (CL، Vd، t1/2، MRT، fu) من 1352 مركبًا.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — يُثري نماذج الأساس الجزيئي من خلال التعلم متعدد المهام الموجه بواسطة ADME PK.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — يدمج الحد الأدنى من PBPK/TMDD مع مصنفات ML المستندة إلى الأشجار لتقييم الصيدلة المستهدفة المبكرة لـ mAb وجدوى PK/PD.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — إطار عمل نمذجة PBPK بمساعدة الذكاء الاصطناعي يتنبأ بتسليم ورم الجسيمات النانوية والحركية الدوائية للأنسجة.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — الكود القياسي الصناعي لشركة Biogen ومجموعات البيانات للتحقق المحتمل من ML/DL على نقاط نهاية ADME في المختبر.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — بنيات تعلم الآلة وخطوط الأنابيب للعلوم المفتوحة والقابلة للتطوير للتنبؤ بنقطة النهاية ADMET وDMPK القابلة للتكرار.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — تم تدريب GNN متعدد المهام على ChEMBL للتنبؤ بالتثبيط عبر 5 أشكال إسوية CYP450 رئيسية لفحص مسؤولية DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — يدمج مجموعة بيانات Lombardo human IV PK مع خطوط أنابيب نمذجة QSP/PK لتصميم الأدوية التوليدية.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — دفاتر ملاحظات بحثية لجامعة شهيد بهشتي للعلوم الطبية تقدر نسبة البلازما غير المرتبطة من الواصفات الجزيئية وبصمات الأصابع.

---

<a name="section-11"></a>

## 11. بيانات الحرائك الدوائية السريرية المفتوحة والمعايير المرجعية والأدلة

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — تعمل قاعدة بيانات FAIR المفتوحة للحركية الدوائية (PK-DB) على تنظيم منحنيات PK السريرية والأنماط الجينية وضعف الأعضاء عبر واجهة برمجة التطبيقات (API).
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — ملفات تعريف وقت تركيز PK السريرية الرقمية المنسقة ومجموعات بيانات DDI من الأدبيات الخاصة بتأهيل PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — مجموعات البيانات المعيارية القياسية والبرنامج التعليمي PopPK/PD (البلعة/التسريب 1 و2 مقصورة) لـ `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — مجموعات بيانات حركية دوائية وديناميكية دوائية جاهزة للاستخدام لقياس الأداء والتعليم في M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — مجموعات بيانات PK أحادية/متعددة الجرعة حقيقية ومحاكية تم تصميمها للتحقق من صحة تطبيقات برامج NCA وPK.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — مجموعات البيانات القياسية ADME/PK الجاهزة للذكاء الاصطناعي (CL، t1/2، Caco-2، PPB، CYP) مع تقسيمات السقالة ولوحات المتصدرين.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — مجموعة معايير الملكية ADMET وPK النظيفة والمستخرجة من LLM والتي تغطي الامتصاص وPPB وBBB وCYP والتخليص.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — الدليل الذي يحتفظ به ISoP لبرامج الجامعة والمجلات والمؤتمرات والبرامج التعليمية والكتب المدرسية الخاصة بالقياسات الدوائية.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — قائمة مجتمعية منسقة بأبحاث الذكاء الاصطناعي/تعلم الآلة والأدوات والموارد الخاصة بالقياسات الدوائية وPBPK وQSP.

---

<a name="section-12"></a>

## 12. كتب تعليمية مفتوحة وورش عمل متعددة اللغات

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — برنامج تعليمي مفتوح رسمي من PumasAI يغطي إعداد PK السريري، وNCA المتوافق مع FDA/EMA، وسير عمل البيانات المستمرة في Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — الكتب المدرسية الكورية مفتوحة المصدر لتدريس NCA العملي وتقييم التكافؤ الحيوي في R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — كود تعليمي يوضح خوارزميات تقدير NLME (FO/FOCE/FOCE-I) التي تربط R وNONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — مستودع مصاحب للحركية الدوائية مع R مع نصوص قابلة للتكرار وتطبيق vancomycin TDM Shiny.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — مستودع مصاحب للقياسات الدوائية مع NONMEM وR مع تدفقات التحكم NONMEM التي تم التحقق منها ورمز R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — ورشة عمل PIPET للقياسات الدوائية للمبتدئين والتي تغطي ترميز NONMEM، وإعداد مجموعة البيانات، والمتغيرات المشتركة، وربط PK-PD.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — كتاب مدرسي مفتوح يشرح ADME، والتخليص، والتوزيع، وNCA، وPK المجزأ لتطوير الأدوية.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — تجميع على شبكة الإنترنت للمبادئ التوجيهية التنظيمية للحركية الدوائية للسكان في كوريا MFDS وممارسات التحقق من الصحة.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — توضح مشاريع Capstone كيفية تحويل نماذج QSP ODE الميكانيكية إلى لوحات معلومات R Shiny التفاعلية.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — دورة Jupyter Notebook التفاعلية على مستوى الجامعة والتي تغطي PK وPBPK وتحسين الجرعات.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — دروس R منظمة لتحليل بيانات الصيدلة السريرية والقياسات الدوائية من جامعة سارلاند.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — تطبيق ويب تعليمي باللغة الفرنسية لتعلم وحساب مفاهيم الحرائك الدوائية الأساسية.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — كتاب الموارد التعليمية المفتوحة باللغة البرتغالية يغطي الرياضيات الصيدلانية، والتخفيف، والتكافؤ الحيوي، والحركية الدوائية الحسابية.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — دورات ENSAI الدراسية باستخدام مواد فرنسية وأمثلة عملية لنمذجة PK/PD ذات التأثيرات المختلطة غير الخطية.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — كتاب المعادلات التفاضلية باللغة الإسبانية مع تمرين الجرعات الدوائية في جوليا.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — جهاز محاكاة تعليمي تفاعلي مكون من حجرة واحدة يقارن جرعات البلعة عن طريق الفم والوريد، والجرعات المتكررة والتباين بين الأفراد.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — تطبيق تعليمي لامع لجامعة سارلاند لمحاكاة الحركية الدوائية البسيطة.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — ورشة عمل يابانية `nlmixr2` و`rxode2` تغطي اختيار المقصورة والمتغيرات المشتركة والتشخيصات باستخدام بيانات PK المحاكاة للأجسام المضادة وحيدة النسيلة.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — محاكاة لامعة تعليمية ثنائية اللغة لـ PK الخطي المكون من حجرة واحدة.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — جهاز محاكاة تعليم التباين بالأشعة المقطعية ثنائي اللغة باستخدام نموذج Bae المجزأ لكامل الجسم لرسم منحنيات تعزيز الأوعية الدموية والأعضاء.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — محاكاة البحث والتدريس باللغة الروسية مع مكون PK لتتبع الاستيعاب والتخلص والتركيز.

---

## إخلاء المسؤولية

هذا الدليل مجموعة شخصية مستقلة من مستودعات GitHub العامة مفتوحة المصدر، أُعدّت لأغراض المعلومات والتعليم. تعكس الاختيارات والآراء وجهة نظر المؤلف وحده، ولا تمثل جهة عمله أو أي مؤسسة ينتسب إليها. إدراج أي مستودع لا يعني اعتماد برنامج أو مورّد أو طريقة سريرية لتحديد الجرعة، ولا يثبت صلاحيتها أو يوصي بها، ولا يشكل مشورة طبية أو تنظيمية. على المستخدم مراجعة الترخيص وحالة التحقق من الصلاحية والامتثال للمتطلبات التنظيمية قبل الاستخدام.
