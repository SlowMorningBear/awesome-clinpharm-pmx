# Ресурсы по клинической фармакокинетике и фармакометрии (ClinPharm и PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Deutsch](README.de.md) | **Русский** | [日本語](README.ja.md) | [العربية](README.ar.md) | [فارسی](README.fa.md)

> Многоязычный каталог из **370 открытых репозиториев GitHub** по клинической фармакокинетике, фармакометрии и применению искусственного интеллекта в этих областях. В нём собраны инструменты, исследовательский код, наборы данных и учебные материалы.

Описания проектов переведены автоматически.

---

## Содержание

- [1. Рабочие процессы, редакторы и оркестрация](#section-1)
- [2. Открытые инструменты для NLME и ОДУ](#section-2)
- [3. Подготовка данных, CDISC и контроль качества](#section-3)
- [4. Некомпартментный анализ, биоэквивалентность, IVIVC и растворение](#section-4)
- [5. Диагностика, визуализация и автоматизация отчётности](#section-5)
- [6. Регуляторная клиническая фармакология, C-QTc, выбор дозы, экспозиция–ответ и FIH](#section-6)
- [7. Модельное дозирование (MIPD), TDM, PTA противомикробных средств и TCI](#section-7)
  - [7.1 Универсальные инструменты MIPD и валидация](#section-7-1)
  - [7.2 PK/PD противомикробных препаратов, PTA/CFR и TDM](#section-7-2)
  - [7.3 Иммунодепрессанты, узкий терапевтический индекс и клинические калькуляторы](#section-7-3)
  - [7.4 Анестезия с TCI, лечение передозировки опиоидов и PK/PD глюкозы и инсулина](#section-7-4)
  - [7.5 Многокомпартментное отслеживание и динамическая калибровка](#section-7-5)
- [8. PBPK, IVIVE, лекарственные взаимодействия и особые группы пациентов](#section-8)
- [9. Биопрепараты, TMDD, ADC, CAR-T, иммуногенность и QSP](#section-9)
- [10. ИИ, ML, SciML и RL в клинической фармакологии и фармакометрии](#section-10)
  - [10.1 LLM-агенты, MCP, RAG и извлечение знаний](#section-10-1)
  - [10.2 PINN, нейронные ОДУ, UDE и SciML](#section-10-2)
  - [10.3 RL и глубокое обучение для точного дозирования и TDM](#section-10-3)
  - [10.4 Автоматизация фармакометрии, ковариаты с ML и синтетические данные](#section-10-4)
  - [10.5 Прогнозирование PK человека и ADME с помощью ML/DL](#section-10-5)
- [11. Открытые клинические PK-данные, бенчмарки и каталоги](#section-11)
- [12. Открытые учебники и многоязычные практикумы](#section-12)

---

<a name="section-1"></a>

## 1. Рабочие процессы, редакторы и оркестрация

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — Базовый набор инструментов CLI, автоматизирующий рабочие процессы NONMEM (начальная загрузка, SCM, VPC, SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — Кросс-платформенный, независимый от планировщика механизм выполнения CLI для запусков NONMEM (локальный, Slurm, SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — Пакет R для управления прогонами NONMEM, отслеживания происхождения моделей и воспроизводимых журналов прогонов.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — Расширяет `bbr` для управления, выполнения и обобщения байесовских фармакометрических моделей с использованием Stan и NONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — Низкоуровневый анализатор и сериализатор R для программного чтения и редактирования потоков управления NONMEM.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — Автоматизирует нормативную документацию по проверке программного обеспечения (планы, матрицы прослеживаемости, сводки испытаний) для пакетов R.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — Менеджер зависимостей CLI для установки и управления воспроизводимыми изолированными средами пакетов R.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — Бесшовный интерфейс R для запуска моделирования NONMEM непосредственно из существующих потоков управления оценкой без ручного редактирования.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — Межпрограммный мост, переводящий модели `nlmixr2`/`rxode2` в NONMEM, Monolix, PKNCA и PopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — Анализирует и преобразует потоки и выходные данные управления NONMEM в модели `rxode2` или `nlmixr2`.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Импортирует и преобразует модели и результаты Monolix `.mlxtran` в объекты `rxode2`/`nlmixr2`.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — Программно конструирует фармакометрические модели из строительных блоков R и компилирует их в потоки управления NONMEM.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Мета-пакет и установщик, объединяющий фармакометрические пакеты R с открытым исходным кодом Certara и приложения Shiny.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Настраиваемый интерфейс R в стиле tidyverse для запуска механизма оценки Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Автоматизирует построение модели Monolix, поиск статистических ковариат и оценку сходимости на основе R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — Превращает RStudio в интегрированную среду разработки моделей NONMEM на основе сценариев с конвейерными рабочими процессами.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — Утилиты Fast Go CLI для анализа выходных файлов NONMEM `.lst` и управления отправкой запусков.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — Кросс-платформенный графический интерфейс рабочего стола PyQt6 (альтернатива Pirana) для просмотра, сравнения и запуска рабочих процессов NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — Утилиты R для отправки, мониторинга и управления заданиями Slurm HPC непосредственно из R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — Dockerfiles сообщества для воспроизводимых многоверсионных развертываний NONMEM и PsN.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — Кроссплатформенная настройка Docker и сценарии-оболочки для параллельного выполнения NONMEM, PsN и MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — Облегченная оболочка R для вызова NONMEM непосредственно из сценариев R.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — Расширение VS Code для управляющих файлов NONMEM с подсветкой синтаксиса, фрагментами и двуязычными подсказками CN/EN.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — Расширение VS Code, обеспечивающее языковую аналитику, диагностику и наведение документов для NMTRAN/NONMEM.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — Специальный плагин подсветки синтаксиса Vim/Neovim для редактирования потоков управления NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — Минималистичный основной режим Emacs, обеспечивающий подсветку синтаксиса и поддержку редактирования для NONMEM.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — Руководство по установке на китайском языке и сценарии оболочки для инструментов NONMEM, PsN, Pirana и R PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — Локальная рабочая среда PopPK (альтернатива Pirana) для NONMEM+PsN с происхождением модели, диагностикой и отчетностью.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — Рабочая среда NONMEM на французском языке для создания потоков управления, управления запуском, диагностических графиков, VPC и отчетности.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — Пакет R Университета Саара для запуска NONMEM и получения результатов запуска в Windows и Linux.

---

<a name="section-2"></a>

## 2. Открытые инструменты для NLME и ОДУ

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — Платформа R с открытым исходным кодом для моделирования PK/PD NLME населения (FOCE-I, SAEM, nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — Высокоскоростной решатель ОДУ, скомпилированный на языке C, и симулятор клинических испытаний с таблицами событий в стиле NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — Кураторская библиотека опубликованных клинических моделей PopPK/PD и биологических препаратов/TMDD для `nlmixr2` и `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — Добавляет начальную загрузку, пошаговый выбор ковариат и предварительную подгонку к `nlmixr2`.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — Краткий DSL для указания нижнетреугольных блочных ковариационных матриц (IIV/IOV) в `nlmixr2` и `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — Быстрый иерархический симулятор ODE, скомпилированный на C++, на языке R с синтаксисом, вдохновленным NONMEM, для PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — Официальный сопутствующий репозиторий готовых к использованию шаблонов `mrgsolve` ODE, включая модели TMDD и PBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — Ускоряет крупномасштабное моделирование `mrgsolve` за счет параллельного выполнения с помощью `parallel` или `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — Сохраняет результаты моделирования `mrgsolve` в наборах данных Apache Arrow, чтобы уменьшить нагрузку на память при масштабировании.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — Скомпилированный C++ ODE и аналитический симулятор PK/PD, предназначенный для точного клинического дозирования.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — Комплексная среда моделирования R, генерирующая симуляции, оценки, отчеты Word/PPT и приложения Shiny.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — Библиотека фармакометрики Python и инструмент автоматизированной разработки моделей (AMD) для NONMEM и `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — Официальная оболочка R для Pharmpy для автоматизированной разработки моделей и манипулирования потоками управления.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — Библиотека расширения Stan, предоставляющая фармакометрические решения для секционирования/ODE и события NMTRAN для байесовского PopPK/PD.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — Реализация R с открытым исходным кодом алгоритма SAEM для моделирования PK/PD популяции NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Пакет продольного моделирования и визуализации PopPK/PD, взаимодействующий с Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Непараметрическое и параметрическое моделирование PopPK/PD и байесовский механизм дозирования на базе Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — Высокопроизводительная библиотека Rust для аналитического PK/PD/моделирования ODE/SDE, NCA и модельных DSL.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — Вычислительный движок Core Rust, реализующий непараметрические алгоритмы оценки PopPK (NPAG, NPOD, NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — Движок Rust NLME с открытым исходным кодом, поддерживающий FOCE/FOCEI, SAEM, выборку по важности и `.ferx` DSL.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — Собственная среда Python для механистического ODE PK/PD, QSP и иерархического байесовского вывода MIPD.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — Нелинейная регрессия для 1- и 2-камерной внутривенной/внесосудистой ФК с выбором модели AICc и обнаружением выбросов.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — Автоматизированная платформа Python PopPK с инициализацией параметров, моделями с 1/2 отсеками, NCA и GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — Легкий набор инструментов PK/PD только для NumPy для NCA, 1-камерной внутривенной/оральной настройки и моделирования Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Устанавливаемая в формате PIP разделенная библиотека PK (`dtp-pkmodel`) с решением SciPy ODE и сравнительным построением графиков.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — Расширяет моделирование на основе правил PySB с помощью макросов предметной области для моделей PK/PD с 1, 2 и 3 отсеками.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — Многоязычная платформа (ядро Julia + Python API/CLI) для моделирования PK/PD, NLME, NCA и BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — Платформа Julia NLME с открытым исходным кодом, объединяющая механистические ОДУ, модели Маркова, нейронные ОДУ и VPC.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — Легкий, высокоскоростной симулятор Юлии для многокамерной ФК при инфузиях и болюсном дозировании.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — Приложение MATLAB SimBiology с графическим интерфейсом пользователя с открытым исходным кодом для моделирования ФК/ФД, сканирования параметров, подгонки и NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — Аналитически моделирует линейные сегментные фармакокинетические профили и рассчитывает точные значения $C_{\max}$, $T_{\max}$, AUC и $t_{1/2}$.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — Легкое китайское веб-приложение Streamlit для интерактивной подборки параметров ФК по отсекам на основе данных Excel.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — Браузерное приложение для сегментного ФК-моделирования и визуализации на базе WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — Научная студия WebGPU/Wasm на базе браузера со встроенными плагинами моделирования PK, DDI и TDM.

---

<a name="section-3"></a>

## 3. Подготовка данных, CDISC и контроль качества

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — Сквозная подготовка набора данных NONMEM, структурный контроль качества (`NMcheckData`), отслеживание исключений и объединение выходных данных.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — Упрощенные основные фармакометрические расчеты (трапециевидная AUC, CV%) для исследовательских и симуляционных сводок.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — Набор инструментов для сборки данных для объединения областей клинических исследований в готовые к моделированию наборы данных PMx.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — Менеджер спецификаций наборов данных PMx на основе YAML для автоматической проверки, маркировки и генерации `define.pdf`.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — Быстро вычисляет время после последней дозы (TAD) и количество самой последней дозы в сложных записях дозирования.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — Модульный набор инструментов Pharmaverse для создания наборов данных CDISC ADaM, включая `ADPC`, `ADPP` и `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — Практический набор утилит R для манипулирования данными PMx, математических вычислений PK в закрытой форме и анализа выходных данных PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — Анализирует файлы списков NONMEM в аккуратные таблицы параметров и диагностики, включая OFV, номера условий и сокращение ETA.

---

<a name="section-4"></a>

## 4. Некомпартментный анализ, биоэквивалентность, IVIVC и растворение

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — Комплексный механизм R для плотных и разреженных NCA с преобразованием единиц, вменением и поддержкой CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — Интерактивное приложение Shiny для клинических НКА с визуальным выбором $\lambda_z$ и воспроизводимым экспортом сценариев R.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Промышленный пакет R NCA, соответствующий формулам Phoenix WinNonlin и соглашениям CDISC SDTM.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — Генератор отчетов NCA в формате PDF и RTF в нормативном стиле, созданный на основе `NonCompart`.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — Интерактивный веб-интерфейс Shiny без кода для проведения некомпартментного ФК-анализа.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — Статистический анализ биоэквивалентности и оценка размера выборки в перекрестных схемах, воспроизводящих SAS PROC GLM/MIXED.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — Интерактивное приложение Shiny, объединяющее некомпартментный анализ ФК со статистикой биоэквивалентности.
- [cran/bear](https://github.com/cran/bear) `(R)` — Статистический анализ средней биоэквивалентности (ABE) и сравнительной биодоступности для перекрестных и параллельных дизайнов.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — Стандартный пакет R для расчета мощности биоэквивалентности и размера выборки (TOST, RSABE, ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — Пакет оценки биоэквивалентности ABEL, согласованный с EMA, для репликации перекрестных дизайнов сильно варьирующих лекарств.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — Пакет Pure-Python для обработки фармакокинетических данных и статистики перекрестной/параллельной биоэквивалентности.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — Высокопроизводительная библиотека Julia NCA, подходящая для разработки лекарств и постобработки крупномасштабных исследований.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — Пакет Julia для нормативной оценки биоэквивалентности с использованием смешанных эффектов и обобщенных линейных моделей.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — Библиотека анализа Pure-Python PK/PD, поддерживающая NCA с учетом единиц измерения, ввод-вывод NONMEM/ADNCA, аппроксимацию кривой, BE и DDI.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — Механический рабочий процесс IVIVC на основе PBPK, связывающий распределение частиц по размерам и кинетику растворения с пероральным ФК in vivo.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — Выполняет линейный IVIVC уровня A посредством числовой деконволюции и обработки свертки с неравными временными сетками.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — Платформа Python IVIVS, сочетающая растворение GI, раздельные PK ODE и испытания Монте-Карло для прогнозирования BE.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — Сравнение профиля растворения в соответствии с требованиями FDA/EMA с использованием коэффициента сходства ($f_2$) и бутстрепа $f_2$ 90% ДИ.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — Непараметрическое тестирование сходства профиля растворения, включая тесты $f_1$, $f_2$, бутстрап $f_2$, MCR и $T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — Статистические справочные сценарии на китайском языке для исследований биоэквивалентности.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — Плагин Scipion из Испании для компартментальной подгонки, NCA, биоэквивалентности, сходства растворения и рабочих процессов IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — Моделирует распределение мощности и размера выборки для двухэтапных планов биоэквивалентности с промежуточными решениями.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — Использует моделирование для оценки рабочих характеристик адаптивных двухэтапных конструкций биоэквивалентности.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — Пакет исследований Лиссабонского университета, реализующий меры сходства f₂ для Cmax, AUC и профилей концентрации в пилотных исследованиях биоэквивалентности.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — Подходит для смешанных моделей для биоэквивалентности повторного дизайна, с проработанными примерами и каталогом проверки.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — Расширение IBM SPSS, раскрывающее мощность PowerTOST, расчеты размера выборки и CV на основе доверительного интервала.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — Пакет Open Systems Pharmacology R для виртуальной оценки биоэквивалентности с использованием моделей PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Приложение Radboudumc Shiny для NCA, тестирования биоэквивалентности, планирования исследований и экспорта воспроизводимых анализов.

---

<a name="section-5"></a>

## 5. Диагностика, визуализация и автоматизация отчётности

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — Современная система диагностики на основе `ggplot2` для графиков согласия NONMEM/NLME и графиков VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — Классическое средство для построения моделей NONMEM, обеспечивающее диагностику GOF на основе решетки, VPC и графики ковариатного скрининга.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — Мосты `nlmixr2` помещают объекты в стандартные базы данных `xpose` (`xpdb`) для диагностики GOF.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — Встроенные процедуры диагностики и визуального прогнозирования на основе `ggplot2` для `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Стандартизированное построение диагностических графиков GOF и создание отчетов в соответствии с ISOP в Monolix, NONMEM и `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — Стандартизированные, готовые к публикации исследовательские и диагностические графики согласия для фармакометрии.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — Быстрый движок VPC с поддержкой `data.table`, поддерживающий VPC с сегментами/без контейнеров (AQR/LOESS), pcVPC и цензуру BLQ.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — Гибкий пакет R для непрерывных, категориальных и своевременных визуальных прогнозирующих проверок на разных платформах.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — Апостериорная прогностическая проверка (PPC) на основе моделирования, оценивающая модели PopPK/PD с помощью показателей воздействия NCA.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — Автоматизированные ковариатные лесные графики с неопределенностью непосредственно на основе выходных данных NONMEM `.cov`, начальной загрузки PsN или SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — Создает настраиваемые лесные диаграммы с ковариативным эффектом непосредственно на основе параметров модели и `mrgsolve` моделирования.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — Пакет R и приложение Shiny для создания стандартизированных лесных графиков с ковариативным эффектом в отчетах PopPK/PD (см. также [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Исследовательские графические средства Novartis (`ggplot2`) для воспроизводимого построения графиков ФК/ФД и воздействия-реакции.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — Генератор сводных таблиц LaTeX для публикации и подачи заявок, специально разработанный для фармакометрических отчетов.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — Анализирует каталоги запуска NONMEM и спецификации YAML для создания чистых, готовых к составлению отчетов таблиц оценок параметров.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — Автоматизирует сохранение графиков и таблиц со встроенными путями исходного сценария и метками времени для отслеживания нормативных требований.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — Расширение анализа чувствительности локальных и графических параметров для моделей `mrgsolve` PK/PD и QSP.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — Автоматический генератор отчетов Microsoft Word и PowerPoint на основе YAML для соответствия модели `nlmixr2`.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — Модульная рабочая среда Shiny PMx, объединяющая обработку данных, PKNCA, моделирование `rxode2` и отчеты Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — Интерактивная платформа Shiny на базе `mrgsolve` для моделирования PopPK/PD в реальном времени и виртуального исследования популяции.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — Платформа визуализации моделей (Shiny) с редактированием `mrgsolve` в реальном времени, NCA, анализом чувствительности и демографическими данными NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — Автоматизированный генератор фармакометрической инфографики публикационного уровня на основе результатов модели NONMEM IRT.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — Зеркало исходного кода CRAN программного обеспечения под руководством Inserm для нормализованных ошибок распределения прогнозов и диагностики нелинейных моделей смешанных эффектов.

---

<a name="section-6"></a>

## 6. Регуляторная клиническая фармакология, C-QTc, выбор дозы, экспозиция–ответ и FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — Интерактивное приложение для анализа клинической фармакологии FDA США, принимающее данные CDISC SDTM/ADaM для автоматизированных проверок фармакокинетики/безопасности.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Упрощает моделирование концентрации-QTc (C-QTc) в официальном документе Garnett: предварительную обработку, EDA, подгонку LME и диагностику.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Воспроизводимое практическое руководство по анализу C-QTc, в котором реализовано моделирование LME из технического документа Garnett и прогнозы ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — Официальный пакет CiPA in silico сердечной безопасности США FDA для кинетики hERG, Bayesian Hill MCMC и моделирования потенциала действия.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — Модели байесовской логистической регрессии (BLRM) с заимствованиями EXNEX и EWOC для одиночной/комбинированной эскалации фазы I.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — Объектно-ориентированная структура для эскалации дозы фазы I на основе моделей, включая CRM, BLRM и схемы с двумя конечными точками.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — Модульная грамматика для определения правил остановки цепочки и моделирования схем определения дозы BOIN, mTPI-2, CRM и TITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — Одобренная регулирующими органами методология MCP-Mod для планирования, оптимального дизайна и анализа зависимости «доза-эффект» в исследованиях фазы II.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Схема байесовского оптимального интервала (BOIN) для исследований фазы I с одним агентом и комбинированных препаратов в рамках проекта Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — В рамках фазы I/II BOIN-ET с помощью модели разрабатывается совместная оптимизация эффективности и токсичности для определения оптимальной биологической дозы.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — Коллекция дизайнов байесовских клинических исследований в RStan, включая CRM, TITE-CRM и EffTox, бесшовную фазу I/II.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — Одно- и двухпараметрический байесовский метод непрерывной переоценки (CRM) и моделирование рабочих характеристик.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — Базовый пакет R для определения дозы фазы I с помощью CRM и CRM по времени до события (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — Инструменты моделирования байесовского метода и Emax максимального правдоподобия «доза-реакция», адаптированные для анализа диапазона доз фазы II.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — Набор инструментов для байесовского моделирования воздействия-реакции на основе Стэна для бинарных/непрерывных конечных точек и графиков леса решений.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — Конвейер методологического моделирования, демонстрирующий смещение показателей воздействия в онкологических анализах ER и TTE.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — Кураторская библиотека онкологических моделей TGI и ER с транспиляцией в NONMEM, SBML, `rxode2` и Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — Набор инструментов Python для доклинической подборки кривой роста опухоли ксенотрансплантата и расчета TGI%/%T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — Платформа для моделирования клинических испытаний (CTS), независимая от механизма, поддерживающая серверные части `rxode2` и `mrgsolve`.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — Оптимальный план эксперимента для моделей NLME с использованием информационной матрицы Фишера (FIM) для оптимизации отбора проб и дозирования.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — Пакет оптимального проектирования Population FIM, поддерживающий ковариаты, IOV и оптимизацию Федорова-Винна/PSO.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — Приложение PHUSE Shiny, суммирующее пределы воздействия токсических веществ при повторных дозах и межвидовой перевод для обоснования дозы FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — Инструмент аллометрического масштабирования и прогнозирования физиологических фармакокинетических параметров от животного к человеку для раннего прогнозирования FIH.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — Интерактивное приложение Shiny для валидации биоаналитических методов, включая селективность, линейность, гомоскедастичность и LOD/LOQ.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — Веб-приложение Python для регулируемых биоаналитических лабораторий для оценки многодневных калибровочных кривых ЖХ-МС и показателей проверки.

---

<a name="section-7"></a>

## 7. Модельное дозирование (MIPD), TDM, PTA противомикробных средств и TCI

<a name="section-7-1"></a>

### 7.1 Универсальные инструменты MIPD и валидация

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — Проверенная в больнице байесовская вычислительная система TDM/MIPD с открытым исходным кодом, CLI и сервером REST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — Клинический настольный графический интерфейс для интерпретации концентраций лекарств и расчета индивидуальной адаптации дозировки через Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Открытый XML-репозиторий популяционных моделей лекарств PK для лекарств с узким терапевтическим индексом, используемых Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — Привязки Python для `tucuxi-core`, позволяющие прогнозировать PK по сценариям и пакетную ретроспективную оценку TDM.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — Пакет MIPD на основе `rxode2` для оценки MAP-байесовского метода и оптимизации целевой AUC/минимальной дозы.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — Легкий и быстрый механизм MAP-байесовской оценки, построенный на моделях `mrgsolve` PopPK для клинического TDM.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — Готовые к развертыванию шаблоны приложений R Shiny для создания байесовских TDM-калькуляторов на базе `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — Модульный MAP-байесовский механизм оценки параметров, работающий непосредственно на моделях `PKPDsim`.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — Полный байесовский вывод MCMC с помощью Стэна/Торстена, количественно оценивающий апостериорную неопределенность в индивидуальных прогнозах дозирования.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — Стандартизированные клинические фармакологические уравнения для функции почек, дескрипторы массы тела и базовые математические вычисления ФК.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — Оценивает точность прогнозирования и смещение популяционных моделей PK/PD на исторических наборах данных TDM в рамках байесовского прогнозирования.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — Имитирует клинические конечные точки ФК/ФД и показатели достижения целевых показателей в рамках адаптивных протоколов испытаний MIPD.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — Воспроизводимая система внешней оценки для сравнительного анализа опубликованных моделей PopPK/PD на когортах TDM в местных больницах.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — Сопутствующий код CC0 и материалы для опубликованной оценки `posologyr` для индивидуализации дозы на основе модели.

<a name="section-7-2"></a>

### 7.2 PK/PD противомикробных препаратов, PTA/CFR и TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — Автономный браузер PWA для дозирования ванкомицина AUC с помощью Савчука-Заске, двухкамерного байесовского MAP и клинических предупреждений.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — Корейское приложение ванкомицина TDM Shiny, реализующее двухкамерную байесовскую модель дозирования PopPK.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — Приложение Shiny с открытым исходным кодом для моделирования дозирования ванкомицина PopPK и автоматизации TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — Используемый в больнице набор инструментов Excel/VBA для эмпирического дозирования ванкомицина и парного уровня трапециевидной AUC24/MIC.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — Монорепозиторий байесовского симулятора дозирования на основе Shiny, включающий модули MIPD меропенема и пиперациллин-тазобактама.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — Интерактивное клиническое веб-приложение TDM/MIPD Shiny (Университет Берна) для персонализированного дозирования флуклоксациллина.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — Воспроизводимый рабочий процесс моделирования ФК/ФД методом Монте-Карло для оценки совместного PTA и CFR для цефтазидима-авибактама.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — Легкий браузерный калькулятор фармакокинетических доз нетрапециевидных аминогликозидов, разработанный фармацевтом.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — Образовательный калькулятор дозирования гентамицина, демонстрирующий правила клинического фармакокинетического дозирования и проверки безопасности.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — Репозиторий моделей рифампицина PopPK с открытым исходным кодом и интерактивный симулятор дозирования `mrgsolve` Shiny.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — Среды моделирования, совместимые с тренажерными залами, моделирующие достижение целевых показателей PK/PD антибиотиков и бактериальную динамику.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — Учебный больничный симулятор антимикробных препаратов с графиками концентрация-время и индексами ФК/ФД, такими как AUC/MIC и время выше MIC.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — Код исследования Монте-Карло для оценки байесовской оценки AUC ванкомицина с виртуальными пациентами и эталонная реализация модели Готи.

<a name="section-7-3"></a>

### 7.3 Иммунодепрессанты, узкий терапевтический индекс и клинические калькуляторы

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — `mapbayr`-приложение Shiny для точного дозирования бусульфана с учетом модели у педиатрических пациентов с ТГСК.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — Байесовское прогнозирование и моделирование адаптивного дозирования для поддерживающей терапии инфликсимабом при ВЗК (см. также [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — Оценивает концентрацию дигоксина в плазме и статус терапевтического диапазона на основе физиологических переменных и истории приема.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — Комплексный пакет калькуляторов для больничных аптек, охватывающий AUC ванкомицина, аминогликозиды, фенитоин, гепарин и ППП в отделении интенсивной терапии.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — Калькулятор дозировки на основе веса педиатра с нулевой зависимостью на стороне клиента (мг и мл) на основе рекомендаций NZF.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — Интерактивный тренажер для тренировок по ПЗПТ в отделении интенсивной терапии с мониторингом фракции фильтрации в реальном времени и встроенным калькулятором дозирования лекарств.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — Полнофункциональное веб-приложение для поддержки принятия клинических решений, объединяющее дозировку с поправкой на почки и калькуляторы скорости внутривенной инфузии.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — Система автоматического скрининга клинических рецептов с открытым исходным кодом (PASS) с многоуровневыми оповещениями и проверками DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — Коллекция из примерно 24 веб-инструментов для клинических аптек для японских фармацевтов, включая калькуляторы дозирования для почек.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — Автоматизированный расчет эквивалентных доз психотропных препаратов с использованием японских психиатрических стандартов.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — Клиентский SPA для биэкспоненциальных фармакокинетических расчетов и сравнения кривых Plotly для нескольких режимов.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — Двуязычный справочник по египетской медицине с инструментами для педиатрических доз и взаимодействия лекарств.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — Учебное приложение для интенсивной терапии, позволяющее сравнивать оценки функции почек и изучать корректировку почечной дозы отдельных препаратов.

<a name="section-7-4"></a>

### 7.4 Анестезия с TCI, лечение передозировки опиоидов и PK/PD глюкозы и инсулина

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — Библиотека Python с открытым исходным кодом для моделирования TIVA/TCI PK/PD (Shnider, Marsh, Minto, Eleveld, Gepts) и формул LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — Автономное PWA, имитирующее TCI/TIVA для пропофола и ремифентанила с моделированием взаимодействия двух препаратов PD.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — Симулятор ФК/ФД для мультилекарственной анестезии (BIS, MAP, сердечный выброс), служащий эталоном для контроля с обратной связью/RL.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — Комплексный симулятор реакции пациента TIVA, моделирующий 4 препарата, насосы TCI, хирургический стресс и динамику жидкости.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — Реализует алгоритмы скорости инфузии TCI и байесовское обновление с обратной связью для пропофола и ремифентанила PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — Многокамерный симулятор PK на Python, вычисляющий скорость инфузии насоса TCI и кривые зависимости плазмы от места воздействия.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — Автономный трехкамерный симулятор анестезии PK/PD и TCI на основе браузера с диапазонами вариабельности и прогнозированием BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — Автономный PWA, имитирующий ФК рокурония и нервно-мышечную блокаду (TOF) на 5 проверенных клинических моделях.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — Симулятор TCI на месте воздействия для ремимазолама, реализующий модель PK Masui (2022) с экспортом CSV.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Интерактивный симулятор TCI на месте воздействия пропофола, построенный на основе Eleveld (2018) PK/PD.
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — Интерактивная демонстрация фармакокинетики инфузионной терапии FastAPI + Svelte IV («Доктор Доз») с визуализацией насоса.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — Механистическая модель ФК/ФД, разработанная FDA США, имитирующая вызванную опиоидами депрессию дыхания и схемы спасения налоксоном.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — Библиотека C# и API анализируют подписи рецептов в свободном тексте для расчета максимального суточного миллиграммового эквивалента морфина (MME).
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — Реализация на Python одобренного FDA симулятора UVA/Padova для диабета 1 типа, глюкозо-инсулинового ФК/ФД.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — Имитирует метаболическую динамику глюкозы-инсулина человека и ФК инсулина для тестирования искусственной поджелудочной железы с обратной связью.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — Персонализированная идентификация и прогнозирование параметров глюкозы-инсулина UVA/Padova PK/PD на основе CGM и журналов помпы.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — Обучающий симулятор связыванию пропофола и ремифентанила PK/PD с моделью кровообращения Виндкесселя для визуализации артериального давления и BIS во время индукции анестезии.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — Исследовательский симулятор ремимазолама TCI, реализующий модель Eleveld, включая прогнозируемые эффекты BIS, MOAA/S и активных метаболитов.

<a name="section-7-5"></a>

### 7.5 Многокомпартментное отслеживание и динамическая калибровка

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — Трекер PK, ориентированный на конфиденциальность, с 4 калибровочными оценщиками уровня в крови (MAP, EKF, OU-Kalman) и интеграцией MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — Двигатель Native Swift PK, реализующий трехкамерную, двухфазную кинетику депо и модели многомаршрутного поглощения.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — Веб-трекер PK, поддерживающий триггерную кинетику, трехкамерное каскадное поглощение и калибровку Байеса/EKF.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — Многоязычный локальный веб-симулятор для трехкамерных кривых концентрации и времени в реальном времени и визуализации AUC.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — Кроссплатформенный автономный набор инструментов Flutter с многокамерным моделированием ФК-кривой суперпозиции и временной шкалой дозирования.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — Клиентский браузерный симулятор для 3-камерной ФК эстрадиола и байесовского вывода при произвольных режимах дозирования.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — Настольный симулятор Windows для отображения профилей концентрации и времени при различных схемах и составах дозирования гормонов и пептидов.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — Исследовательские блокноты, сочетающие носимые сигналы и упрощенную ФК глюкокортикоидов для оценки несоответствия между физиологической потребностью и воздействием препарата.

---

<a name="section-8"></a>

## 8. PBPK, IVIVE, лекарственные взаимодействия и особые группы пациентов

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — Флагманская платформа моделирования PBPK всего тела с открытым исходным кодом, учитывающая физиологию взрослых, детей и особых групп населения.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — Многомасштабное биомоделирование и механистический инструмент QSP/PBPK, дополняющий PK-Sim для создания пользовательских реакционных сетей.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — Базовый вычислительный механизм, структуры данных и ядро ​​моделирования, используемые во всем пакете OSP Suite.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — Программный интерфейс R для автономного пакетного моделирования PK-Sim/MoBi, анализа параметров и составления отчетов.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — Программный интерфейс MATLAB для пакетного моделирования и идентификации параметров моделей PK-Sim и MoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — Автоматизирует стандартизированные рабочие процессы квалификации, диагностики и нормативные отчеты для моделей OSP PBPK/QSP.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — Программная оценка параметров, оптимизация и анализ неопределенностей для моделей PK-Sim и MoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — Объектно-ориентированная среда визуализации R (`tlf`) для стандартизированных таблиц, списков и квалификационных показателей.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — Общий пакет утилит, обеспечивающий проверку, проверку типов и вспомогательные процедуры для пакетов OSP R.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — Рецензируемая библиотека квалифицированных моделей веществ PBPK с открытым исходным кодом и отчетов об их оценке.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — Централизованное хранилище автоматически составляет отчеты о квалификации PBPK для всей платформы (DDI, педиатрия, транспортеры).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — План квалификации PBPK нормативного уровня и наборы данных для оценки лекарственного взаимодействия, опосредованного CYP3A4.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — Официальный квалификационный пакет OSP, подтверждающий педиатрическое масштабирование и онтогенез фермента CYP3A4 от младенцев до подростков.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — Модель PBPK всего тела и отчет об оценке ванкомицина с упором на СКФ-опосредованный почечный клиренс.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — Валидированная модель вориконазола PBPK для всего тела, отражающая нелинейный метаболизм и эффекты CYP2C19/CYP3A4.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — Моделирование PBPK всего тела клинически важных взаимодействий между вориконазолом и такролимусом.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — Схема PBPK для всего тела при беременности, включающая физиологию беременности и перенос плаценты от матери к плоду.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — Строительные блоки PBPK в период лактации для моделирования попадания лекарств в грудное молоко и системного воздействия на младенцев.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — Рецензируемый репозиторий моделей PBPK и DDI/DDGI, поддерживаемый Саарским университетом.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — Интегрирует оценку параметров SAEM NLME с моделями PBPK/QSP всего тела OSP Suite.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Стандартизированный пакет рабочих процессов R для управления многосценарными проектами PBPK/QSP пакета OSP Suite с помощью шаблонов Excel.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Официальные сценарии Certara R для программного управления симулятором Simcyp и анализа выходных данных PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — Высокопроизводительный рабочий процесс R (`SimRFlow`), запрашивающий свойства ChEMBL/PubChem для пакетных запусков Simcyp PBPK.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — Высокопроизводительный пакет токсикокинетики (`httk`) для общего моделирования PBPK, коэффициентов разделения и IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — Интерактивная платформа Shiny (`PLETHEM`), объединяющая `httk` и `deSolve` для высокопроизводительной PBPK, IVIVE и обратной дозиметрии.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — Внедряет и тестирует методы коэффициента распределения тканей ($K_p$) (Роджерса и Роуленда, Бережковского и т. д.) в `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — Репозиторий семинаров, содержащий практические шаблоны кода `mrgsolve` и тематические исследования для PBPK и QSP всего тела.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — Сопутствующий код для моделирования `mrgsolve` PBPK/QSP, включая прозрачные сценарии расчета Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Рабочие процессы моделирования байесовской иерархии PBPK с открытым исходным кодом с использованием Джулии (Turing.jl), Стэна/Торстена и Р.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — Модель PBPK всего тела с открытым исходным кодом (PBPKedu), прозрачно написанная на `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — Среда моделирования и составления отчетов Python, построенная на `libRoadRunner` для воспроизводимых моделей SBML PBPK.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — Модель глимепирида SBML PBPK всего тела, явно моделирующая почечную недостаточность, цирроз печени и генетику CYP2C9.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — Совмещенная модель дапаглифлозина PBPK/PD SBML для оценки гепаторенальной недостаточности и экскреции глюкозы с мочой.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — Модель перорального PBPK с двумя Python/R, отражающая метаболизм первого прохождения в печени и чувствительность к связыванию белков ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — Официальный рабочий процесс MathWorks, объединяющий дескрипторы Python/RDKit с MATLAB SimBiology для моделирования перорального усвоения.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — Модель MATLAB SimBiology/SBML PBPK всего тела для радиофармпрепаратов, нацеленных на PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — Академический инструмент физиологического моделирования/PBPK на основе R для моделирования метаболических и транспортных DDI.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — Анализ глобальной чувствительности с учетом корреляции для моделей PK-Sim и MoBi, включая скалярные конечные точки PK и полные профили концентрации во времени.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — Создает модульные модели PBPK/PD всего тела в SBML путем объединения общей физиологии с компонентами, специфичными для конкретных соединений.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — Рабочий процесс перорального применения PBBM, соединяющий оценку растворимости, модели растворения in vitro и моделирование PBPK, с достоверным примером.

---

<a name="section-9"></a>

## 9. Биопрепараты, TMDD, ADC, CAR-T, иммуногенность и QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Модели PBPK всего тела с использованием биологических препаратов с кодом/mAb с рециркуляцией FcRn и лимфатическими сосудами у Джулии и Р.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — Модель PBPK всего тела для конъюгата антитело-лекарственное средство (ADC) BAY-794620, отражающая расположение макромолекул.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — Механистическое моделирование критериев связывания, фармакокинетики, идентифицируемости и оптимального контроля для биспецифических активаторов Т-клеток (TCE).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — Многомасштабная модель PBPK для лечения рака, кодируемая мРНК BiTE, с учетом трафика, трансляции и ПК антител.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — Каркас SimBiology PBPK для доставки липидных наночастиц (LNP) и терапии антителами, кодируемыми мРНК.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — Платформа для открытия небольших образцов circRNA, включающая первую 6-камерную механистическую модель circRNA PK (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — Пространственно-временной 3D-симулятор ФДЭ, моделирующий истощение CAR-T, утечку антигена и гипоксию в солидных опухолях.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — Конвейер ODE на Pure-Python для кинетики уничтожения эффекторов-мишеней CAR-T, истощения Т-клеток и прогнозирования ответа.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — Высокопроизводительная агентная платформа, моделирующая транспортировку, инфильтрацию и уничтожение опухолевых органоидов CAR-T.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — Механический инструмент FDA США, прогнозирующий пролиферацию Т-клеток ex vivo и иммуногенность MHC-II/риск ADA для биологических препаратов.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — Коллекция Джулии с открытым исходным кодом, реконструирующая и проверяющая опубликованные модели клеточной кинетики PK/PD, QSP и CAR-T.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — Набор инструментов BMS MATLAB, стандартизирующий рабочие процессы SimBiology QSP, анализ глобальной чувствительности и калибровку VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — Приложение Genentech SimBiology с графическим интерфейсом, обеспечивающее воспроизводимую калибровку модели QSP, создание виртуальной популяции и диагностику.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — Виртуальная популяционная система Pfizer QSP с выборкой проб Метрополис-Хастингс и продольной калибровкой эффективности онкологических исследований.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — Механистическая многомасштабная иммуноонкологическая платформа QSP, моделирующая опухолево-иммунные взаимодействия и методы лечения контрольных точек.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — Библиотека жестких решателей ОДУ с графическим ускорением от NVIDIA BioNeMo для сверхбыстрого крупномасштабного моделирования QSP VPop.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — Символьная реакционная сеть DSL компилирует механистические модели QSP в высокопроизводительные решатели ODE/SDE/прыжка.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — Платформа Python на основе правил для модульной биохимической сигнализации и моделей QSP, генерирующих реакционные сети и ODE.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — Системная биология Python и среда QSP, сочетающая определения модели Antimony с симуляцией libRoadRunner SBML.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — Комплексный симулятор Pathway Simulator с открытым исходным кодом, поддерживающий детерминистическое/стохастическое моделирование и оценку параметров для SBML QSP.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — Компилятор COSBI и Университета Тренто переводит научные модели MATLAB в оптимизированный C для повторного моделирования QSP.

---

<a name="section-10"></a>

## 10. ИИ, ML, SciML и RL в клинической фармакологии и фармакометрии

<a name="section-10-1"></a>

### 10.1 LLM-агенты, MCP, RAG и извлечение знаний

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — Агентская платформа с открытым исходным кодом, предоставляющая функции фармакометрики R как API REST и сервер MCP для LLM.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — Интегрирует Claude Code в рабочие процессы фармакометрии для анализа фармакокинетики населения и написания сценариев на основе искусственного интеллекта.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — Сервер MCP для RStudio IDE, позволяющий агентам LLM запускать сценарии фармакометрии R и собирать диагностические графики.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — Кураторская библиотека управляющих потоков NONMEM PopPK/PD, разработанная и отлаженная совместно с LLM в качестве эталона кодирования.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — Пакет агентов LLM с открытым исходным кодом (включая Talk2BioModels) для запроса и моделирования системных фармакологических моделей.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — Сервер MCP, соединяющий агентов LLM напрямую с этикетками лекарств openFDA, FAERS, Orange Book и Purple Book.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — Местный помощник RAG индексирует техническую документацию PK-Sim и MoBi и строительные блоки для устранения неполадок PBPK.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — Стандартный сервер Python MCP, содержащий многокамерные алгоритмы PK для регистрации доз и запросов ИИ-агента.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Плагин Claude Code, помогающий клиническим фармакологам разрабатывать протоколы фазы 1 (FIH, SAD/MAD, DDI) и ICF.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — Агентская среда выполнения RAG LangGraph для научно обоснованной информации о DDI, фармакогеномике (PGx), ADR и маркировке FDA.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — Каналы для извлечения знаний, тонкой настройки LLM и сравнительного анализа для прогнозирования взаимодействия лекарств (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — Приложение Hybrid RAG анализирует официальные этикетки лекарств FDA и перекрестно ссылается на сигналы FAERS для вопросов и ответов по клинической безопасности.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — Автономный агент RAG LangGraph + ChromaDB с перекрестными ссылками на метки FDA, PubMed и рекомендации для запросов DDI.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — Многоагентная система LLM с расширенными возможностями RAG от Genentech, опрашивающая базы биомедицинских знаний для обоснования молекулярных свойств.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — Классификатор бинарного текста NLP/ML автоматически проверяет биомедицинскую литературу на предмет исследований ФК-параметров in vivo.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — Анализирует вставленные XML-файлы официального японского пакета PMDA для извлечения параметров ФК и построения кривых предполагаемой концентрации.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — Конвейер интеллектуального анализа текста с помощью LLM, стандартизирующий фармакокинетические данные из нескольких источников (> 1000 препаратов) с моделями прогнозирования периода полураспада.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — REST API для фармаконадзора, обеспечивающий проверку рецептов и анализ фармакокинетического взаимодействия лекарств.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — Мультимодальная биомедицинская среда LLM и агентов со встроенными инструментами прогнозирования ADMET и анализа DDI.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — Агент для разработки лекарств на естественном языке, объединяющий ADMET-AI для клиренса, абсорбции, метаболизма и скрининга токсичности.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — Нормализует названия лекарств с помощью RxNorm и извлекает доказательства взаимодействия из этикеток лекарств FDA с помощью [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — Учебный проект Университета Бари, сочетающий функции онтологии ChEBI и случайные леса для классификации тяжести взаимодействия лекарств.

<a name="section-10-2"></a>

### 10.2 PINN, нейронные ОДУ, UDE и SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Применяет нейронные ODE для клинического прогнозирования фармакокинетики при невидимых режимах дозирования, сравнивая с NLME и LSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — Кодовая база нейронного ОДУ для продольного прогнозирования концентрации ФК во времени с использованием ковариат пациента.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — Интерпретируемая структура Neural ODE с предварительно обученными весами для обобщаемого прогнозирования фармакокинетической кривой на основе данных.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — Сквозной конвейер PMx, объединяющий трансформаторы, нейронные ODE и случайные эффекты VAE с VPC.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — Модели глубоких отсеков, сочетающие ограничения ОДУ по отсекам с нейронными сетями для ковариатного обучения.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — Официальный семинар PAGE, демонстрирующий DeepPumas (DeepNLME), встраивающий нейронные ODE и UDE в модели PopPK/PD.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — Репозиторий Fraunhofer SCAI сравнивает SciML с механистическим PopPK и классическим ML для прогнозирования ФК онкологии.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — Нейронные сети, основанные на модели отсеков (PINN/fPINN), фиксирующие аномальную диффузию и изменяющиеся во времени PK/PD.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — Открытый, воспроизводимый эталонный тест нейронной сети, основанной на физике (CMT-PINN), на общедоступных данных ФК in vivo.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — Ускоряет калибровку виртуальной совокупности QSP за счет объединения выводов NLME с суррогатными моделями машинного обучения.

<a name="section-10-3"></a>

### 10.3 RL и глубокое обучение для точного дозирования и TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — Оффлайн глубокий RL (`smdbcq`) обучен на данных исследования COMBINE-AF для оптимизации последовательного дозирования варфарина.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — Контекстуальный многорукий бандит (Линейный-UCB) RL для индивидуального дозирования варфарина с учетом клинических и генотипических особенностей.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — Скрипты машинного обучения, прогнозирующие стабильные поддерживающие дозы варфарина с использованием фармакогенетических и клинических ковариат.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — Интегрирует популяционную PBPK с обучением с подкреплением для оптимизации дозировки беназеприла в когортах с почечной недостаточностью.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — Сочетает 3D-симулятор опухоли PDE с Gymnasium/SB3 для глубокого RL индивидуального дозирования химиотерапии под физическим руководством.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — Рекуррентная нейронная сеть (PK-RNN-V), использующая продольные данные дозирования/лабораторные записи EHR для прогнозирования TDM ванкомицина.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — Гибридная авторегрессионная РНН + механистическая двухкамерная ПК-головка (PKRNN-2CM) для интерпретируемого прогнозирования ванкомицина.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — Конвейер ML с объяснимостью SHAP, прогнозирующий начальные дозы ванкомицина для достижения целевой AUC (400–600 мг·ч/л).
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — Сквозной конвейер LSTM с учетом внимания и времени с синтетическим дополнением данных для прогнозирования минимального уровня такролимуса.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — Модульный конвейер глубокого обучения GRU и приложение Streamlit для прогнозирования минимального уровня такролимуса и корректировки дозы.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — Рекуррентная нейронная сеть прогнозирует траектории активированного частичного тромбопластинового времени (АПТВ) во время внутривенной терапии гепарином.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — Сопроводительный код статьи, сравнивающий подходы машинного обучения и номограмму Pmetrics для оценки начальной дозы даптомицина.

<a name="section-10-4"></a>

### 10.4 Автоматизация фармакометрии, ковариаты с ML и синтетические данные

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — Автоматизирует структурный и ковариатный выбор NONMEM/NLME PopPK/PD с использованием GA, RF, GBRT, гауссовских процессов и PSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — Платформа CPT:PSP AutoML компании Genentech, упрощающая сквозное моделирование и интерпретируемость для клинической фармакологии.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — Применяет значения SHAP к моделям машинного обучения, чтобы вывести оптимальные математические функциональные формы ковариат пациентов при фармакокинетическом моделировании.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — Использует дифференцируемый выбор нейронных функций Stochastic Gates для автоматизации и ускорения ковариатного скрининга PopPK.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — Прототип нейронной символической регрессии для автоматического обнаружения структуры фармакометрических ковариат.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — Сравнивает ML с традиционными PMx/GWAS для многомерного вменения и выбора ковариат SNP в PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — Оценивает сохраняющие конфиденциальность генераторы синтетических данных о пациентах (Avatar, VAE, CTGAN) для когорт клинической фармакологии.

<a name="section-10-5"></a>

### 10.5 Прогнозирование PK человека и ADME с помощью ML/DL

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — Система глубокого обучения Novartis, прогнозирующая полные профили концентрации в плазме во времени и ФК по компартментам на основе SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — Двухэтапный конвейер машинного обучения, объединяющий химические дескрипторы и прогнозируемую фармакокинетику животных для прогнозирования CL, Vdss, t1/2 и fu человека.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — Быстрая платформа GNN на базе Chemprop, обученная на тестах TDC, позволяет прогнозировать более 40 свойств ADMET и PK в масштабе.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — Мультимодальная структура глубокого обучения с подструктурой перекрестного внимания, прогнозирующая пероральный PK человека (CL/F, Vz/F, t1/2, AUC, F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — Сочетает GNN (Chemprop/D-MPNN) и ансамблевый ML с рабочими процессами PBPK для прогнозирования низкомолекулярной ФК человека.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — Деревья решений с градиентным усилением, прогнозирующие фармакокинетические параметры IV IV человека (CL, Vd, t1/2, MRT, fu) на основе 1352 соединений.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — Обогащает модели молекулярных основ посредством последовательного многозадачного обучения под руководством ADME PK.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — Интегрирует минимальный PBPK/TMDD с древовидными классификаторами ML для оценки ранней целевой фармакологии моноклональных антител и осуществимости PK/PD.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — Система моделирования PBPK с помощью искусственного интеллекта, прогнозирующая доставку наночастиц в опухоль и фармакокинетику тканей.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — Промышленный эталонный код и наборы данных Biogen для перспективной проверки ML/DL на конечных точках ADME in vitro.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — Масштабируемые открытые архитектуры и конвейеры машинного обучения для воспроизводимого прогнозирования конечных точек ADMET и DMPK.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — Многозадачный GNN обучился прогнозированию ингибирования ChEMBL 5 основных изоформ CYP450 для скрининга устойчивости к DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Интегрирует набор данных Lombardo Human IV PK с конвейерами моделирования QSP/PK для разработки генеративных лекарств.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — Исследовательские блокноты Университета медицинских наук Шахида Бехешти, позволяющие оценить несвязанную фракцию плазмы на основе молекулярных дескрипторов и отпечатков пальцев.

---

<a name="section-11"></a>

## 11. Открытые клинические PK-данные, бенчмарки и каталоги

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — Открытая база данных фармакокинетики FAIR (PK-DB), содержащая клинические фармакокинетические кривые, генотипы и поражения органов с помощью API.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — Кураторские оцифрованные клинические профили зависимости концентрации ФК от времени и наборы данных DDI из литературы для квалификации PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — Стандартные контрольные и учебные наборы данных PopPK/PD (одно- и двухкамерное болюсное введение/инфузия) для `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — Курировал готовые к использованию наборы фармакокинетических и фармакодинамических данных для сравнительного анализа и обучения M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — Реальные и смоделированные наборы данных ФК для однократного/многократного введения, структурированные для проверки реализаций программного обеспечения NCA и ФК.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — Стандартизированные наборы эталонных данных ADME/PK (CL, t1/2, Caco-2, PPB, CYP) с поддержкой искусственного интеллекта и таблицами лидеров.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — Очищенный, добытый в ходе LLM набор эталонных показателей недвижимости ADMET и PK, охватывающий поглощение, PPB, BBB, CYP и очистку.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — Поддерживаемый ISOP каталог университетских программ по фармакометрике, журналов, конференций, учебных пособий и учебников.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — Курируемый сообществом список статей, инструментов и ресурсов по AI/ML для фармакометрики, PBPK и QSP.

---

<a name="section-12"></a>

## 12. Открытые учебники и многоязычные практикумы

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — Официальное открытое руководство PumasAI, охватывающее клиническую подготовку ФК, NCA, согласованное с FDA/EMA, и рабочие процессы непрерывного сбора данных в Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — Корейский учебник с открытым исходным кодом, обучающий практической NCA и оценке биоэквивалентности в R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — Образовательный код, демонстрирующий алгоритмы оценки NLME (FO/FOCE/FOCE-I), соединяющие R и NONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — Сопутствующий репозиторий для фармакокинетики с R с воспроизводимыми сценариями и приложением ванкомицина TDM Shiny.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — Сопутствующий репозиторий для фармакометрики с NONMEM и R с проверенными потоками управления NONMEM и кодом R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — Семинар PIPET по фармакометрии для начинающих, посвященный кодированию NONMEM, подготовке набора данных, ковариатам и связи PK-PD.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — Открытый учебник, объясняющий ADME, клиренс, распределение, NCA и компартментарную ФК для разработки лекарств.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — Интернет-сборник нормативных руководств и практик валидации корейской популяционной фармакокинетики MFDS.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Проекты Capstone, демонстрирующие, как превратить механистические модели QSP ODE в интерактивные информационные панели R Shiny.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — Интерактивный курс Jupyter Notebook университетского уровня, охватывающий секционный PK, PBPK и оптимизацию дозирования.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — Учебные пособия по структурированному R для клинической фармации и анализа фармакометрических данных от Саарского университета.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — Образовательное веб-приложение на французском языке для изучения и расчета фундаментальных концепций фармакокинетики.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — Португальский учебник по ООР, охватывающий фармацевтическую математику, разведение, биоэквивалентность и вычислительную фармакокинетику.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — Курсовая работа ENSAI с использованием французских материалов и рабочих примеров нелинейного моделирования PK/PD со смешанными эффектами.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Рабочая тетрадь по дифференциальным уравнениям на испанском языке с отработанным упражнением по фармакокинетическому дозированию в Джулии.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — Интерактивный однокамерный обучающий симулятор, сравнивающий пероральное и внутривенное болюсное дозирование, повторные дозы и индивидуальную вариабельность.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — Образовательное приложение Shiny Саарского университета для простого фармакокинетического моделирования.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — Японский семинар `nlmixr2` и `rxode2`, посвященный выбору отсеков, ковариатам и диагностике с использованием моделируемых ФК-данных моноклональных антител.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — Двуязычный обучающий тренажер Shiny для линейного однокамерного ПК.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Двуязычный обучающий симулятор КТ-контрастирования, использующий компартментарную модель Бэя для построения кривых улучшения состояния сосудов и органов.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — Русскоязычный научно-педагогический тренажер с ПК-компонентом для отслеживания усвоения, выведения и концентрации.

---

## Отказ от ответственности

Этот каталог представляет собой личную независимую подборку общедоступных репозиториев GitHub с открытым исходным кодом. Он предназначен для ознакомления и обучения. Мнения и выбор автора не отражают позицию его работодателя или связанных с ним организаций. Включение репозитория не означает одобрения, валидации или рекомендации программного обеспечения, поставщика либо метода клинического дозирования и не является медицинской или регуляторной консультацией. Перед использованием каждого ресурса проверьте его лицензию, статус валидации и соответствие нормативным требованиям.
