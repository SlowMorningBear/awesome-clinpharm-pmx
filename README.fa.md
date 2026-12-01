# منابع فارماکوکینتیک بالینی و فارماکومتریکس (ClinPharm و PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Deutsch](README.de.md) | [Русский](README.ru.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | **فارسی**

> فهرستی چندزبانه از **۳۷۰ مخزن متن‌باز GitHub** دربارهٔ فارماکوکینتیک بالینی، فارماکومتریکس و کاربرد هوش مصنوعی در این حوزه‌ها. این فهرست ابزارها، کدهای پژوهشی، مجموعه‌داده‌ها و مطالب آموزشی را گرد هم می‌آورد.

توضیحات پروژه‌ها به‌صورت ماشینی ترجمه شده‌اند.

---

## فهرست مطالب

- [1. گردش‌کارها، ویرایشگرها و هماهنگ‌سازی اجرا](#section-1)
- [2. موتورهای متن‌باز NLME و معادلات دیفرانسیل معمولی](#section-2)
- [3. آماده‌سازی داده، CDISC و کنترل کیفیت](#section-3)
- [4. تحلیل غیرمحفظه‌ای، هم‌ارزی زیستی، IVIVC و انحلال](#section-4)
- [5. تشخیص مدل، مصورسازی و گزارش‌دهی خودکار](#section-5)
- [6. فارماکولوژی بالینی مقرراتی، C-QTc، تعیین دوز، مواجهه–پاسخ و FIH](#section-6)
- [7. دوزدهی دقیق مبتنی بر مدل (MIPD)، پایش درمانی دارو (TDM)، PTA ضد‌میکروبی و TCI](#section-7)
  - [7.1 موتورهای عمومی MIPD و اعتبارسنجی](#section-7-1)
  - [7.2 PK/PD ضدمیکروبی، PTA/CFR و TDM](#section-7-2)
  - [7.3 سرکوب‌کننده‌های ایمنی، داروهای با شاخص درمانی باریک و محاسبه‌گرهای بالینی](#section-7-3)
  - [7.4 بیهوشی با TCI، درمان مصرف بیش‌ازحد اوپیوئید و PK/PD گلوکز و انسولین](#section-7-4)
  - [7.5 ردیابی چندمحفظه‌ای و کالیبراسیون پویا](#section-7-5)
- [8. PBPK، IVIVE، تداخل‌های دارویی و جمعیت‌های خاص](#section-8)
- [9. داروهای زیستی، TMDD، ADC، CAR-T، ایمنی‌زایی و QSP](#section-9)
- [10. هوش مصنوعی، ML، SciML و RL در فارماکولوژی بالینی و فارماکومتریکس](#section-10)
  - [10.1 عامل‌های LLM، MCP، RAG و استخراج دانش](#section-10-1)
  - [10.2 PINN، معادلات دیفرانسیل عصبی، UDE و SciML](#section-10-2)
  - [10.3 یادگیری تقویتی و عمیق برای دوزدهی دقیق و TDM](#section-10-3)
  - [10.4 خودکارسازی فارماکومتریکس، متغیرهای کمکی با ML و داده‌های مصنوعی](#section-10-4)
  - [10.5 پیش‌بینی PK انسانی و ADME با یادگیری ماشین و یادگیری عمیق](#section-10-5)
- [11. داده‌های باز PK بالینی، معیارهای ارزیابی و فهرست منابع](#section-11)
- [12. کتاب‌های آموزشی باز و کارگاه‌های چندزبانه](#section-12)

---

<a name="section-1"></a>

## 1. گردش‌کارها، ویرایشگرها و هماهنگ‌سازی اجرا

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — جعبه ابزار Core CLI که گردش کار NONMEM را خودکار می کند (بوت استرپ، SCM، VPC، SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — موتور اجرای CLI متقابل پلتفرم، زمان‌بندی-اگنوستیک برای اجراهای NONMEM (محلی، Slurm، SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — بسته R برای مدیریت اجرای NONMEM، ردیابی اجداد مدل، و گزارش‌های اجرا قابل تکرار.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — `bbr` را برای مدیریت، اجرا و خلاصه کردن مدل‌های فارماکومتری بیزی با استفاده از Stan و NONMEM گسترش می‌دهد.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — تجزیه‌کننده و سریال‌ساز R سطح پایین برای خواندن و ویرایش برنامه‌ای جریان‌های کنترل NONMEM.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — اسناد اعتبار سنجی نرم افزار نظارتی (طرح ها، ماتریس های ردیابی، خلاصه آزمایش) را برای بسته های R خودکار می کند.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — مدیر وابستگی CLI برای نصب و تنظیم محیط های بسته R ایزوله و تکرارپذیر.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — رابط R بدون درز برای اجرای شبیه‌سازی‌های NONMEM مستقیماً از جریان‌های کنترل تخمین موجود بدون ویرایش دستی.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — پل متقاطع موتوری که مدل‌های `nlmixr2`/`rxode2` را به NONMEM، Monolix، PKNCA، و PopED ترجمه می‌کند.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — جریان ها و خروجی های کنترل NONMEM را به مدل های `rxode2` یا `nlmixr2` تجزیه و تبدیل می کند.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — مدل های Monolix `.mlxtran` و نتایج را به اشیاء `rxode2`/`nlmixr2` وارد و ترجمه می کند.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — مدل‌های فارماکومتریک را از بلوک‌های ساختمانی R به‌طور برنامه‌ریزی می‌سازد و آن‌ها را در جریان‌های کنترل NONMEM کامپایل می‌کند.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — بسته متا و نصب‌کننده که بسته‌های فارماکومتریک R منبع باز Certara و برنامه‌های براق را متحد می‌کند.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — رابط R به سبک tidyverse قابل اسکریپت برای اجرای موتور تخمین Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — ساخت مدل Monolix، جستجوی متغیرهای آماری و ارزیابی همگرایی را از R به صورت خودکار انجام می دهد.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — RStudio را به یک محیط توسعه مدل NONMEM یکپارچه و مبتنی بر اسکریپت با گردش‌های کاری لوله‌شده تبدیل می‌کند.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — ابزارهای Fast Go CLI برای تجزیه فایل‌های خروجی NONMEM `.lst` و مدیریت ارسال‌های اجرا شده.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — رابط کاربری گرافیکی دسکتاپ PyQt6 (جایگزین Pirana) برای مرور، مقایسه و اجرای گردش‌های کاری NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — ابزارهای R برای ارسال، نظارت و مدیریت مشاغل Slurm HPC به طور مستقیم از R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — انجمن Dockerfiles برای استقرار چند نسخه NONMEM و PsN قابل تکرار.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — راه اندازی و اسکریپت های بسته بندی داکر کراس پلتفرم برای اجرای موازی NONMEM، PsN و MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — پوشش سبک R برای فراخوانی NONMEM به طور مستقیم از اسکریپت های R.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — پسوند کد VS برای فایل‌های کنترلی NONMEM با برجسته‌سازی نحو، قطعه‌ها و نکات ابزار دوزبانه CN/EN.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — برنامه افزودنی کد VS که هوشمندی زبان، تشخیص و اسناد شناور را برای NMTRAN/NONMEM ارائه می‌کند.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — پلاگین اختصاصی برجسته سازی نحو Vim/Neovim برای ویرایش جریان های کنترل NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — حالت اصلی مینیمالیستی Emacs که پشتیبانی از برجسته سازی و ویرایش نحو را برای NONMEM ارائه می دهد.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — راهنمای نصب به زبان چینی و اسکریپت های پوسته برای ابزارهای NONMEM، PsN، Pirana و R PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — اولین میز کار PopPK محلی (جایگزین Pirana) برای NONMEM+PsN با اصل و نسب مدل، تشخیص و گزارش.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — میز کار NONMEM فرانسوی زبان برای ایجاد جریان کنترل، مدیریت اجرا، نمودارهای تشخیصی، VPC و گزارش.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — بسته R دانشگاه سارلند برای راه اندازی NONMEM و بازیابی نتایج اجرا در ویندوز و لینوکس.

---

<a name="section-2"></a>

## 2. موتورهای متن‌باز NLME و معادلات دیفرانسیل معمولی

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — چارچوب R منبع باز برای مدل سازی جمعیت PK/PD NLME (FOCE-I، SAEM، nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — حل‌کننده ODE و شبیه‌ساز کارآزمایی بالینی با سرعت بالا با جدول‌های رویداد به سبک NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — کتابخانه سرپرستی شده از مدل‌های PopPK/PD و بیولوژیک/TMDD بالینی منتشر شده برای `nlmixr2` و `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — راه‌اندازی، انتخاب متغیر کمکی گام به گام، و تناسب پیش‌شرطی را به `nlmixr2` اضافه می‌کند.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — DSL مختصر برای تعیین ماتریس‌های کوواریانس بلوک مثلثی پایین (IIV/IOV) در `nlmixr2` و `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — شبیه ساز ODE سلسله مراتبی سریع C++ در R با نحو الهام گرفته از NONMEM برای PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — مخزن همراه رسمی قالب های ODE آماده اجرا `mrgsolve` شامل مدل های TMDD و PBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — شبیه‌سازی‌های `mrgsolve` در مقیاس بزرگ را از طریق اجرای موازی تکه‌ای با `parallel` یا `future` تسریع می‌کند.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — `mrgsolve` خروجی های شبیه سازی را در مجموعه داده های Apache Arrow ذخیره می کند تا سربار حافظه را در مقیاس کاهش دهد.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — C++ ODE و شبیه ساز تحلیلی PK/PD که برای دوز دقیق بالینی طراحی شده است.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — چارچوب مدل‌سازی R end-to-end که شبیه‌سازی‌ها، تخمین‌ها، گزارش‌های Word/PPT و برنامه‌های براق را تولید می‌کند.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — کتابخانه فارماکومتریکس پایتون و ابزار توسعه مدل خودکار (AMD) در سراسر NONMEM و `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — پوشش رسمی R در اطراف Pharmpy برای توسعه خودکار مدل و دستکاری جریان کنترل.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — کتابخانه توسعه Stan ارائه دهنده حل کننده های محفظه ای/ODE فارماکومتری و رویدادهای NMTRAN برای PopPK/PD بیزی.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — اجرای R منبع باز الگوریتم SAEM برای مدل سازی PK/PD جمعیت NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — پیوند طولی PopPK/PD شبیه سازی و بسته تجسمی با Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — مدلسازی ناپارامتریک و پارامتریک PopPK/PD و موتور دوز بیزی که توسط Rust طراحی شده است.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — کتابخانه Rust با کارایی بالا برای شبیه‌سازی تحلیلی PK/PD/ODE/SDE، NCA و مدل‌های DSL.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — موتور محاسباتی Core Rust که الگوریتم‌های تخمین PopPK غیر پارامتری را پیاده‌سازی می‌کند (NPAG، NPOD، NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — موتور Rust NLME منبع باز که از FOCE/FOCEI، SAEM، نمونه برداری اهمیت و یک DSL `.ferx` پشتیبانی می کند.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — چارچوب بومی پایتون برای مکانیکی ODE PK/PD، QSP، و استنتاج سلسله مراتبی بیزی MIPD.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — رگرسیون غیرخطی برای PK یک و دو محفظه IV / خارج عروقی با انتخاب مدل AICc و تشخیص پرت.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — چارچوب خودکار Python PopPK با مقداردهی اولیه پارامتر، مدل‌های 1-/2-compartment، NCA و GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — جعبه ابزار PK/PD فقط NumPy برای NCA، اتصالات IV/ دهانی 1 محفظه و مدل‌سازی Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — کتابخانه PK محفظه ای با قابلیت نصب Pip (`dtp-pkmodel`) با حل SciPy ODE و ترسیم مقایسه ای.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — مدل‌سازی مبتنی بر قانون PySB را با ماکروهای دامنه برای مدل‌های PK/PD 1، 2، و 3 محفظه گسترش می‌دهد.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — پلت فرم چند زبانه (جولیا هسته + Python API/CLI) برای شبیه سازی PK/PD، NLME، NCA و BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — چارچوب منبع باز جولیا NLME که ODE های مکانیکی، مدل های مارکوف، ODE های عصبی و VPC ها را ترکیب می کند.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — شبیه ساز جولیا سبک و پرسرعت برای PK چند محفظه تحت تزریق و دوز بولوس.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — برنامه متن باز MATLAB SimBiology GUI برای شبیه سازی PK/PD، اسکن پارامتر، برازش و NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — به صورت تحلیلی پروفایل های PK محفظه خطی را شبیه سازی می کند و $C_{\max}$، $T_{\max}$، AUC و $t_{1/2}$ دقیق را محاسبه می کند.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — برنامه وب سبک چینی Streamlit برای تنظیم پارامترهای PK محفظه تعاملی از داده‌های اکسل.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — برنامه مدل‌سازی و تجسم محفظه PK مبتنی بر مرورگر با پشتیبانی WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — استودیوی علمی WebGPU/Wasm مبتنی بر مرورگر با افزونه‌های شبیه‌سازی PK compartmental، DDI و TDM داخلی.

---

<a name="section-3"></a>

## 3. آماده‌سازی داده، CDISC و کنترل کیفیت

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — آماده سازی مجموعه داده NONMEM سرتاسر، QC ساختاری (`NMcheckData`)، ردیابی حذف، و ادغام خروجی.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — محاسبات فارماکومتری ضروری سبک وزن (AUC ذوزنقه ای، CV%) برای خلاصه های اکتشافی و شبیه سازی.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — جعبه ابزار مونتاژ داده برای ادغام دامنه های کارآزمایی بالینی در مجموعه داده های PMx آماده مدل سازی.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — مدیر مشخصات مجموعه داده PMx مبتنی بر YAML برای اعتبارسنجی خودکار، برچسب‌گذاری و تولید `define.pdf`.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — به سرعت زمان پس از آخرین دوز (TAD) و آخرین مقدار دوز را در سوابق پیچیده دوز محاسبه می کند.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — جعبه ابزار pharmaverse مدولار برای ساخت مجموعه داده های CDISC ADaM شامل `ADPC`، `ADPP` و `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — مجموعه ابزار کاربردی R برای دستکاری داده های PMx، ریاضیات PK فرم بسته، و تجزیه خروجی PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — فایل‌های فهرست NONMEM را در جدول‌های پارامتری و تشخیصی مرتب، از جمله OFV، اعداد شرایط و انقباض ETA تجزیه می‌کند.

---

<a name="section-4"></a>

## 4. تحلیل غیرمحفظه‌ای، هم‌ارزی زیستی، IVIVC و انحلال

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — موتور R جامع برای NCA متراکم و پراکنده با تبدیل واحد، انباشت و پشتیبانی CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — برنامه تعاملی Pharmaverse Shiny برای NCA بالینی با انتخاب بصری $\lambda_z$ و صادرات اسکریپت R قابل تکرار.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — پکیج R NCA با قدرت صنعتی که با فرمول های Phoenix WinNonlin و قراردادهای CDISC SDTM هماهنگ شده است.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — مولد گزارش PDF و RTF NCA به سبک نظارتی که در بالای `NonCompart` ساخته شده است.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — رابط وب براق تعاملی بدون کد برای اجرای تجزیه و تحلیل PK غیرقطعی.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — تجزیه و تحلیل آماری هم ارزی زیستی و تخمین اندازه نمونه در طرح‌های متقاطع که SAS PROC GLM/MIXED را تکرار می‌کنند.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — برنامه تعاملی براق که تجزیه و تحلیل غیرقطعی PK را با آمار هم ارزی زیستی ادغام می کند.
- [cran/bear](https://github.com/cran/bear) `(R)` — میانگین زیست هم ارزی (ABE) و تجزیه و تحلیل آماری فراهمی زیستی مقایسه ای برای طرح های متقاطع و موازی.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — بسته R استاندارد صنعتی برای توان هم ارزی زیستی و محاسبات اندازه نمونه (TOST، RSABE، ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — بسته ارزیابی هم ارزی زیستی ABEL همسو با EMA برای طرح‌های متقاطع تکراری داروهای بسیار متغیر.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — بسته Pure-Python برای پردازش داده های فارماکوکینتیک و آمارهای هم ارزی زیستی متقاطع/موازی.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — کتابخانه جولیا NCA با کارایی بالا که برای توسعه دارو و شبیه سازی آزمایشی در مقیاس بزرگ پس از پردازش مناسب است.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — بسته جولیا برای ارزیابی هم ارزی زیستی نظارتی با استفاده از اثرات مختلط و مدل های خطی تعمیم یافته.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — کتابخانه تجزیه و تحلیل Pure-Python PK/PD که از NCA آگاه از واحد، I/O NONMEM/ADNCA، برازش منحنی، BE و DDI پشتیبانی می کند.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — گردش کار IVIVC مبتنی بر PBPK مکانیکی که توزیع اندازه ذرات و سینتیک های انحلال را به PK خوراکی in vivo مرتبط می کند.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — سطح خطی A IVIVC را از طریق دکانولوشن عددی و شبکه‌های زمان نابرابر مدیریت کانولوشن انجام می‌دهد.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — چارچوب Python IVIVS ترکیبی از انحلال GI، ODE های PK بخش، و آزمایشات مونت کارلو برای پیش بینی BE.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — مقایسه نمایه انحلال همتراز با FDA/EMA با استفاده از ضریب شباهت ($f_2$) و بوت استرپ $f_2$ 90% CIs.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — آزمایش شباهت نمایه انحلال غیر پارامتری شامل تست‌های $f_1$، $f_2$، bootstrap $f_2$، MCR، و $T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — اسکریپت های مرجع آماری به زبان چینی برای مطالعات هم ارزی زیستی.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — پلاگین Scipion از اسپانیا برای اتصالات محفظه، NCA، قدرت هم ارزی زیستی، شباهت انحلال و گردش کار IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — توزیع قدرت و اندازه نمونه را برای طرح‌های هم ارزی زیستی دو مرحله‌ای با تصمیم‌گیری موقت شبیه‌سازی می‌کند.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — از شبیه سازی برای ارزیابی ویژگی های عملیاتی طرح های هم ارزی زیستی تطبیقی ​​دو مرحله ای استفاده می کند.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — بسته تحقیقاتی دانشگاه لیسبون که اقدامات مشابه f2 را برای پروفایل های Cmax، AUC و غلظت در مطالعات هم ارزی زیستی آزمایشی اجرا می کند.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — متناسب با مدل‌های ترکیبی برای هم ارزی زیستی طرح تکراری، همراه با نمونه‌های کار شده و دایرکتوری اعتبارسنجی.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — پسوند IBM SPSS که قدرت PowerTOST، اندازه نمونه و CV-از محاسبات فاصله اطمینان را نشان می دهد.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — بسته R Pharmacology سیستم های باز برای ارزیابی های هم ارزی زیستی مجازی با مدل های PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — برنامه Radboudumc Shiny برای NCA، تست هم ارزی زیستی، برنامه ریزی مطالعه و صادرات آنالیزهای تکرارپذیر.

---

<a name="section-5"></a>

## 5. تشخیص مدل، مصورسازی و گزارش‌دهی خودکار

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — چارچوب تشخیصی مبتنی بر `ggplot2` مدرن برای نمودارهای NONMEM/NLME خوب بودن تناسب و VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — کمک کلاسیک ساخت مدل NONMEM که تشخیص‌های GOF مبتنی بر شبکه، VPCها و نمودارهای غربالگری متغیر را ارائه می‌کند.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — پل‌ها `nlmixr2` اشیاء را در پایگاه‌های داده استاندارد `xpose` (`xpdb`) برای تشخیص GOF قرار می‌دهند.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — روال‌های ترسیم نمودار تشخیصی و پیش‌بینی بصری مبتنی بر `ggplot2` برای `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — رسم و گزارش‌دهی تشخیصی GOF استاندارد شده با ISOP تراز شده در Monolix، NONMEM، و `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — طرح‌های تشخیصی استاندارد، آماده انتشار و اکتشافی و مناسب برای فارماکومتری.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — موتور VPC با پشتوانه سریع `data.table` که از سانسور VPCهای binned/less (AQR/LOESS)، pcVPC و BLQ پشتیبانی می‌کند.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — بسته R انعطاف‌پذیر برای بررسی‌های پیش‌بینی بصری پیوسته، طبقه‌بندی‌شده و زمان‌بندی شده در سراسر پلتفرم‌ها.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — بررسی پیش‌بینی پسین مبتنی بر شبیه‌سازی (PPC) که مدل‌های PopPK/PD را از طریق معیارهای قرار گرفتن در معرض NCA ارزیابی می‌کند.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — نمودارهای جنگلی متغیر خودکار با عدم قطعیت مستقیماً از خروجی های NONMEM `.cov`، PsN bootstrap یا SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — نمودارهای جنگلی اثر متغیر متغیر قابل تنظیم را مستقیماً از پارامترهای مدل و شبیه‌سازی‌های `mrgsolve` ایجاد می‌کند.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — بسته R و برنامه براق برای تولید قطعه‌های جنگلی با اثر متغیر متغیر استاندارد در گزارش‌های PopPK/PD (همچنین به [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot) مراجعه کنید).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — کمک‌کننده‌های گرافیک اکتشافی Novartis (`ggplot2`) برای PK/PD قابل تکرار و رسم نوردهی-پاسخ.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — تولید کننده جدول خلاصه LaTeX با درجه انتشار و ارسال که برای گزارش های فارماکومتری طراحی شده است.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — دایرکتوری های اجرا شده NONMEM و مشخصات YAML را برای تولید جداول برآورد پارامتر تمیز و آماده برای گزارش تجزیه و تحلیل می کند.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — ذخیره نمودارها و جداول را با مسیرهای اسکریپت منبع جاسازی شده و مُهرهای زمانی برای قابلیت ردیابی نظارتی خودکار می کند.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — پسوند تجزیه و تحلیل حساسیت پارامترهای محلی و گرافیکی برای مدل‌های PK/PD و QSP `mrgsolve`.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — تولید کننده گزارش خودکار Microsoft Word و PowerPoint مبتنی بر YAML برای مدل `nlmixr2` متناسب است.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — میز کار مدولار براق PMx ترکیبی از جدال داده ها، PKNCA، شبیه سازی `rxode2` و گزارش Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — پلت فرم تعاملی براق `mrgsolve` برای شبیه سازی PopPK/PD در زمان واقعی و کاوش جمعیت مجازی.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — پلت فرم تجسم مدل (براق) با ویرایش زنده `mrgsolve`، NCA، تجزیه و تحلیل حساسیت، و جمعیت شناسی NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — مولد خودکار اینفوگرافیک فارماکومتری درجه انتشار از خروجی های مدل NONMEM IRT.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — آینه منبع CRAN نرم افزار Inserm-led برای خطاهای توزیع پیش بینی عادی و تشخیص مدل های غیرخطی اثرات مختلط.

---

<a name="section-6"></a>

## 6. فارماکولوژی بالینی مقرراتی، C-QTc، تعیین دوز، مواجهه–پاسخ و FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — برنامه بررسی فارماکولوژی بالینی تعاملی FDA ایالات متحده که داده‌های CDISC SDTM/ADaM را برای بررسی‌های خودکار PK/ایمنی مصرف می‌کند.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — مدل‌سازی متمرکز-QTc (C-QTc) کاغذ سفید گارنت را ساده می‌کند: پیش پردازش، EDA، اتصالات LME، و تشخیص.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — آموزش تجزیه و تحلیل عملی C-QTc قابل تکرار، پیاده سازی مدل سازی LME کاغذ سفید گارنت و پیش بینی های ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — CiPA رسمی FDA ایالات متحده در مجموعه ایمنی قلبی سیلیکونی برای hERG kinetics، Bayesian Hill MCMC، و شبیه‌سازی‌های پتانسیل عمل.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — مدل‌های رگرسیون لجستیک بیزی (BLRM) با وام‌گیری EXNEX و EWOC برای تشدید فاز اول تک/ترکیبی.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — چارچوب شی گرا برای افزایش دوز فاز اول مبتنی بر مدل شامل CRM، BLRM، و طرح های نقطه پایانی دوگانه.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — دستور زبان مدولار برای مشخص کردن، قوانین توقف زنجیره ای و شبیه سازی طرح های BOIN، mTPI-2، CRM، و TITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — روش تایید شده توسط مقررات MCP-Mod برای برنامه ریزی، طراحی بهینه، و تجزیه و تحلیل دوز-پاسخ در آزمایشات فاز دوم.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — طراحی فاصله بهینه بیزی (BOIN) برای آزمایشات فاز اول تک عاملی و ترکیبی تحت پروژه Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — BOIN-ET فاز I/II به کمک مدل، به طور مشترک اثربخشی و سمیت را برای شناسایی دوز بیولوژیکی بهینه بهینه می کند.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — مجموعه ای از طرح های کارآزمایی بالینی بیزی در RStan شامل CRM، TITE-CRM، و فاز I/II بدون درز EffTox.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — طراحی های یک و دو پارامتری روش ارزیابی مجدد بیزی مداوم (CRM) و شبیه سازی های عملکردی.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — بسته R بنیادی برای مرحله اول دوزیابی از طریق CRM و CRM زمان تا رویداد (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — ابزارهای مدل‌سازی دوز-پاسخ بیزی و حداکثر احتمال Emax که برای تحلیل‌های محدوده دوز فاز دوم طراحی شده‌اند.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — جعبه ابزار مدل‌سازی مواجهه-پاسخ بیزی روی Stan برای نقاط پایانی باینری/پیوسته و نقشه‌های جنگل تصمیم.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — خط لوله شبیه‌سازی روش‌شناختی که سوگیری مخدوش‌کننده مواجهه متریک را در تحلیل‌های E-R و TTE انکولوژی نشان می‌دهد.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — کتابخانه مدل انکولوژی TGI و E-R با ترجمه به NONMEM، SBML، `rxode2`، و Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — جعبه ابزار پایتون برای برازش منحنی رشد تومور پیوند زنوگرافت پیش بالینی و محاسبه TGI% / % T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — پلت فرم شبیه‌سازی کارآزمایی بالینی آگنوستیک موتور (CTS) که از هر دو بک‌اند `rxode2` و `mrgsolve` پشتیبانی می‌کند.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — طراحی آزمایشی بهینه برای مدل‌های NLME با استفاده از ماتریس اطلاعات فیشر (FIM) برای بهینه‌سازی نمونه‌برداری و دوز.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — بسته طراحی بهینه جمعیت FIM که از متغیرهای کمکی، IOV و بهینه سازی Fedorov-Wynn/PSO پشتیبانی می کند.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — برنامه PHUSE Shiny خلاصه‌ای از حاشیه‌های مواجهه با سموم با دوز تکراری و ترجمه متقابل گونه‌ها برای توجیه دوز FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — مقیاس‌بندی آلومتریک و ابزار پیش‌بینی پارامتر فیزیولوژیکی PK حیوان به انسان برای طرح ریزی اولیه FIH.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — برنامه تعاملی براق برای اعتبارسنجی روش تحلیلی زیستی که گزینش پذیری، خطی بودن، همسانی و LOD/LOQ را پوشش می دهد.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — برنامه وب پایتون برای آزمایشگاه‌های تجزیه و تحلیل زیستی تنظیم‌شده برای ارزیابی منحنی‌های کالیبراسیون LC-MS چند روزه و معیارهای اعتبارسنجی.

---

<a name="section-7"></a>

## 7. دوزدهی دقیق مبتنی بر مدل (MIPD)، پایش درمانی دارو (TDM)، PTA ضد‌میکروبی و TCI

<a name="section-7-1"></a>

### 7.1 موتورهای عمومی MIPD و اعتبارسنجی

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — موتور محاسبات بیزی TDM/MIPD منبع باز تأیید شده بیمارستان با سرور CLI و REST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — رابط کاربری گرافیکی دسکتاپ بالینی برای تفسیر غلظت دارو و محاسبه انطباق دوز فردی از طریق Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — باز کردن مخزن XML مدل های دارویی PK جمعیت برای داروهای با شاخص درمانی باریک مورد استفاده توسط Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — پیوندهای پایتون برای `tucuxi-core` فعال کردن پیش‌بینی‌های PK اسکریپت‌شده و ارزیابی دسته‌ای گذشته‌نگر TDM.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — بسته MIPD مبتنی بر `rxode2` برای برآورد MAP-Bayesian و بهینه‌سازی AUC/دوز پایین.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — موتور تخمین MAP-Bayesian سبک و سریع که بر اساس مدل‌های PopPK `mrgsolve` برای TDM بالینی ساخته شده است.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — قالب‌های کاربردی R Shiny آماده برای ساخت ماشین‌حساب‌های بیزی TDM با `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — موتور تخمین پارامتر MAP-Bayesian مدولار که مستقیماً بر روی مدل‌های `PKPDsim` کار می‌کند.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — استنتاج کامل بیزی MCMC از طریق Stan/Torsten که عدم قطعیت خلفی را در پیش‌بینی‌های دوز فردی تعیین می‌کند.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — معادلات فارماکولوژی بالینی استاندارد برای عملکرد کلیه، توصیفگرهای وزن بدن و ریاضیات پایه PK.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — دقت پیش‌بینی و سوگیری مدل‌های PK/PD جمعیت را در مجموعه داده‌های TDM تاریخی تحت پیش‌بینی بیزی ارزیابی می‌کند.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — شبیه‌سازی نقاط پایانی PK/PD بالینی و معیارهای دستیابی به هدف تحت پروتکل‌های آزمایشی تطبیقی ​​MIPD.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — چارچوب ارزیابی خارجی قابل تکرار برای محک زدن مدل‌های PopPK/PD منتشر شده در گروه‌های TDM بیمارستانی محلی.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — کد همراه CC0 و مواد برای ارزیابی منتشر شده `posologyr` برای فردی‌سازی دوز مبتنی بر مدل.

<a name="section-7-2"></a>

### 7.2 PK/PD ضدمیکروبی، PTA/CFR و TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — مرورگر آفلاین PWA برای دوز AUC وانکومایسین با Sawchuk-Zaske، نقشه بیزی 2 محفظه، و هشدارهای بالینی.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — برنامه کره ای وانکومایسین TDM Shiny که یک مدل دوز بیزی 2 محفظه PopPK را اجرا می کند.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — برنامه منبع باز Shiny برای شبیه سازی دوز وانکومایسین PopPK و اتوماسیون TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — جعبه ابزار Excel/VBA مستقر در بیمارستان برای دوز تجربی وانکومایسین و AUC24/MIC ذوزنقه ای سطح جفتی.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — monorepo شبیه ساز دوز بیزی مبتنی بر براق با ماژول های مروپنم و پیپراسیلین-تازوباکتام MIPD.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — برنامه وب بالینی تعاملی TDM/MIPD براق (دانشگاه برن) برای دوز شخصی فلوکلوکساسیلین.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — گردش کار شبیه‌سازی مونت کارلو PK/PD برای ارزیابی PTA و CFR مشترک برای سفتازیدیم-آوی‌باکتام.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — ماشین حساب دوز فارماکوکینتیک آمینوگلیکوزید غیر ذوزنقه ای مبتنی بر مرورگر توسط یک داروساز ID.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — ماشین حساب آموزشی دوز جنتامایسین که قوانین دوز فارماکوکینتیک بالینی و بررسی های ایمنی را نشان می دهد.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — مخزن مدل ریفامپیسین PopPK منبع باز و شبیه ساز دوز براق `mrgsolve` تعاملی.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — محیط‌های شبیه‌سازی سازگار با ورزشگاه که دستیابی به هدف آنتی‌بیوتیک PK/PD و پویایی باکتری را مدل‌سازی می‌کنند.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — شبیه ساز ضد میکروبی بیمارستان آموزشی با نمودارهای غلظت-زمان و شاخص های PK/PD مانند AUC/MIC و زمان بالای MIC.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — کد مطالعه مونت کارلو برای ارزیابی تخمین AUC وانکومایسین بیزی با بیماران مجازی و اجرای مرجع مدل گوتی.

<a name="section-7-3"></a>

### 7.3 سرکوب‌کننده‌های ایمنی، داروهای با شاخص درمانی باریک و محاسبه‌گرهای بالینی

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — `mapbayr`-کاربرد براق برای دوز دقیق بوسولفان مبتنی بر مدل در بیماران HSCT کودکان.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — پیش‌بینی بیزی و شبیه‌سازی دوز تطبیقی ​​برای درمان نگهدارنده infliximab در IBD (همچنین به [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab) مراجعه کنید).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — غلظت دیگوکسین پلاسما و وضعیت محدوده درمانی را از روی متغیرهای فیزیولوژیکی و تاریخچه دوز تخمین می زند.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — مجموعه کامل ماشین حساب داروخانه بیمارستانی با پوشش وانکومایسین AUC، آمینوگلیکوزیدها، فنی توئین، هپارین و NICU TPN.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — محاسبه‌گر دوز مبتنی بر وزن کودکان (میلی‌گرم و میلی‌لیتر) بر اساس دستورالعمل‌های NZF با وابستگی صفر.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — شبیه ساز تعاملی آموزش ICU CRRT با نظارت بر کسر فیلتراسیون در زمان واقعی و ماشین حساب یکپارچه دوز دارو.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — تصمیم‌گیری بالینی تمام پشته از برنامه وب پشتیبانی می‌کند که دوز وزنی تنظیم‌شده بر اساس کلیه و محاسبه‌گرهای نرخ تزریق IV را جمع‌آوری می‌کند.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — سیستم غربالگری خودکار نسخه بالینی منبع باز (PASS) با هشدارهای سطحی و بررسی های DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — مجموعه ای از 24 ابزار داروسازی بالینی مبتنی بر مرورگر برای داروسازان ژاپنی از جمله ماشین حساب های دوز کلیوی.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — محاسبه خودکار دوزهای معادل داروهای روانگردان با استفاده از استانداردهای روانپزشکی ژاپنی.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — SPA سمت مشتری برای محاسبات فارماکوکینتیک دو نمایی و مقایسه منحنی چند رژیمی Plotly.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — مرجع پزشکی مصری دوزبانه با دوز کودکان و ابزارهای تداخل دارویی.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — برنامه آموزشی مراقبت های ویژه برای مقایسه تخمین های عملکرد کلیوی و بررسی تنظیمات دوز کلیوی برای داروهای انتخاب شده.

<a name="section-7-4"></a>

### 7.4 بیهوشی با TCI، درمان مصرف بیش‌ازحد اوپیوئید و PK/PD گلوکز و انسولین

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — کتابخانه منبع باز Python برای مدل‌سازی TIVA/TCI PK/PD (Schnider، Marsh، Minto، Eleveld، Gepts) و فرمول‌های LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — PWA آفلاین شبیه‌سازی TCI/TIVA برای پروپوفول و رمی فنتانیل با مدل‌سازی تعامل PD دو دارویی.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — شبیه ساز PK/PD بیهوشی چند دارویی (BIS، MAP، برون ده قلبی) که به عنوان معیاری برای کنترل حلقه بسته/RL عمل می کند.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — شبیه ساز جامع پاسخ بیمار TIVA مدل سازی 4 دارو، پمپ های TCI، استرس جراحی، و دینامیک مایعات.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — الگوریتم‌های نرخ تزریق TCI و به‌روزرسانی بیزی حلقه بسته را برای پروپوفول و رمی فنتانیل PK/PD پیاده‌سازی می‌کند.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — شبیه‌ساز PK چند محفظه پایتون، نرخ تزریق پمپ TCI و منحنی‌های پلاسما در مقابل مکان اثر را محاسبه می‌کند.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — شبیه ساز بیهوشی PK/PD و TCI آفلاین مبتنی بر مرورگر با باندهای تغییرپذیری و پیش بینی BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — PWA آفلاین شبیه‌سازی روکورونیوم PK و محاصره عصبی عضلانی (TOF) در 5 مدل بالینی معتبر.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — شبیه‌ساز TCI سایت اثر برای رمیمازولام که مدل PK Masui (2022) را با صادرات CSV پیاده‌سازی می‌کند.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — شبیه ساز تعاملی اثر پروپوفول TCI که بر اساس چارچوب PK/PD Eleveld (2018) ساخته شده است.
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — نسخه ی نمایشی شبیه سازی فارماکوکینتیک تزریق FastAPI تعاملی + Svelte IV ("Dr. Dosis") با تجسم پمپ.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — مدل مکانیکی PK/PD FDA ایالات متحده که افسردگی تنفسی ناشی از مواد افیونی و رژیم های نجات نالوکسان را شبیه سازی می کند.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — کتابخانه سی شارپ و API، علائم تجویز متن آزاد را برای محاسبه حداکثر معادل میلی گرم مرفین روزانه (MME) تجزیه می کنند.
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — اجرای شبیه ساز PK/PD دیابت نوع 1 UVA/Padova مورد تایید FDA توسط پایتون.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — شبیه سازی دینامیک متابولیک گلوکز-انسولین انسانی و انسولین PK برای آزمایش لوزالمعده مصنوعی حلقه بسته.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — شناسایی و پیش‌بینی پارامتر UVA/Padova گلوکز-انسولین PK/PD شخصی از CGM و گزارش‌های پمپ.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — آموزش کوپلینگ شبیه ساز پروپوفول و رمی فنتانیل PK/PD به مدل گردش خون ویندکسل برای تجسم فشار خون و BIS در طول القای بیهوشی.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — شبیه ساز تحقیقاتی Remimazolam TCI که مدل Eleveld را اجرا می کند، شامل اثرات پیش بینی شده BIS، MOAA/S و متابولیت فعال.

<a name="section-7-5"></a>

### 7.5 ردیابی چندمحفظه‌ای و کالیبراسیون پویا

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — حریم خصوصی اولین ردیاب PK دارای 4 برآوردگر کالیبراسیون سطح خون (MAP، EKF، OU-Kalman) و ادغام MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — موتور بومی Swift PK که مدل‌های سینتیک انبار دو فازی و 3 محفظه‌ای را اجرا می‌کند و مدل‌های جذب چند مسیره.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — ردیاب وب PK که از سینتیک فلیپ فلاپ، جذب آبشاری 3 محفظه و کالیبراسیون بیزی/EKF پشتیبانی می کند.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — شبیه‌ساز وب محلی چندزبانه برای منحنی‌های تمرکز زمان 3 محفظه و تجسم AUC.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — کیت ابزار آفلاین فلوتر کراس پلتفرمی با شبیه‌سازی منحنی PK برهم‌نهی چند محفظه و جدول زمانی دوز.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — شبیه ساز مرورگر سمت مشتری برای استرادیول PK 3 محفظه و استنتاج بیزی تحت رژیم های دوز دلخواه.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — شبیه‌ساز دسکتاپ ویندوز برای پروفایل‌های غلظت-زمان تحت برنامه‌ها و فرمول‌بندی‌های مختلف هورمون‌ها و پپتیدها.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — نوت‌بوک‌های اکتشافی با ترکیب سیگنال‌های پوشیدنی و گلوکوکورتیکوئید PK ساده‌شده برای تخمین عدم تطابق بین تقاضای فیزیولوژیکی و قرار گرفتن در معرض دارو.

---

<a name="section-8"></a>

## 8. PBPK، IVIVE، تداخل‌های دارویی و جمعیت‌های خاص

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — پلت‌فرم مدل‌سازی کل بدن PBPK منبع باز شاخص با فیزیولوژی بزرگسالان، اطفال و جمعیت خاص.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — شبیه‌سازی زیستی چند مقیاسی و ابزار مکانیکی QSP/PBPK مکمل PK-Sim برای شبکه‌های واکنش سفارشی.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — موتور محاسباتی هسته بنیادی، ساختارهای داده و هسته شبیه سازی به اشتراک گذاشته شده در مجموعه OSP.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — رابط برنامه‌ای R برای شبیه‌سازی‌های دسته‌ای PK-Sim/MoBi بدون سر، بررسی پارامترها و گزارش‌دهی.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — رابط برنامه‌ای MATLAB برای شبیه‌سازی دسته‌ای و شناسایی پارامتر مدل‌های PK-Sim و MoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — گردش کار صلاحیت استاندارد، تشخیص و گزارش های نظارتی برای مدل های OSP PBPK/QSP را خودکار می کند.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — تخمین پارامتر برنامه‌ای، بهینه‌سازی و تحلیل عدم قطعیت برای مدل‌های PK-Sim و MoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — چارچوب تجسم R شی گرا (`tlf`) برای جداول استاندارد شده، فهرست ها و شکل های صلاحیت.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — بسته ابزار مشترک که روال‌های اعتبارسنجی، بررسی نوع و کمکی را در بسته‌های OSP R فراهم می‌کند.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — کتابخانه بررسی شده از مدل‌های ماده منبع باز واجد شرایط PBPK و گزارش‌های ارزیابی.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — گزارش‌های صلاحیت PBPK (DDI، اطفال، انتقال‌دهنده‌ها) با کامپایل خودکار مخزن متمرکز.
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — طرح صلاحیت PBPK درجه تنظیمی و مجموعه داده هایی که تداخلات دارویی-دارویی با واسطه CYP3A4 را ارزیابی می کنند.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — بسته رسمی صلاحیت OSP تایید کننده مقیاس گذاری کودکان و انتوژنز آنزیم CYP3A4 از نوزادان تا نوجوانان.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — مدل PBPK کل بدن و گزارش ارزیابی برای وانکومایسین با تمرکز بر کلیرانس کلیوی با واسطه GFR.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — مدل معتبر PBPK کل بدن وریکونازول که متابولیسم غیرخطی و اثرات CYP2C19/CYP3A4 را ثبت می‌کند.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — مدل‌سازی کل بدن PBPK تداخلات بالینی مهم دارو-دارو ژن بین وریکونازول و تاکرولیموس.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — چارچوب PBPK حاملگی کل بدن شامل فیزیولوژی حاملگی و انتقال جفت مادر به جنین.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — بلوک های ساختمان PBPK شیردهی برای شبیه سازی انتقال دارو به شیر مادر و قرار گرفتن در معرض سیستمیک نوزاد.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — مخزن مدل PBPK و DDI/DDGI بررسی شده توسط دانشگاه سارلند نگهداری می شود.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — تخمین پارامتر SAEM NLME را با مدل‌های PBPK/QSP کل بدن OSP Suite ادغام می‌کند.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — بسته گردش کار استاندارد R که پروژه های OSP Suite PBPK/QSP چند سناریویی را از طریق قالب های اکسل مدیریت می کند.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — اسکریپت های رسمی Certara R برای کنترل برنامه ای شبیه ساز Simcyp و تجزیه خروجی های PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — جریان کار R با توان عملیاتی بالا (`SimRFlow`) پرس و جو از خصوصیات ChEMBL/PubChem برای اجراهای Simcyp PBPK دسته‌ای.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — بسته توکسیکوکینتیک با کارایی بالا (`httk`) برای مدل‌سازی عمومی PBPK، ضرایب پارتیشن و IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — پلت فرم تعاملی براق (`PLETHEM`) ادغام `httk` و `deSolve` برای PBPK، IVIVE، و دزیمتری معکوس.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — روش های ضریب تقسیم بافت ($K_p$) (Rodgers & Rowland، Berezhkovskiy، و غیره) را در `mrgsolve` پیاده سازی و معیار قرار می دهد.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — مخزن کارگاه ارائه الگوهای کد `mrgsolve` عملی و مطالعات موردی برای PBPK و QSP کل بدن.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — کد همراه برای مدل‌سازی `mrgsolve` PBPK/QSP شامل اسکریپت‌های محاسبه شفاف Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — گردش‌های کاری مدل‌سازی سلسله مراتبی PBPK بیزی منبع باز با استفاده از جولیا (Turing.jl)، Stan/Torsten و R.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — منبع باز، کد اول مدل PBPK تمام بدن (PBPKedu) که به صورت شفاف در `rxode2` نوشته شده است.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — چارچوب شبیه‌سازی و گزارش پایتون بر اساس `libRoadRunner` برای مدل‌های قابل تکرار SBML PBPK ساخته شده است.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — مدل کل بدن SBML PBPK گلیمپیرید که به صراحت نارسایی کلیوی، سیروز و ژنتیک CYP2C9 را مدل می کند.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — مدل PBPK/PD SBML همراه داپاگلیفلوزین که اختلال کبدی و دفع گلوکز ادراری را ارزیابی می‌کند.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — مدل PBPK خوراکی Python/R دوگانه که متابولیسم گذر اول کبدی و حساسیت اتصال به پروتئین ($f_u$) را ثبت می‌کند.
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — گردش کار رسمی MathWorks پل زدن توصیفگرهای Python/RDKit با MATLAB SimBiology برای شبیه سازی جذب دهانی.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — MATLAB SimBiology/SBML مدل PBPK کل بدن برای رادیوداروهای هدفدار PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — ابزار مدل‌سازی فیزیولوژیکی/PBPK مبتنی بر R برای شبیه‌سازی DDI‌های متابولیک و ناقل.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — تجزیه و تحلیل حساسیت جهانی آگاه از همبستگی برای مدل‌های PK-Sim و MoBi، از جمله نقاط پایانی PK اسکالر و پروفایل‌های تمرکز-زمان کامل.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — با ترکیب فیزیولوژی مشترک با اجزای خاص ترکیب، مدل‌های مدولار PBPK/PD کل بدن را در SBML می‌سازد.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — ارزیابی حلالیت اتصال گردش کار خوراکی PBBM، مدل‌های انحلال آزمایشگاهی و شبیه‌سازی PBPK، با یک مثال vericiguat.

---

<a name="section-9"></a>

## 9. داروهای زیستی، TMDD، ADC، CAR-T، ایمنی‌زایی و QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — مدل‌های کد اول بیولوژیک/mAb کل بدن PBPK با بازیافت FcRn و غدد لنفاوی در جولیا و آر.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — مدل PBPK کل بدن برای کونژوگه آنتی بادی-دارو (ADC) BAY-794620 که موقعیت ماکرومولکولی را جذب می کند.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — مدل‌سازی مکانیکی معیارهای اتصال، PK، قابلیت شناسایی و کنترل بهینه برای درگیرکننده‌های سلول T دوگانه (TCEs).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — مدل PBPK چند مقیاسی برای درمان سرطان BiTE رمزگذاری شده با mRNA که قاچاق، ترجمه و آنتی بادی PK را ضبط می کند.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — چارچوب PBPK SimBiology برای تحویل نانوذرات لیپیدی (LNP) و درمان آنتی‌بادی کدگذاری شده با mRNA.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — پلتفرم کشف circRNA نمونه کوچک با اولین مدل PK مکانیکی circRNA 6 محفظه (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — شبیه ساز سه بعدی PDE جفت شده فضایی-زمانی که خستگی CAR-T، فرار آنتی ژن و هیپوکسی را در تومورهای جامد مدل می کند.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — خط لوله Pure-Python ODE برای سینتیک کشتن اثرگذار-هدف CAR-T، فرسودگی سلول T و پیش‌بینی پاسخ.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — مدل‌سازی پلتفرم مبتنی بر عامل با کارایی بالا، قاچاق CAR-T، نفوذ، و کشتن تومور-ارگانوئید.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — ابزار مکانیکی FDA ایالات متحده که تکثیر سلول های T و خطر ایمنی MHC-II / ADA را برای بیولوژیک پیش بینی می کند.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — مجموعه منبع باز جولیا در حال بازسازی و تایید مدل های سینتیک سلولی PK/PD، QSP و CAR-T منتشر شده است.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — جعبه ابزار BMS MATLAB استاندارد گردش کار SimBiology QSP، تجزیه و تحلیل حساسیت جهانی، و کالیبراسیون VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — برنامه Genentech SimBiology GUI کالیبراسیون مدل QSP قابل تکرار، تولید جمعیت مجازی و تشخیص را امکان پذیر می کند.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — چارچوب جمعیت مجازی Pfizer QSP با نمونه‌برداری متروپلیس-هیستینگ و کالیبراسیون اثربخشی انکولوژی طولی.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — پلت فرم QSP ایمونوآنکولوژی چند مقیاسی مکانیکی که تعاملات تومور-ایمنی و درمان‌های ایست بازرسی را مدل‌سازی می‌کند.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — کتابخانه حل کننده سخت ODE با شتاب GPU از NVIDIA BioNeMo برای شبیه سازی QSP VPop بسیار سریع و در مقیاس بزرگ.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — شبکه واکنش نمادین DSL مدل‌های مکانیکی QSP را در حل‌کننده‌های ODE/SDE/jump با کارایی بالا جمع‌آوری می‌کند.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — چارچوب پایتون مبتنی بر قانون برای سیگنال‌دهی بیوشیمیایی مدولار و مدل‌های QSP که شبکه‌های واکنش و ODE را تولید می‌کنند.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — زیست‌شناسی سیستم‌های پایتون و محیط QSP با ترکیب تعاریف مدل Antimony با شبیه‌سازی libRoadRunner SBML.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — شبیه ساز مسیر پیچیده متن باز که از شبیه سازی قطعی/ تصادفی و تخمین پارامتر برای SBML QSP پشتیبانی می کند.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — COSBI و دانشگاه ترنتو کامپایلر مدل های علمی MATLAB را به C بهینه برای شبیه سازی QSP مکرر ترجمه می کنند.

---

<a name="section-10"></a>

## 10. هوش مصنوعی، ML، SciML و RL در فارماکولوژی بالینی و فارماکومتریکس

<a name="section-10-1"></a>

### 10.1 عامل‌های LLM، MCP، RAG و استخراج دانش

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — پلتفرم عامل منبع باز که عملکردهای R pharmacometrics را به عنوان API های REST و یک سرور MCP برای LLM ها نشان می دهد.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — کد کلود را برای تجزیه و تحلیل و اسکریپت نویسی PK جمعیت مبتنی بر هوش مصنوعی در جریان های کاری داروسنجی ادغام می کند.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — سرور MCP برای RStudio IDE که به عوامل LLM اجازه می‌دهد تا اسکریپت‌های R pharmacometrics را اجرا کنند و نمودارهای تشخیصی را ضبط کنند.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — کتابخانه مدیریت شده جریان های کنترلی NONMEM PopPK/PD که با LLM ها به عنوان معیار کدنویسی به طور مشترک توسعه یافته و اشکال زدایی شده است.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — مجموعه عامل LLM منبع باز (از جمله Talk2BioModels) برای پرس و جو و شبیه سازی مدل های فارماکولوژی سیستم ها.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — سرور MCP که عوامل LLM را مستقیماً به برچسب های دارویی openFDA، FAERS، Orange Book و Purple Book متصل می کند.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — دستیار محلی RAG نمایه سازی اسناد فنی PK-Sim و MoBi و بلوک های ساختمانی برای عیب یابی PBPK.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — استاندارد پایتون MCP الگوریتم‌های PK چند محفظه‌ای را برای ثبت دوز عامل هوش مصنوعی و پرس و جوها پیچیده می‌کند.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — پلاگین Claude Code به فارماکولوژیست های بالینی در تهیه پیش نویس پروتکل های فاز 1 (FIH، SAD/MAD، DDI) و ICF کمک می کند.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — زمان اجرای RAG عامل LangGraph برای اطلاعات مبتنی بر شواهد DDI، فارماکوژنومیک (PGx)، ADR، و برچسب FDA.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — خطوط لوله برای استخراج دانش، تنظیم دقیق LLM، و معیار برای پیش‌بینی تداخل دارو-دارو (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — برنامه ترکیبی RAG برچسب‌های دارویی رسمی FDA را تجزیه می‌کند و سیگنال‌های FAERS را برای پرسش و پاسخ ایمنی بالینی ارجاع می‌دهد.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — برچسب‌های FDA، PubMed، و دستورالعمل‌هایی برای درخواست‌های DDI با ارجاع متقابل LangGraph + ChromaDB عامل RAG.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — سیستم LLM چند عاملی تقویت‌شده با RAG Genentech که پایگاه‌های دانش زیست‌پزشکی را برای استدلال ویژگی‌های مولکولی جستجو می‌کند.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — طبقه‌بندی‌کننده متن دودویی NLP/ML به‌طور خودکار متون زیست پزشکی را برای مطالعات پارامترهای PK در داخل بدن غربال می‌کند.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — برای استخراج پارامترهای PK و رسم منحنی های غلظت تخمینی، فایل های XML را در بسته رسمی PMDA ژاپن تجزیه می کند.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — خط لوله متن کاوی به کمک LLM که داده های PK چند منبعی (بیش از 1000 دارو) را با مدل های پیش بینی نیمه عمر استاندارد می کند.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — Pharmacovigilance REST API بررسی نسخه و تجزیه و تحلیل تداخل دارو-دارو PK را ارائه می دهد.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — LLM زیست پزشکی چندوجهی و چارچوب عامل دارای ابزارهای پیش بینی داخلی و تجزیه و تحلیل DDI ADMET.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — عامل طراحی داروی زبان طبیعی که ADMET-AI را برای پاکسازی، جذب، متابولیسم و ​​غربالگری سمیت یکپارچه می کند.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — نام داروها را با RxNorm عادی می‌کند و شواهد تداخل را از برچسب‌های داروی FDA با علامت [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/) استخراج می‌کند.
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — پروژه آموزشی دانشگاه باری با ترکیب ویژگی‌های هستی‌شناسی ChEBI و جنگل‌های تصادفی برای طبقه‌بندی شدت تداخل دارو-دارو.

<a name="section-10-2"></a>

### 10.2 PINN، معادلات دیفرانسیل عصبی، UDE و SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — ODE‌های عصبی را برای پیش‌بینی PK بالینی در رژیم‌های دوز نادیده، که در برابر NLME و LSTM محک زده‌اند، اعمال می‌کند.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — پایگاه کد ODE عصبی برای پیش‌بینی غلظت-زمان PK طولی با متغیرهای کمکی بیمار.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — چارچوب ODE عصبی قابل تفسیر با وزن های از پیش آموزش دیده برای پیش بینی منحنی PK مبتنی بر داده قابل تعمیم.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — خط لوله PMx جمعیت سرتاسری که ترانسفورماتورها، ODE های عصبی و اثرات تصادفی VAE را با VPCها ترکیب می کند.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — مدل‌های محفظه عمیق که محدودیت‌های ODE محفظه‌ای را با شبکه‌های عصبی برای یادگیری کمکی ترکیب می‌کنند.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — کارگاه رسمی PAGE که DeepPumas (DeepNLME) تعبیه کردن ODE و UDE های عصبی را در مدل های PopPK/PD نشان می دهد.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — محک گذاری مخزن Fraunhofer SCAI SciML در برابر PopPK مکانیکی و ML کلاسیک برای پیش بینی PK انکولوژی.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — شبکه‌های عصبی مبتنی بر مدل محفظه (PINN/fPINN) که انتشار غیرعادی و PK/PD متغیر با زمان را ثبت می‌کنند.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — معیار شبکه عصبی مبتنی بر فیزیک محفظه ای باز و قابل تکرار (CMT-PINN) در داده های عمومی in vivo PK.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — با جفت کردن استنتاج NLME با مدل‌های جایگزین ML، کالیبراسیون جمعیت مجازی QSP را تسریع می‌کند.

<a name="section-10-3"></a>

### 10.3 یادگیری تقویتی و عمیق برای دوزدهی دقیق و TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — RL عمیق آفلاین (`smdbcq`) با داده‌های آزمایشی COMBINE-AF برای بهینه‌سازی دوز متوالی وارفارین آموزش دیده است.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — راهزن چند بازوی متنی (Linear-UCB) RL برای دوز وارفارین فردی با ویژگی های بالینی و ژنوتیپ.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — اسکریپت های یادگیری ماشینی که دوزهای نگهداری وارفارین پایدار را با استفاده از متغیرهای فارماکوژنتیک و بالینی پیش بینی می کنند.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — PBPK جمعیت را با یادگیری تقویتی برای بهینه سازی دوز بنازپریل در گروه های دارای اختلال کلیوی ادغام می کند.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — یک شبیه‌ساز PDE تومور سه‌بعدی با Gymnasium/SB3 برای RL عمیق شیمی‌درمانی شخصی‌شده با هدایت فیزیک.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — شبکه عصبی مکرر (PK-RNN-V) با استفاده از سوابق دوز/آزمایشگاه EHR طولی برای پیش‌بینی TDM وانکومایسین.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — هیبریدی اتورگرسیو RNN + سر PK 2 محفظه مکانیکی (PKRNN-2CM) برای پیش‌بینی وانکومایسین قابل تفسیر.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — خط لوله ML با قابلیت توضیح SHAP که دوزهای اولیه وانکومایسین را برای دستیابی به AUC هدف (400-600 میلی گرم در ساعت در لیتر) پیش بینی می کند.
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — خط لوله LSTM توجه/آگاه از زمان به پایان با تقویت داده های مصنوعی برای پیش بینی تاکرولیموس.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — خط لوله یادگیری عمیق GRU مدولار و برنامه Streamlit برای پیش‌بینی تاکرولیموس و تنظیم دوز.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — شبکه عصبی مکرر مسیرهای زمان ترومبوپلاستین جزئی فعال (aPTT) را در طول درمان با هپارین IV پیش‌بینی می‌کند.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — کد همراه کاغذی که رویکردهای یادگیری ماشینی را مقایسه می کند و یک نوموگرام Pmetrics برای تخمین دوز اولیه داپتومایسین.

<a name="section-10-4"></a>

### 10.4 خودکارسازی فارماکومتریکس، متغیرهای کمکی با ML و داده‌های مصنوعی

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — انتخاب ساختاری و متغیرهای NONMEM/NLME PopPK/PD را با استفاده از GA، RF، GBRT، فرآیندهای گاوسی و PSO خودکار می‌کند.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — چارچوب CPT:PSP AutoML Genentech که مدل‌سازی سرتاسر و قابلیت تفسیر را برای فارماکولوژی بالینی ساده می‌کند.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — مقادیر SHAP را برای مدل‌های ML اعمال می‌کند تا اشکال عملکردی ریاضی بهینه متغیرهای کمکی بیمار را در مدل‌سازی PK استنتاج کند.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — از انتخاب ویژگی های عصبی متمایزپذیر Stochastic Gates برای خودکارسازی و تسریع غربالگری متغیر PopPK استفاده می کند.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — نمونه اولیه رگرسیون نمادین عصبی برای کشف ساختار متغیر کمکی فارماکومتری خودکار
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — معیارهای ML در برابر PMx/GWAS سنتی برای انتساب و انتخاب متغیر کمکی SNP با ابعاد بالا در PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — مولدهای داده مصنوعی بیمار حفظ حریم خصوصی (آواتار، VAE، CTGAN) را برای گروه‌های فارماکولوژی بالینی ارزیابی می‌کند.

<a name="section-10-5"></a>

### 10.5 پیش‌بینی PK انسانی و ADME با یادگیری ماشین و یادگیری عمیق

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — چارچوب یادگیری عمیق Novartis که پروفایل‌های غلظت-زمان کامل پلاسما و PK محفظه‌ای را از SMILES پیش‌بینی می‌کند.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — خط لوله ML دو مرحله‌ای که توصیفگرهای شیمیایی و PK حیوانی را پیش‌بینی می‌کند تا CL، Vdss، t1/2 و fu انسان را پیش‌بینی کند.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — پلت فرم GNN مبتنی بر Chemprop سریع بر روی معیارهای TDC آموزش دیده است که 40+ ویژگی ADMET و PK را در مقیاس پیش بینی می کند.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — چارچوب یادگیری عمیق چندوجهی با توجه متقابل زیرساختی که PK دهان انسان را پیش‌بینی می‌کند (CL/F، Vz/F، t1/2، AUC، F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — GNN ها (Chemprop/D-MPNN) و مجموعه ML را با جریان های کاری PBPK برای پیش بینی PK مولکول کوچک انسانی ترکیب می کند.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — درخت‌های تصمیم تقویت‌شده با گرادیان که پارامترهای PK IV انسانی (CL، Vd، t1/2، MRT، fu) را از 1352 ترکیب پیش‌بینی می‌کنند.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — مدل‌های پایه مولکولی را از طریق یادگیری چند وظیفه‌ای متوالی با هدایت ADME PK غنی می‌کند.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — حداقل PBPK/TMDD را با طبقه‌بندی‌کننده‌های ML مبتنی بر درخت برای ارزیابی داروشناسی هدف اولیه mAb و امکان‌سنجی PK/PD ادغام می‌کند.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — چارچوب مدل‌سازی PBPK با کمک هوش مصنوعی که تحویل تومور نانوذره و فارماکوکینتیک بافت را پیش‌بینی می‌کند.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — کد معیار صنعتی و مجموعه داده های Biogen برای اعتبار سنجی آینده نگر ML/DL در نقاط پایانی ADME in vitro.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — معماری‌ها و خطوط لوله علوم باز مقیاس‌پذیر ML برای پیش‌بینی نقطه پایانی ADMET و DMPK قابل تکرار.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — GNN چند کاره آموزش دیده در ChEMBL پیش‌بینی مهار در 5 ایزوفرم اصلی CYP450 برای غربالگری مسئولیت DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — مجموعه داده IV PK انسان Lombardo را با خطوط لوله مدلسازی QSP/PK برای طراحی داروی مولد یکپارچه می کند.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — دفترچه‌های تحقیقاتی دانشگاه علوم پزشکی شهید بهشتی در تخمین کسر غیر متصل پلاسما از توصیفگرهای مولکولی و اثر انگشت.

---

<a name="section-11"></a>

## 11. داده‌های باز PK بالینی، معیارهای ارزیابی و فهرست منابع

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — پایگاه داده فارماکوکینتیک باز FAIR (PK-DB) منحنی های PK بالینی، ژنوتیپ ها و اختلالات اندام را از طریق API بررسی می کند.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — نمایه‌های غلظت-زمان PK بالینی دیجیتالی شده و مجموعه داده‌های DDI از ادبیات برای صلاحیت PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — معیار استاندارد و مجموعه داده های آموزشی PopPK/PD (بولوس/انفوزیون 1 و 2 محفظه) برای `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — مجموعه داده‌های فارماکوکینتیک و فارماکودینامیک آماده برای استفاده برای ارزیابی و آموزش M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — مجموعه داده‌های واقعی و شبیه‌سازی‌شده تک‌دوز PK که برای اعتبارسنجی پیاده‌سازی نرم‌افزار NCA و PK ساختار یافته‌اند.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — مجموعه داده‌های معیار استاندارد ADME/PK آماده هوش مصنوعی (CL، t1/2، Caco-2، PPB، CYP) با تقسیم‌بندی داربست و تابلوهای امتیازات.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — مجموعه معیار ویژگی ADMET و PK پاک شده، استخراج شده توسط LLM که جذب، PPB، BBB، CYP و ترخیص کالا را پوشش می دهد.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — فهرست راهنمای برنامه‌های دانشگاه فارماکومتریکس، مجلات، کنفرانس‌ها، آموزش‌ها و کتاب‌های درسی که توسط IsoP نگهداری می‌شود.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — فهرست انجمن انتخاب‌شده مقالات، ابزارها و منابع AI/ML برای فارماکومتری، PBPK و QSP.

---

<a name="section-12"></a>

## 12. کتاب‌های آموزشی باز و کارگاه‌های چندزبانه

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — آموزش رسمی باز PumasAI شامل آمادگی بالینی PK، NCA همسو با FDA/EMA، و گردش کار داده های پیوسته در جولیا.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — کتاب درسی منبع باز کره ای آموزش عملی NCA و ارزیابی هم ارزی زیستی در R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — کد آموزشی نشان‌دهنده الگوریتم‌های تخمین NLME (FO/FOCE/FOCE-I)، پل زدن R و NONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — مخزن همراه برای فارماکوکینتیک با R با اسکریپت های قابل تکرار و برنامه وانکومایسین TDM Shiny.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — مخزن همراه برای Pharmacometrics با NONMEM و R با جریان های کنترل NONMEM تأیید شده و کد R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — کارگاه فارماکومتری مبتدی PIPET که کدگذاری NONMEM، آماده سازی مجموعه داده ها، متغیرهای کمکی و پیوند PK-PD را پوشش می دهد.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — کتاب درسی باز توضیح ADME، ترخیص کالا از گمرک، توزیع، NCA، و بخش PK برای توسعه دارو.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — تلفیقی مبتنی بر وب از دستورالعمل‌های نظارتی و شیوه‌های اعتبارسنجی Pharmacokinetics جمعیت کره MFDS.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — پروژه های Capstone نشان می دهد که چگونه می توان مدل های مکانیکی QSP ODE را به داشبوردهای تعاملی R Shiny تبدیل کرد.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — دوره آموزشی تعاملی نوت بوک Jupyter در سطح دانشگاه که بخش PK، PBPK، و بهینه سازی دوز را پوشش می دهد.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — آموزش های ساختاریافته R برای تجزیه و تحلیل داده های داروسازی بالینی و فارماکومتری از دانشگاه سارلند.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — برنامه وب آموزشی فرانسوی زبان برای یادگیری و محاسبه مفاهیم اساسی فارماکوکینتیک.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — کتاب درسی OER پرتغالی که ریاضیات دارویی، رقت، هم ارزی زیستی و فارماکوکینتیک محاسباتی را پوشش می دهد.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — دوره های آموزشی ENSAI با مواد فرانسوی و نمونه های کار شده از مدل سازی PK/PD با اثرات مختلط غیرخطی.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — کتاب کار معادلات دیفرانسیل به زبان اسپانیایی با تمرین دوز فارماکوکینتیک کار شده در جولیا.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — شبیه ساز آموزش تعاملی یک محفظه ای که دوز بولوس خوراکی و IV، دوزهای تکراری و تنوع بین فردی را مقایسه می کند.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — برنامه آموزشی براق دانشگاه سارلند برای شبیه سازی های فارماکوکینتیک ساده.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — کارگاه ژاپنی `nlmixr2` و `rxode2` پوشش انتخاب محفظه، متغیرهای کمکی و تشخیص با داده‌های شبیه‌سازی شده مونوکلونال آنتی‌بادی PK.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — شبیه ساز آموزشی دوزبانه براق برای خطی یک محفظه PK.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — شبیه ساز آموزش کنتراست سی تی دوزبانه با استفاده از مدل بخش کل بدن Bae برای ترسیم منحنی های تقویت عروق و اندام.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — شبیه ساز تحقیق و تدریس به زبان روسی با جزء PK برای ردیابی جذب، حذف و غلظت.

---

## سلب مسئولیت

این فهرست مجموعه‌ای شخصی و مستقل از مخازن عمومی و متن‌باز GitHub است که برای اطلاع‌رسانی و آموزش گردآوری شده است. دیدگاه‌ها و انتخاب‌ها متعلق به نویسنده‌اند و موضع کارفرما یا سازمان‌های وابسته به او را بازتاب نمی‌دهند. درج یک مخزن به معنی تأیید، اعتبارسنجی یا توصیهٔ نرم‌افزار، عرضه‌کننده یا روش تعیین دوز بالینی نیست و مشاورهٔ پزشکی یا مقرراتی محسوب نمی‌شود. پیش از استفاده، مجوز، وضعیت اعتبارسنجی و انطباق هر مخزن با الزامات مقرراتی را بررسی کنید.
