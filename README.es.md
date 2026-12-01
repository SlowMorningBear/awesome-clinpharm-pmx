# Recursos de farmacocinética clínica y farmacometría (ClinPharm y PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | **Español** | [Português](README.pt.md) | [Italiano](README.it.md) | [Deutsch](README.de.md) | [Русский](README.ru.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [فارسی](README.fa.md)

> Directorio multilingüe de **370 repositorios de código abierto en GitHub** sobre farmacocinética clínica, farmacometría e inteligencia artificial aplicada a ambas disciplinas. Reúne herramientas, código de investigación, conjuntos de datos y materiales didácticos.

Las descripciones de los proyectos se han traducido automáticamente.

---

## Índice

- [1. Flujos de trabajo, editores y orquestación](#section-1)
- [2. Motores de código abierto para NLME y EDO](#section-2)
- [3. Preparación de datos, CDISC y control de calidad](#section-3)
- [4. Análisis no compartimental, bioequivalencia, IVIVC y disolución](#section-4)
- [5. Diagnóstico, visualización e informes automatizados](#section-5)
- [6. Farmacología clínica regulatoria, C-QTc, selección de dosis, exposición-respuesta y FIH](#section-6)
- [7. Dosificación de precisión (MIPD), monitorización terapéutica (TDM), PTA de antimicrobianos y TCI](#section-7)
  - [7.1 Motores generales de MIPD y validación](#section-7-1)
  - [7.2 PK/PD de antimicrobianos, PTA/CFR y TDM](#section-7-2)
  - [7.3 Inmunosupresores, margen terapéutico estrecho y calculadoras hospitalarias](#section-7-3)
  - [7.4 Anestesia con TCI, tratamiento de sobredosis de opioides y PK/PD glucosa-insulina](#section-7-4)
  - [7.5 Seguimiento multicompartimental y calibración dinámica](#section-7-5)
- [8. PBPK, IVIVE, interacciones farmacológicas y poblaciones especiales](#section-8)
- [9. Biológicos, TMDD, ADC, CAR-T, inmunogenicidad y QSP](#section-9)
- [10. IA, ML, SciML y RL en farmacología clínica y farmacometría](#section-10)
  - [10.1 Agentes LLM, MCP, RAG y extracción de conocimiento](#section-10-1)
  - [10.2 PINN, EDO neuronales, UDE y SciML](#section-10-2)
  - [10.3 RL y aprendizaje profundo para dosificación de precisión y TDM](#section-10-3)
  - [10.4 Farmacometría automatizada, covariables mediante ML y datos sintéticos](#section-10-4)
  - [10.5 Predicción de PK humana y ADME mediante ML/DL](#section-10-5)
- [11. Datos abiertos de PK clínica, bancos de pruebas y directorios](#section-11)
- [12. Libros abiertos y talleres multilingües](#section-12)

---

<a name="section-1"></a>

## 1. Flujos de trabajo, editores y orquestación

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — Kit de herramientas Core CLI que automatiza flujos de trabajo NONMEM (bootstrapping, SCM, VPC, SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — Motor de ejecución CLI multiplataforma e independiente del programador para ejecuciones NONMEM (local, Slurm, SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — Paquete R para gestión de ejecuciones NONMEM, seguimiento de ascendencia de modelos y registros de ejecuciones reproducibles.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — Extiende `bbr` para gestionar, ejecutar y resumir modelos farmacométricos bayesianos utilizando Stan y NONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — Analizador y serializador R de bajo nivel para leer y editar mediante programación flujos de control NONMEM.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — Automatiza la documentación de validación de software regulatorio (planes, matrices de trazabilidad, resúmenes de pruebas) para paquetes R.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — Administrador de dependencias CLI para instalar y seleccionar entornos de paquetes R aislados y reproducibles.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — Interfaz R perfecta para ejecutar simulaciones NONMEM directamente desde flujos de control de estimación existentes sin ediciones manuales.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — Puente entre motores que traduce modelos `nlmixr2`/`rxode2` a NONMEM, Monolix, PKNCA y PopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — Analiza y convierte flujos de control y salidas NONMEM en modelos `rxode2` o `nlmixr2`.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Importa y traduce modelos y resultados de Monolix `.mlxtran` en objetos `rxode2`/`nlmixr2`.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — Construye mediante programación modelos farmacométricos a partir de componentes básicos de R y los compila en flujos de control NONMEM.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Metapaquete e instalador que unifica los paquetes farmacométricos R de código abierto de Certara y las aplicaciones Shiny.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Interfaz R programable estilo tidyverse para ejecutar el motor de estimación Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Automatiza la construcción de modelos Monolix, la búsqueda estadística de covariables y la evaluación de convergencia desde R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — Convierte RStudio en un entorno de desarrollo de modelos NONMEM integrado y basado en scripts con flujos de trabajo canalizados.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — Utilidades Fast Go CLI para analizar archivos de salida NONMEM `.lst` y administrar envíos de ejecuciones.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — GUI de escritorio PyQt6 multiplataforma (alternativa a Pirana) para explorar, comparar y ejecutar flujos de trabajo NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — Utilidades de R para enviar, monitorear y administrar trabajos de Slurm HPC directamente desde R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — Dockerfiles comunitarios para implementaciones reproducibles de múltiples versiones NONMEM y PsN.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — Scripts de configuración y contenedor de Docker multiplataforma para ejecución paralela NONMEM, PsN y MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — Contenedor R ligero para invocar NONMEM directamente desde scripts R.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — Extensión VS Code para archivos de control NONMEM con resaltado de sintaxis, fragmentos e información sobre herramientas bilingüe CN/EN.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — Extensión VS Code que ofrece inteligencia lingüística, diagnósticos y documentos flotantes para NMTRAN/NONMEM.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — Complemento dedicado de resaltado de sintaxis de Vim/Neovim para editar flujos de control NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — Modo principal minimalista de Emacs que proporciona resaltado de sintaxis y soporte de edición para NONMEM.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — Guía de instalación en chino y scripts de shell para herramientas NONMEM, PsN, Pirana y R PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — Banco de trabajo PopPK local (alternativa a Pirana) para NONMEM+PsN con linaje de modelos, diagnósticos e informes.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — Banco de trabajo NONMEM en francés para la creación de flujos de control, gestión de ejecuciones, gráficos de diagnóstico, VPC y generación de informes.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — Paquete R de la Universidad de Saarland para iniciar NONMEM y recuperar resultados de ejecución en Windows y Linux.

---

<a name="section-2"></a>

## 2. Motores de código abierto para NLME y EDO

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — Marco R de código abierto para modelado NLME PK/PD de población (FOCE-I, SAEM, nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — Simulador de ensayos clínicos y solucionador de ODE compilado en C de alta velocidad con tablas de eventos de estilo NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — Biblioteca seleccionada de modelos clínicos publicados de PopPK/PD y productos biológicos/TMDD para `nlmixr2` y `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — Agrega arranque, selección de covariables paso a paso y ajustes precondicionados a `nlmixr2`.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — DSL conciso para especificar matrices de covarianza de bloques triangulares inferiores (IIV/IOV) en `nlmixr2` y `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — Simulador rápido de ODE jerárquico compilado en C++ en R con sintaxis inspirada en NONMEM para PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — Repositorio oficial complementario de plantillas ODE `mrgsolve` listas para ejecutar, incluidos los modelos TMDD y PBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — Acelera simulaciones `mrgsolve` a gran escala mediante ejecución paralela fragmentada con `parallel` o `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — Almacena resultados de simulación `mrgsolve` en conjuntos de datos de Apache Arrow para reducir la sobrecarga de memoria a escala.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — Simulador PK/PD analítico y ODE compilado en C++ diseñado para una dosificación clínica de precisión.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — Marco de modelado R de extremo a extremo que genera simulaciones, estimaciones, informes Word/PPT y aplicaciones Shiny.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — Biblioteca farmacométrica de Python y herramienta de desarrollo automatizado de modelos (AMD) en NONMEM y `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — Envoltorio oficial de R para Pharmpy para el desarrollo automatizado de modelos y la manipulación del flujo de control.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — Biblioteca de extensión Stan que proporciona solucionadores de EDO/compartimentales farmacométricos y eventos NMTRAN para PopPK/PD bayesiano.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — Implementación R de código abierto del algoritmo SAEM para el modelado PK/PD de población NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Paquete de simulación y visualización longitudinal PopPK/PD que interactúa con Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Modelado PopPK/PD paramétrico y no paramétrico y motor de dosificación bayesiano impulsado por Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — Biblioteca Rust de alto rendimiento para simulación analítica PK/PD/ODE/SDE, NCA y modelos DSL.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — Motor computacional Core Rust que implementa algoritmos de estimación PopPK no paramétricos (NPAG, NPOD, NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — Motor Rust NLME de código abierto que admite FOCE/FOCEI, SAEM, muestreo de importancia y un `.ferx` DSL.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — Marco nativo de Python para inferencia mecanicista ODE PK/PD, QSP e MIPD bayesiano jerárquico.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — Regresión no lineal para farmacocinética intravenosa/extravascular de 1 y 2 compartimentos con selección del modelo AICc y detección de valores atípicos.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — Marco automatizado Python PopPK con inicialización de parámetros, modelos de 1/2 compartimentos, NCA y GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — Kit de herramientas PK/PD ligero exclusivo de NumPy para NCA, adaptación intravenosa/oral de 1 compartimento y modelado Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Biblioteca PK compartimental instalable por Pip (`dtp-pkmodel`) con resolución SciPy ODE y trazado comparativo.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — Amplía el modelado basado en reglas de PySB con macros de dominio para modelos PK/PD de 1, 2 y 3 compartimentos.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — Plataforma multilenguaje (Julia core + Python API/CLI) para simulación PK/PD, NLME, NCA y BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — Marco Julia NLME de código abierto que combina EDO mecanicistas, modelos de Markov, EDO neuronales y VPC.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — Simulador Julia, liviano y de alta velocidad, para PK multicompartimento bajo infusiones y dosificación en bolo.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — Aplicación GUI MATLAB SimBiology de código abierto para simulación PK/PD, escaneo de parámetros, ajuste y NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — Simula analíticamente perfiles PK compartimentales lineales y calcula $C_{\max}$, $T_{\max}$, AUC y $t_{1/2}$ exactos.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — Aplicación web ligera china Streamlit para el ajuste interactivo de parámetros PK compartimentales a partir de datos de Excel.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — Aplicación de visualización y modelado PK compartimental basada en navegador con tecnología WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — Estudio científico WebGPU/Wasm basado en navegador con complementos de simulación compartimentales PK, DDI y TDM integrados.

---

<a name="section-3"></a>

## 3. Preparación de datos, CDISC y control de calidad

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — Preparación de conjuntos de datos NONMEM de extremo a extremo, control de calidad estructural (`NMcheckData`), seguimiento de exclusiones y fusión de resultados.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — Cálculos farmacométricos esenciales ligeros (AUC trapezoidal, CV%) para resúmenes exploratorios y de simulación.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — Conjunto de herramientas de ensamblaje de datos para consolidar dominios de ensayos clínicos en conjuntos de datos PMx listos para modelar.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — Administrador de especificaciones de conjuntos de datos PMx basado en YAML para validación, etiquetado y generación `define.pdf` automatizados.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — Calcula rápidamente el tiempo después de la última dosis (TAD) y la cantidad de dosis más reciente en registros de dosificación complejos.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — Caja de herramientas modular de Pharmaverse para crear conjuntos de datos CDISC ADaM que incluyen `ADPC`, `ADPP` y `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — Práctico paquete de utilidades R para manipulación de datos PMx, matemáticas PK de forma cerrada y análisis de salida PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — Analiza archivos de listado NONMEM en parámetros ordenados y tablas de diagnóstico, incluidos OFV, números de condición y contracción de ETA.

---

<a name="section-4"></a>

## 4. Análisis no compartimental, bioequivalencia, IVIVC y disolución

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — Motor R integral para NCA denso y disperso con conversión de unidades, imputación y soporte CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — Aplicación interactiva pharmaverse Shiny para NCA clínico con selección visual $\lambda_z$ y exportación de script R reproducible.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Paquete R NCA de potencia industrial alineado con las fórmulas Phoenix WinNonlin y las convenciones CDISC SDTM.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — Generador de informes NCA RTF y PDF de estilo normativo integrado sobre `NonCompart`.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — Interfaz web Shiny interactiva sin código para ejecutar análisis PK no compartimentales.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — Análisis estadístico de bioequivalencia y estimación del tamaño de la muestra en diseños cruzados que replican SAS PROC GLM/MIXED.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — Aplicación interactiva Shiny que integra el análisis no compartimental de PK con estadísticas de bioequivalencia.
- [cran/bear](https://github.com/cran/bear) `(R)` — Análisis estadístico de bioequivalencia promedio (ABE) y biodisponibilidad comparativa para diseños cruzados y paralelos.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — Paquete R estándar de la industria para cálculos de potencia de bioequivalencia y tamaño de muestra (TOST, RSABE, ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — Paquete de evaluación de bioequivalencia ABEL alineado con la EMA para diseños cruzados replicados de medicamentos altamente variables.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — Paquete Pure-Python para procesamiento de datos farmacocinéticos y estadísticas de bioequivalencia cruzada/paralela.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — Biblioteca Julia NCA de alto rendimiento adecuada para el desarrollo de fármacos y el posprocesamiento de simulación de ensayos a gran escala.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — Paquete Julia para la evaluación de bioequivalencia regulatoria utilizando modelos lineales generalizados y de efectos mixtos.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — Biblioteca de análisis Pure-Python PK/PD que admite NCA, E/S NONMEM/ADNCA, ajuste de curvas, BE y DDI con reconocimiento de unidades.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — Flujo de trabajo IVIVC mecanicista basado en PBPK que vincula la distribución del tamaño de las partículas y la cinética de disolución con la PK oral in vivo.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — Realiza IVIVC lineal de nivel A mediante deconvolución numérica y convolución manejando cuadrículas de tiempo desiguales.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — Marco Python IVIVS que combina disolución gastrointestinal, PK ODE compartimentales y ensayos de Monte Carlo para predecir BE.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — Comparación del perfil de disolución alineado con la FDA/EMA utilizando el factor de similitud ($f_2$) y bootstrap $f_2$ IC del 90 %.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — Pruebas de similitud de perfiles de disolución no paramétricas que incluyen pruebas $f_1$, $f_2$, bootstrap $f_2$, MCR y $T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — Guiones de referencia estadística en chino para estudios de bioequivalencia.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — Complemento Scipion de España para adaptación compartimental, NCA, poder de bioequivalencia, similitud de disolución y flujos de trabajo IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — Simula distribuciones de potencia y tamaño de muestra para diseños de bioequivalencia de dos etapas con decisiones provisionales.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — Utiliza simulación para evaluar las características operativas de diseños adaptativos de bioequivalencia de dos etapas.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — Paquete de investigación de la Universidad de Lisboa que implementa medidas de similitud f₂ para Cmax, AUC y perfiles de concentración en estudios piloto de bioequivalencia.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — Se adapta a modelos mixtos para bioequivalencia de diseños replicados, con ejemplos trabajados y un directorio de validación.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — Extensión de IBM SPSS que expone los cálculos de potencia de PowerTOST, tamaño de muestra y CV a partir de intervalos de confianza.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — Paquete Open Systems Pharmacology R para evaluaciones virtuales de bioequivalencia con modelos PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Aplicación Radboudumc Shiny para NCA, pruebas de bioequivalencia, planificación de estudios y exportación de análisis reproducibles.

---

<a name="section-5"></a>

## 5. Diagnóstico, visualización e informes automatizados

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — Marco de diagnóstico moderno basado en `ggplot2` para gráficos de bondad de ajuste NONMEM/NLME y VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — Ayuda clásica para la construcción de modelos NONMEM que proporciona diagnósticos GOF basados ​​en celosía, VPC y gráficos de detección de covariables.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — Los puentes `nlmixr2` encajan objetos en bases de datos `xpose` estándar (`xpdb`) para diagnósticos GOF.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — Rutinas de trazado de verificación predictiva visual y de diagnóstico basadas en `ggplot2` nativas para `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Trazado e informes de diagnóstico GOF estandarizados alineados con ISOP en Monolix, NONMEM y `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — Gráficos de diagnóstico de bondad de ajuste y exploratorios estandarizados y listos para publicar para farmacometría.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — Rápido motor de VPC respaldado por `data.table` que admite VPC agrupadas/sin bin (AQR/LOESS), pcVPC y censura BLQ.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — Paquete R flexible para comprobaciones visuales predictivas continuas, categóricas y de tiempo hasta el evento en todas las plataformas.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — Comprobación predictiva posterior (PPC) basada en simulación que evalúa modelos PopPK/PD mediante métricas de exposición NCA.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — Gráficos de bosque de covariables automatizados con incertidumbre directamente de salidas NONMEM `.cov`, arranque PsN o SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — Genera gráficos de bosque de efectos de covariables personalizables directamente a partir de parámetros del modelo y simulaciones `mrgsolve`.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — Paquete R y aplicación Shiny para producir diagramas forestales estandarizados de efecto covariable en informes PopPK/PD (ver también [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Gráficos exploratorios de Novartis (`ggplot2`) auxiliares para PK/PD reproducibles y trazados de exposición-respuesta.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — Generador de tablas de resumen LaTeX con calidad de publicación y envío diseñado para informes farmacométricos.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — Analiza directorios de ejecución NONMEM y especificaciones YAML para generar tablas de estimación de parámetros limpias y listas para generar informes.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — Automatiza el guardado de gráficos y tablas con rutas de secuencias de comandos fuente integradas y marcas de tiempo para la trazabilidad regulatoria.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — Extensión de análisis de sensibilidad de parámetros locales y gráficos para los modelos `mrgsolve` PK/PD y QSP.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — Generador automatizado de informes de Microsoft Word y PowerPoint impulsado por YAML para ajustes de modelos `nlmixr2`.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — Banco de trabajo modular Shiny PMx que combina gestión de datos, PKNCA, simulación `rxode2` e informes de Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — Plataforma Shiny interactiva impulsada por `mrgsolve` para simulación PopPK/PD en tiempo real y exploración virtual de poblaciones.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — Plataforma de visualización de modelos (Shiny) con edición `mrgsolve` en vivo, NCA, análisis de sensibilidad y datos demográficos de NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — Generador automatizado de infografías farmacométricas de grado de publicación a partir de resultados del modelo NONMEM IRT.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — Espejo fuente CRAN del software dirigido por Inserm para errores de distribución de predicción normalizados y diagnóstico de modelos no lineales de efectos mixtos.

---

<a name="section-6"></a>

## 6. Farmacología clínica regulatoria, C-QTc, selección de dosis, exposición-respuesta y FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — Aplicación interactiva de revisión de farmacología clínica de la FDA de EE. UU. que incorpora datos CDISC SDTM/ADaM para revisiones automatizadas de PK/seguridad.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Agiliza el modelado de concentración QTc (C-QTc) del documento técnico de Garnett: preprocesamiento, EDA, ajuste LME y diagnóstico.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Tutorial práctico reproducible de análisis de C-QTc que implementa el modelado LME del documento técnico de Garnett y las predicciones de ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — Conjunto oficial de seguridad cardíaca in silico CiPA de la FDA de EE. UU. para cinética de hERG, MCMC Bayesiano Hill y simulaciones de potencial de acción.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — Modelos de regresión logística bayesiana (BLRM) con préstamo EXNEX y EWOC para escalamiento de Fase I simple o combinado.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — Marco orientado a objetos para el aumento de dosis de Fase I basado en modelos, incluidos CRM, BLRM y diseños de punto final dual.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — Gramática modular para especificar, encadenar reglas de detención y simular diseños de búsqueda de dosis BOIN, mTPI-2, CRM y TITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — Metodología MCP-Mod respaldada por las reglamentaciones para la planificación, el diseño óptimo y el análisis de dosis-respuesta en ensayos de fase II.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Diseño de intervalo óptimo bayesiano (BOIN) para ensayos de fase I de agente único y combinados en el marco del Proyecto Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — Diseños BOIN-ET de fase I/II asistidos por modelos que optimizan conjuntamente la eficacia y la toxicidad para identificar la dosis biológica óptima.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — Colección de diseños de ensayos clínicos bayesianos en RStan, incluidos CRM, TITE-CRM y EffTox sin fisuras Fase I/II.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — Diseños y simulaciones de características operativas del método bayesiano de reevaluación continua (CRM) de uno y dos parámetros.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — Paquete R fundamental para la búsqueda de dosis de Fase I mediante CRM y CRM de tiempo hasta el evento (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — Herramientas de modelado de dosis-respuesta bayesianas y Emax de máxima verosimilitud diseñadas para análisis de rango de dosis de Fase II.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — Conjunto de herramientas de modelado bayesiano de exposición-respuesta sobre Stan para puntos finales binarios/continuos y diagramas de bosque de decisión.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — Tubería de simulación metodológica que demuestra el sesgo de confusión de la métrica de exposición en los análisis de E-R y ETT de oncología.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — Biblioteca de modelos TGI y E-R de oncología curada con transpilación a NONMEM, SBML, `rxode2` y Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — Kit de herramientas de Python para el ajuste de la curva de crecimiento tumoral de xenoinjertos preclínicos y el cálculo de TGI%/%T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — Plataforma de simulación de ensayos clínicos (CTS) independiente del motor que admite backends `rxode2` y `mrgsolve`.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — Diseño experimental óptimo para modelos NLME utilizando Fisher Information Matrix (FIM) para optimizar el muestreo y la dosificación.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — Paquete de diseño óptimo FIM de población que admite covariables, IOV y optimización Fedorov-Wynn/PSO.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — Aplicación PHUSE Shiny que resume los márgenes de exposición a toxinas de dosis repetidas y la traducción entre especies para la justificación de dosis FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — Herramienta de predicción de parámetros PK fisiológicos de animal a humano y escalado alométrico para la proyección temprana de FIH.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — Aplicación interactiva Shiny para la validación de métodos bioanalíticos que cubren selectividad, linealidad, homocedasticidad y LOD/LOQ.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — Aplicación web Python para laboratorios bioanalíticos regulados para evaluar curvas de calibración LC-MS de varios días y métricas de validación.

---

<a name="section-7"></a>

## 7. Dosificación de precisión (MIPD), monitorización terapéutica (TDM), PTA de antimicrobianos y TCI

<a name="section-7-1"></a>

### 7.1 Motores generales de MIPD y validación

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — Motor informático bayesiano TDM/MIPD de código abierto validado por hospitales con CLI y servidor REST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — GUI de escritorio clínico para interpretar concentraciones de fármacos y calcular adaptaciones de dosis individualizadas a través de Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Repositorio XML abierto de modelos farmacocinéticos poblacionales para fármacos de índice terapéutico estrecho utilizados por Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — Enlaces de Python para `tucuxi-core` habilitar predicciones PK programadas y evaluación TDM retrospectiva por lotes.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — Paquete MIPD basado en `rxode2` para la estimación MAP-bayesiana y optimización del AUC objetivo/dosis mínima.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — Motor de estimación MAP-bayesiano rápido y ligero construido sobre modelos `mrgsolve` PopPK para TDM clínico.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — Plantillas de aplicación R Shiny listas para implementar para crear calculadoras TDM bayesianas con tecnología `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — Motor modular de estimación de parámetros MAP-bayesiano que opera directamente en modelos `PKPDsim`.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — Inferencia MCMC completamente bayesiana a través de Stan/Torsten que cuantifica la incertidumbre posterior en predicciones de dosificación individualizadas.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — Ecuaciones de farmacología clínica estandarizadas para la función renal, descriptores de peso corporal y matemáticas farmacológicas básicas.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — Evalúa la precisión predictiva y el sesgo de los modelos poblacionales PK/PD en conjuntos de datos históricos de TDM bajo pronóstico bayesiano.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — Simula criterios de valoración clínicos de PK/PD y métricas de consecución de objetivos según protocolos de ensayo MIPD adaptativos.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — Marco de evaluación externa reproducible para comparar modelos PopPK/PD publicados en cohortes de TDM de hospitales locales.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — Código complementario CC0 y materiales para la evaluación publicada de `posologyr` para la individualización de dosis basada en modelos.

<a name="section-7-2"></a>

### 7.2 PK/PD de antimicrobianos, PTA/CFR y TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — PWA de navegador sin conexión para dosificación AUC de vancomicina con Sawchuk-Zaske, MAP bayesiano de 2 compartimentos y alertas clínicas.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — Aplicación coreana TDM Shiny de vancomicina que implementa un modelo de dosificación bayesiano PopPK de 2 compartimentos.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — Aplicación Shiny de código abierto para simulación de dosificación de vancomicina PopPK y automatización TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — Conjunto de herramientas Excel/VBA implementado en el hospital para dosificación empírica de vancomicina y AUC24/MIC trapezoidal de niveles pareados.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — Monorepo del Simulador de dosificación bayesiano de base brillante con módulos MIPD de meropenem y piperacilina-tazobactam.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — Aplicación web clínica interactiva TDM/MIPD Shiny (Universidad de Berna) para una dosificación personalizada de flucloxacilina.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — Flujo de trabajo de simulación reproducible Monte Carlo PK/PD que evalúa la PTA y la CFR conjuntas para ceftazidima-avibactam.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — Calculadora de dosificación farmacocinética de aminoglucósidos no trapezoidales liviana basada en navegador realizada por un farmacéutico de identificación.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — Calculadora educativa de dosificación de gentamicina que demuestra reglas de dosificación farmacocinética clínica y controles de seguridad.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — Repositorio de modelos PopPK de rifampicina de código abierto y simulador interactivo de dosificación `mrgsolve` Shiny.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — Entornos de simulación compatibles con gimnasios que modelan el logro de objetivos de PK/PD de antibióticos y la dinámica bacteriana.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — Simulador educativo de antimicrobianos hospitalarios con gráficos de concentración-tiempo e índices PK/PD como AUC/MIC y tiempo por encima de MIC.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — Código de estudio de Monte Carlo para evaluar la estimación bayesiana del AUC de vancomicina con pacientes virtuales y una implementación de referencia del modelo de Goti.

<a name="section-7-3"></a>

### 7.3 Inmunosupresores, margen terapéutico estrecho y calculadoras hospitalarias

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — Aplicación Shiny impulsada por `mapbayr` para una dosificación precisa de busulfán basada en modelos en pacientes pediátricos con TCMH.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — Pronóstico bayesiano y simulación de dosificación adaptativa para la terapia de mantenimiento con infliximab en la EII (ver también [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — Estima las concentraciones plasmáticas de digoxina y el estado del rango terapéutico a partir de variables fisiológicas y el historial de dosificación.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — Completo conjunto de calculadoras de farmacia hospitalaria que cubre el AUC de vancomicina, aminoglucósidos, fenitoína, heparina y NPT de la UCIN.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — Calculadora de dosificación pediátrica basada en el peso (mg y ml) del lado del cliente sin dependencia basada en las pautas de NZF.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — Simulador de entrenamiento interactivo ICU CRRT con monitoreo de fracción de filtración en tiempo real y calculadora de dosificación de medicamentos integrada.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — Aplicación web completa de apoyo a la toma de decisiones clínicas que incluye calculadoras de dosificación de peso ajustada renal y tasa de infusión intravenosa.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — Sistema de detección automática de prescripciones clínicas (PASS) de código abierto con alertas escalonadas y controles DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — Colección de ~24 herramientas de farmacia clínica basadas en navegador para farmacéuticos japoneses, incluidas calculadoras de dosificación renal.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — Cálculo automatizado de dosis equivalentes de medicamentos psicotrópicos utilizando estándares psiquiátricos japoneses.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — SPA del lado del cliente para cálculos farmacocinéticos biexponenciales y comparaciones de curvas de regímenes múltiples Plotly.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — Referencia bilingüe de la medicina egipcia con herramientas de interacción farmacológica y dosis pediátricas.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — Aplicación de enseñanza de cuidados críticos para comparar estimaciones de la función renal y explorar ajustes de dosis renales para medicamentos seleccionados.

<a name="section-7-4"></a>

### 7.4 Anestesia con TCI, tratamiento de sobredosis de opioides y PK/PD glucosa-insulina

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — Biblioteca Python de código abierto para modelado TIVA/TCI PK/PD (Schnider, Marsh, Minto, Eleveld, Gepts) y fórmulas LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — PWA sin conexión que simula TCI/TIVA para propofol y remifentanilo con modelado de interacción de EP con dos fármacos.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — Simulador PK/PD de anestesia multidrogas (BIS, MAP, gasto cardíaco) que sirve como punto de referencia para el control de circuito cerrado/RL.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — Simulador completo de respuesta del paciente TIVA que modela 4 fármacos, bombas TCI, estrés quirúrgico y dinámica de fluidos.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — Implementa algoritmos de tasa de infusión de TCI y actualización bayesiana de circuito cerrado para propofol y remifentanilo PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — Simulador PK multicompartimento de Python que calcula tasas de infusión de la bomba TCI y curvas de plasma versus sitio efecto.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — Simulador de PK/PD y TCI anestésico de 3 compartimentos sin conexión basado en navegador con bandas de variabilidad y predicción BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — PWA sin conexión que simula la PK de rocuronio y el bloqueo neuromuscular (TOF) en 5 modelos clínicos validados.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — Simulador TCI de sitio de efecto para remimazolam implementando el modelo PK de Masui (2022) con exportación CSV.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Simulador TCI interactivo del sitio del efecto del propofol construido sobre el marco PK/PD de Eleveld (2018).
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — Demostración interactiva de simulación de farmacocinética de infusión FastAPI + Svelte IV ("Dr. Dosis") con visualización de la bomba.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — Modelo mecánico PK/PD de la FDA de EE. UU. que simula la depresión respiratoria inducida por opioides y regímenes de rescate con naloxona.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — Biblioteca C# y API que analizan señales de prescripción de texto libre para calcular los equivalentes de miligramos de morfina (MME) diarios máximos.
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — Implementación en Python del simulador PK/PD de glucosa-insulina para diabetes tipo 1 UVA/Padova aprobado por la FDA.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — Simula la dinámica metabólica de la glucosa-insulina humana y la PK de la insulina para pruebas de páncreas artificial de circuito cerrado.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — Identificación y pronóstico personalizados de parámetros PK/PD de glucosa-insulina UVA/Padova a partir de registros de bomba y CGM.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — Simulador de enseñanza que acopla PK/PD de propofol y remifentanilo a un modelo de circulación de Windkessel para visualizar la presión arterial y el BIS durante la inducción anestésica.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — Simulador de investigación de Remimazolam TCI que implementa el modelo Eleveld, que incluye BIS, MOAA/S y efectos de metabolitos activos previstos.

<a name="section-7-5"></a>

### 7.5 Seguimiento multicompartimental y calibración dinámica

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — Rastreador PK de privacidad que cuenta con 4 estimadores de calibración de nivel sanguíneo (MAP, EKF, OU-Kalman) e integración MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — Motor Swift PK nativo que implementa cinética de depósito bifásico de 3 compartimentos y modelos de absorción de múltiples rutas.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — Rastreador Web PK que admite cinética flip-flop, absorción en cascada de 3 compartimentos y calibración bayesiana/EKF.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — Simulador web local multilingüe para curvas de concentración-tiempo de 3 compartimentos en tiempo real y visualización de AUC.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — Kit de herramientas fuera de línea Flutter multiplataforma con simulación de curva PK de superposición multicompartimento y cronograma de dosificación.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — Simulador de navegador del lado del cliente para PK de estradiol de 3 compartimentos e inferencia bayesiana bajo regímenes de dosificación arbitrarios.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — Simulador de escritorio de Windows para perfiles de concentración-tiempo bajo diferentes formulaciones y programas de dosificación de hormonas y péptidos.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — Cuadernos exploratorios que combinan señales portátiles y farmacocinética de glucocorticoides simplificada para estimar el desajuste entre la demanda fisiológica y la exposición a los medicamentos.

---

<a name="section-8"></a>

## 8. PBPK, IVIVE, interacciones farmacológicas y poblaciones especiales

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — Plataforma emblemática de modelado PBPK de cuerpo entero de código abierto con fisiología adulta, pediátrica y de poblaciones especiales.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — Herramienta QSP/PBPK mecanicista y de biosimulación multiescala que complementa PK-Sim para redes de reacción personalizadas.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — Motor computacional central fundamental, estructuras de datos y núcleo de simulación compartidos en toda la suite OSP.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — Interfaz R programática para simulaciones por lotes, barridos de parámetros e informes de PK-Sim/MoBi sin cabeza.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — Interfaz programática de MATLAB para simulación por lotes e identificación de parámetros de modelos PK-Sim y MoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — Automatiza flujos de trabajo de calificación estandarizados, diagnósticos e informes regulatorios para modelos OSP PBPK/QSP.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — Estimación de parámetros programáticos, optimización y análisis de incertidumbre para modelos PK-Sim y MoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — Marco de visualización R orientado a objetos (`tlf`) para tablas, listados y figuras de calificación estandarizados.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — Paquete de utilidades compartido que proporciona validación, verificación de tipos y rutinas de ayuda en todos los paquetes OSP R.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — Biblioteca revisada por pares de modelos calificados de sustancias PBPK de código abierto e informes de evaluación.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — Repositorio centralizado de informes de calificación PBPK para toda la plataforma que se compila automáticamente (DDI, pediatría, transportistas).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — Plan de calificación PBPK de grado reglamentario y conjuntos de datos que evalúan las interacciones entre medicamentos mediadas por CYP3A4.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — Paquete de calificación formal de OSP que valida el escalamiento pediátrico y la ontogenia de la enzima CYP3A4 desde bebés hasta adolescentes.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — Modelo de PBPK de cuerpo entero e informe de evaluación de vancomicina centrado en el aclaramiento renal mediado por la TFG.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — Modelo PBPK de cuerpo entero validado de voriconazol que captura el metabolismo no lineal y los efectos de CYP2C19/CYP3A4.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — Modelado PBPK de cuerpo entero de interacciones genéticamente fármaco-fármaco clínicamente críticas entre voriconazol y tacrolimus.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — Marco PBPK del embarazo de cuerpo entero que incorpora la fisiología gestacional y la transferencia placentaria materno-fetal.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — Bloques de construcción de PBPK de lactancia para simular la transferencia de fármacos a la leche materna y la exposición sistémica del lactante.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — Repositorio de modelos PBPK y DDI/DDGI revisado por pares mantenido por la Universidad de Saarland.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — Integra la estimación de parámetros SAEM NLME con los modelos PBPK/QSP de cuerpo entero de OSP Suite.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Paquete de flujo de trabajo R estandarizado que gestiona proyectos PBPK/QSP de OSP Suite de múltiples escenarios a través de plantillas de Excel.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Scripts oficiales de Certara R para controlar mediante programación el simulador Simcyp y analizar las salidas PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — Flujo de trabajo R de alto rendimiento (`SimRFlow`) que consulta las propiedades de ChEMBL/PubChem para ejecuciones por lotes de Simcyp PBPK.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — Paquete de toxicocinética de alto rendimiento (`httk`) para modelado PBPK genérico, coeficientes de partición e IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — Plataforma interactiva Shiny (`PLETHEM`) que integra `httk` y `deSolve` para PBPK, IVIVE y dosimetría inversa de alto rendimiento.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — Implementa y compara métodos de coeficiente de partición de tejido ($K_p$) (Rodgers & Rowland, Berezhkovskiy, etc.) en `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — Repositorio de talleres que proporciona plantillas de código `mrgsolve` prácticas y estudios de casos para PBPK y QSP de cuerpo entero.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — Código complementario para el modelado `mrgsolve` PBPK/QSP que incluye scripts de cálculo transparentes de Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Flujos de trabajo de modelado PBPK jerárquico bayesiano de código abierto utilizando Julia (Turing.jl), Stan/Torsten y R.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — Modelo PBPK de cuerpo entero (PBPKedu) de código abierto, escrito de forma transparente en `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — Marco de simulación e informes de Python creado en `libRoadRunner` para modelos SBML PBPK reproducibles.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — Modelo SBML PBPK de cuerpo entero de glimepirida que modela explícitamente la insuficiencia renal, la cirrosis y la genética CYP2C9.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — Modelo PBPK/PD SBML acoplado de dapagliflozina que evalúa la insuficiencia hepatorrenal y la excreción urinaria de glucosa.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — Modelo PBPK oral dual Python/R que captura el metabolismo hepático de primer paso y la sensibilidad de unión a proteínas ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — Flujo de trabajo oficial de MathWorks que une los descriptores de Python/RDKit con MATLAB SimBiology para la simulación de absorción oral.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — Modelo PBPK de cuerpo entero de MATLAB SimBiology/SBML para radiofármacos dirigidos a PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — Herramienta académica de modelado fisiológico/PBPK basada en R para simular DDI metabólicas y transportadoras.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — Análisis de sensibilidad global consciente de la correlación para modelos PK-Sim y MoBi, incluidos criterios de valoración de PK escalares y perfiles completos de concentración-tiempo.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — Construye modelos modulares de PBPK/PD de cuerpo entero en SBML combinando fisiología compartida con componentes de compuestos específicos.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — Flujo de trabajo de PBBM oral que conecta la evaluación de la solubilidad, los modelos de disolución in vitro y la simulación de PBPK, con un ejemplo vericiguat.

---

<a name="section-9"></a>

## 9. Biológicos, TMDD, ADC, CAR-T, inmunogenicidad y QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Modelos PBPK de cuerpo entero con productos biológicos/mAb codificados por primera vez con reciclaje de FcRn y linfáticos en Julia y R.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — Modelo PBPK de cuerpo entero para el conjugado anticuerpo-fármaco (ADC) BAY-794620 que captura la disposición macromolecular.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — Modelado mecanicista de criterios de unión, PK, identificabilidad y control óptimo para activadores de células T biespecíficas (TCE).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — Modelo PBPK de múltiples escalas para la terapia contra el cáncer BiTE codificada por ARNm que captura el tráfico, la traducción y la PK de anticuerpos.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — Marco SimBiology PBPK para la administración de nanopartículas lipídicas (LNP) y terapias con anticuerpos codificados por ARNm.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — Plataforma de descubrimiento de circRNA de muestras pequeñas que presenta el primer modelo PK de circRNA mecánico de 6 compartimentos (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — Simulador espaciotemporal de PDE acoplado en 3D que modela el agotamiento de CAR-T, el escape de antígenos y la hipoxia en tumores sólidos.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — Tubería ODE de Pure-Python para la cinética de destrucción del objetivo efector CAR-T, el agotamiento de las células T y la predicción de la respuesta.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — Plataforma basada en agentes de alto rendimiento que modela el tráfico, la infiltración y la destrucción de organoides tumorales de CAR-T.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — Herramienta mecanística de la FDA de EE. UU. que predice la proliferación de células T ex vivo y el riesgo de inmunogenicidad del MHC-II/ADA para productos biológicos.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — Colección de código abierto de Julia que reconstruye y valida los modelos de cinética celular PK/PD, QSP y CAR-T publicados.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — Caja de herramientas BMS MATLAB que estandariza los flujos de trabajo de SimBiology QSP, el análisis de sensibilidad global y la calibración VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — Aplicación GUI Genentech SimBiology que permite la calibración reproducible del modelo QSP, la generación de población virtual y el diagnóstico.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — Marco de población virtual Pfizer QSP con muestreo de Metropolis-Hastings y calibración longitudinal de eficacia oncológica.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — Plataforma QSP mecanística de inmunooncología multiescala que modela interacciones tumor-inmunes y terapias de puntos de control.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — Biblioteca de resolución ODE rígida acelerada por GPU de NVIDIA BioNeMo para simulaciones QSP VPop ultrarrápidas y a gran escala.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — Red de reacción simbólica DSL que compila modelos QSP mecanicistas en solucionadores de salto/ODE/SDE de alto rendimiento.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — Marco Python basado en reglas para señalización bioquímica modular y modelos QSP que generan redes de reacción y ODE.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — Biología de sistemas Python y entorno QSP que combinan definiciones de modelos de Antimony con simulación libRoadRunner SBML.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — Simulador de ruta compleja de código abierto que admite simulación determinista/estocástica y estimación de parámetros para SBML QSP.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — Compilador de COSBI y la Universidad de Trento que traduce modelos científicos de MATLAB a C optimizado para simulaciones QSP repetidas.

---

<a name="section-10"></a>

## 10. IA, ML, SciML y RL en farmacología clínica y farmacometría

<a name="section-10-1"></a>

### 10.1 Agentes LLM, MCP, RAG y extracción de conocimiento

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — Plataforma agente de código abierto que expone las funciones farmacométricas de R como API REST y un servidor MCP para LLM.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — Integra Claude Code en flujos de trabajo de farmacometría para secuencias de comandos y análisis farmacocinéticos de poblaciones impulsados ​​por IA.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — Servidor MCP para RStudio IDE que permite a los agentes LLM ejecutar scripts farmacométricos de R y capturar gráficos de diagnóstico.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — Biblioteca seleccionada de flujos de control NONMEM PopPK/PD desarrollados conjuntamente y depurados con LLM como punto de referencia de codificación.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — Suite de agentes LLM de código abierto (incluido Talk2BioModels) para consultar y simular modelos de farmacología de sistemas.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — Servidor MCP que conecta a los agentes de LLM directamente con las etiquetas de medicamentos de openFDA, FAERS, Orange Book y Purple Book.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — Asistente RAG local que indexa documentación técnica de PK-Sim y MoBi y componentes básicos para la resolución de problemas de PBPK.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — Servidor Python MCP estándar que incluye algoritmos PK de múltiples compartimentos para consultas y registros de dosis de agentes de IA.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Complemento Claude Code que ayuda a los farmacólogos clínicos a redactar protocolos de fase 1 (FIH, SAD/MAD, DDI) e ICF.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — Tiempo de ejecución de RAG agente de LangGraph para inteligencia de etiquetas de DDI, farmacogenómica (PGx), ADR y FDA basada en evidencia.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — Canalizaciones para la extracción de conocimientos, ajuste de LLM y evaluación comparativa para la predicción de interacciones entre medicamentos (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — Aplicación RAG híbrida que analiza las etiquetas oficiales de medicamentos de la FDA y hace referencias cruzadas de señales FAERS para preguntas y respuestas sobre seguridad clínica.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — RAG autónomo LangGraph + ChromaDB que hace referencias cruzadas a etiquetas de la FDA, PubMed y directrices para consultas de DDI.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — El sistema LLM multiagente mejorado con RAG de Genentech consulta bases de conocimientos biomédicos para el razonamiento de propiedades moleculares.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — Clasificador de texto binario NLP/ML que analiza automáticamente la literatura biomédica para estudios de parámetros PK in vivo.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — Analiza los archivos XML de inserción del paquete PMDA japonés oficial para extraer parámetros PK y trazar curvas de concentración estimadas.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — Canal de minería de textos asistido por LLM que estandariza datos farmacocinéticos de múltiples fuentes (>1000 medicamentos) con modelos de predicción de vida media.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — API REST de farmacovigilancia que proporciona verificación de recetas y análisis de interacción farmacológica PK.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — LLM biomédico multimodal y marco de agentes con herramientas integradas de predicción ADMET y análisis DDI.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — Agente de diseño de fármacos en lenguaje natural que integra ADMET-AI para la detección de eliminación, absorción, metabolismo y toxicidad.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — Normaliza los nombres de los medicamentos con RxNorm y extrae evidencia de interacción de las etiquetas de los medicamentos de la FDA, con un [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — Proyecto de enseñanza de la Universidad de Bari que combina características de ontología ChEBI y bosques aleatorios para clasificar la gravedad de las interacciones entre fármacos.

<a name="section-10-2"></a>

### 10.2 PINN, EDO neuronales, UDE y SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Aplica EDO neuronales al pronóstico de farmacocinética clínica en regímenes de dosificación invisibles, comparados con NLME y LSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — Base de código de ODE neuronal para la predicción longitudinal de la concentración de PK y el tiempo con covariables del paciente.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — Marco de ODE neuronal interpretable con ponderaciones previamente entrenadas para el pronóstico de curvas PK basado en datos generalizables.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — Tubería PMx de población de extremo a extremo que combina transformadores, ODE neuronales y efectos aleatorios VAE con VPC.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — Modelos de compartimentos profundos que combinan restricciones de ODE compartimentales con redes neuronales para el aprendizaje de covariables.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — Taller oficial de PAGE que demuestra que DeepPumas (DeepNLME) incorpora EDO y UDE neuronales en modelos PopPK/PD.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — El repositorio Fraunhofer SCAI compara SciML con PopPK mecanicista y ML clásico para la predicción de PK oncológica.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — Redes neuronales basadas en modelos compartimentales (PINN/fPINN) que capturan difusión anómala y PK/PD variables en el tiempo.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — Punto de referencia de la red neuronal informada por la física (CMT-PINN), compartimental, abierta y reproducible, sobre datos públicos de PK in vivo.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — Acelera la calibración de la población virtual QSP acoplando la inferencia NLME con modelos sustitutos de ML.

<a name="section-10-3"></a>

### 10.3 RL y aprendizaje profundo para dosificación de precisión y TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — RL profundo sin conexión (`smdbcq`) entrenado con datos del ensayo COMBINE-AF para optimizar la dosificación secuencial de warfarina.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — RL contextual de bandido de múltiples brazos (Linear-UCB) para dosificación individualizada de warfarina con características clínicas y genotípicas.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — Scripts de aprendizaje automático que predicen dosis estables de mantenimiento de warfarina utilizando covariables farmacogenéticas y clínicas.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — Integra la PBPK poblacional con el aprendizaje reforzado para optimizar la dosificación de benazepril en cohortes con insuficiencia renal.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — Combina un simulador de PDE de tumores en 3D con Gymnasium/SB3 para una RL profunda guiada por la física de dosificación de quimioterapia personalizada.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — Red neuronal recurrente (PK-RNN-V) que aprovecha los registros de laboratorio/dosificación EHR longitudinales para el pronóstico TDM de vancomicina.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — RNN autorregresivo híbrido + cabezal PK mecánico de 2 compartimentos (PKRNN-2CM) para pronósticos interpretables de vancomicina.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — Tubería de ML con explicabilidad SHAP que predice las dosis iniciales de vancomicina para alcanzar el AUC objetivo (400–600 mg·h/L).
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — Canalización LSTM de atención de extremo a extremo/consciente del tiempo con aumento de datos sintéticos para el pronóstico de tacrolimus.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — Canal modular de aprendizaje profundo de GRU y aplicación Streamlit para predicción mínima de tacrolimus y ajustes de dosis.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — Red neuronal recurrente que pronostica las trayectorias del tiempo de tromboplastina parcial activada (aPTT) durante la terapia con heparina intravenosa.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — Código complementario del artículo que compara enfoques de aprendizaje automático y un nomograma de Pmetrics para estimar una dosis inicial de daptomicina.

<a name="section-10-4"></a>

### 10.4 Farmacometría automatizada, covariables mediante ML y datos sintéticos

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — Automatiza la selección estructural y de covariables NONMEM/NLME PopPK/PD utilizando GA, RF, GBRT, procesos gaussianos y PSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — El marco CPT:PSP AutoML de Genentech agiliza el modelado y la interpretabilidad de un extremo a otro para la farmacología clínica.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — Aplica valores SHAP a modelos ML para inferir formas funcionales matemáticas óptimas de covariables de pacientes en el modelado PK.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — Utiliza la selección de características neuronales de Stochastic Gates diferenciables para automatizar y acelerar la detección de covariables PopPK.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — Prototipo de regresión simbólica neuronal para el descubrimiento automatizado de estructuras de covariables farmacométricas.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — Compara ML con PMx/GWAS tradicional para la imputación y selección de covariables SNP de alta dimensión en PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — Evalúa generadores de datos sintéticos de pacientes que preservan la privacidad (Avatar, VAE, CTGAN) para cohortes de farmacología clínica.

<a name="section-10-5"></a>

### 10.5 Predicción de PK humana y ADME mediante ML/DL

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — Marco de aprendizaje profundo de Novartis que predice perfiles completos de concentración plasmática-tiempo y farmacocinética compartimental de SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — Tubería de aprendizaje automático de dos etapas que combina descriptores químicos y PK animal prevista para pronosticar CL, Vdss, t1/2 y fu humanos.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — Plataforma GNN rápida basada en Chemprop entrenada en puntos de referencia de TDC que predicen más de 40 propiedades ADMET y PK a escala.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — Marco de aprendizaje profundo multimodal con atención cruzada de subestructura que predice la PK oral humana (CL/F, Vz/F, t1/2, AUC, F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — Combina GNN (Chemprop/D-MPNN) y ML conjunto con flujos de trabajo PBPK para predecir la PK de moléculas pequeñas humanas.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — Árboles de decisión potenciados por gradiente que predicen parámetros PK IV humanos (CL, Vd, t1/2, MRT, fu) de 1352 compuestos.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — Enriquece los modelos de bases moleculares mediante el aprendizaje multitarea secuencial guiado por ADME PK.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — Integra una PBPK/TMDD mínima con clasificadores de ML basados ​​en árboles para evaluar la farmacología objetivo temprana de los mAb y la viabilidad de PK/PD.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — Marco de modelado PBPK asistido por IA que predice la administración de tumores de nanopartículas y la farmacocinética de los tejidos.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — Código de referencia industrial y conjuntos de datos de Biogen para la validación prospectiva de ML/DL en criterios de valoración ADME in vitro.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — Canalizaciones y arquitecturas escalables de aprendizaje automático de ciencia abierta para predicciones reproducibles de puntos finales ADMET y DMPK.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — GNN multitarea entrenado en ChEMBL para predecir la inhibición en 5 isoformas principales de CYP450 para la detección de responsabilidad por DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Integra el conjunto de datos PK de Lombardo Human IV con procesos de modelado QSP/PK para el diseño generativo de fármacos.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — Cuadernos de investigación de la Universidad de Ciencias Médicas Shahid Beheshti que estiman la fracción libre de plasma a partir de descriptores moleculares y huellas dactilares.

---

<a name="section-11"></a>

## 11. Datos abiertos de PK clínica, bancos de pruebas y directorios

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — Base de datos de farmacocinética abierta (PK-DB) de FAIR que selecciona curvas de PK clínicas, genotipos y deterioro de órganos a través de API.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — Perfiles clínicos de concentración-tiempo de PK digitalizados y seleccionados y conjuntos de datos DDI de la literatura para la calificación de PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — Conjuntos de datos estándar de referencia y tutorial PopPK/PD (bolo/infusión de 1 y 2 compartimentos) para `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — Conjuntos de datos farmacocinéticos y farmacodinámicos seleccionados y listos para usar para la educación y la evaluación comparativa de M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — Conjuntos de datos PK reales y simulados de dosis única o múltiple estructurados para validar implementaciones de software NCA y PK.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — Conjuntos de datos de referencia ADME/PK estandarizados y preparados para IA (CL, t1/2, Caco-2, PPB, CYP) con divisiones de andamios y tablas de clasificación.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — Conjunto de referencias de propiedades ADMET y PK limpiadas y extraídas con LLM que cubren absorción, PPB, BBB, CYP y autorización.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — Directorio mantenido por ISoP de programas universitarios, revistas, conferencias, tutoriales y libros de texto de farmacometría.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — Lista comunitaria seleccionada de artículos, herramientas y recursos de IA/ML para farmacometría, PBPK y QSP.

---

<a name="section-12"></a>

## 12. Libros abiertos y talleres multilingües

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — Tutorial abierto oficial de PumasAI que cubre la preparación clínica de PK, NCA alineado con FDA/EMA y flujos de trabajo de datos continuos en Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — Libro de texto coreano de código abierto que enseña NCA práctico y evaluación de bioequivalencia en R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — Código educativo que demuestra los algoritmos de estimación NLME (FO/FOCE/FOCE-I) que unen R y NONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — Repositorio complementario de farmacocinética con R con secuencias de comandos reproducibles y una aplicación TDM Shiny de vancomicina.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — Repositorio complementario para farmacometría con NONMEM y R con flujos de control NONMEM verificados y código R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — Taller de farmacometría para principiantes de PIPET que cubre codificación NONMEM, preparación de conjuntos de datos, covariables y vinculación PK-PD.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — Libro de texto abierto que explica ADME, autorización, distribución, NCA y PK compartimental para el desarrollo de fármacos.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — Compilación basada en la web de las directrices reglamentarias y prácticas de validación de farmacocinética poblacional del MFDS de Corea.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Proyectos Capstone que demuestran cómo convertir modelos mecanicistas QSP ODE en paneles interactivos de R Shiny.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — Curso interactivo de Jupyter Notebook de nivel universitario que cubre PK compartimental, PBPK y optimización de dosificación.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — Tutoriales estructurados de R para análisis de datos farmacométricos y de farmacia clínica de la Universidad de Saarland.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — Aplicación web educativa en francés para aprender y calcular conceptos farmacocinéticos fundamentales.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — Libro de texto portugués de REA que cubre matemáticas farmacéuticas, dilución, bioequivalencia y farmacocinética computacional.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — Trabajos de curso de ENSAI con materiales franceses y ejemplos trabajados de modelado PK/PD de efectos mixtos no lineales.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Cuaderno de trabajo de ecuaciones diferenciales en español con un ejercicio de dosificación farmacocinética trabajado en Julia.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — Simulador de enseñanza interactivo de un compartimento que compara la dosificación en bolo oral e intravenoso, las dosis repetidas y la variabilidad interindividual.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — Aplicación educativa Shiny de la Universidad del Sarre para simulaciones farmacocinéticas simples.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — Taller japonés `nlmixr2` y `rxode2` que cubre la selección de compartimentos, las covariables y el diagnóstico con datos farmacocinéticos simulados de anticuerpos monoclonales.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — Simulador Shiny educativo bilingüe para PK lineal monocompartimental.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Simulador de enseñanza de contraste de TC bilingüe que utiliza el modelo compartimental de cuerpo entero de Bae para trazar curvas de mejora vascular y de órganos.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — Simulador de investigación y enseñanza en ruso con un componente PK para seguimiento de absorción, eliminación y concentración.

---

## Aviso de responsabilidad

Este directorio es una selección personal e independiente de repositorios públicos de código abierto en GitHub, con fines informativos y educativos. Las opiniones y selecciones son del autor y no representan a su empleador ni a ninguna institución afiliada. La inclusión de un repositorio no implica respaldo, validación ni recomendación de ningún software, proveedor o método de dosificación clínica, ni constituye asesoramiento médico o regulatorio. Antes de usar un recurso, corresponde al usuario revisar su licencia, estado de validación y conformidad regulatoria.
