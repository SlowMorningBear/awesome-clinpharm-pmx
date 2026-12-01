# Risorse per la farmacocinetica clinica e la farmacometria (ClinPharm e PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | **Italiano** | [Deutsch](README.de.md) | [Русский](README.ru.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [فارسی](README.fa.md)

> Catalogo multilingue di **370 repository GitHub open source** dedicati alla farmacocinetica clinica, alla farmacometria e alle applicazioni dell’intelligenza artificiale in questi ambiti. Raccoglie strumenti, codice di ricerca, set di dati e materiali didattici.

Le descrizioni dei progetti sono state tradotte automaticamente.

---

## Indice

- [1. Flussi di lavoro, editor e orchestrazione](#section-1)
- [2. Motori open source per NLME e ODE](#section-2)
- [3. Preparazione dei dati, CDISC e controllo qualità](#section-3)
- [4. Analisi non compartimentale, bioequivalenza, IVIVC e dissoluzione](#section-4)
- [5. Diagnostica, visualizzazione e report automatici](#section-5)
- [6. Farmacologia clinica regolatoria, C-QTc, definizione della dose, esposizione-risposta e FIH](#section-6)
- [7. Dosaggio di precisione (MIPD), monitoraggio terapeutico (TDM), PTA degli antimicrobici e TCI](#section-7)
  - [7.1 Motori MIPD generali e validazione](#section-7-1)
  - [7.2 PK/PD degli antimicrobici, PTA/CFR e TDM](#section-7-2)
  - [7.3 Immunosoppressori, indice terapeutico ristretto e calcolatori ospedalieri](#section-7-3)
  - [7.4 Anestesia TCI, trattamento del sovradosaggio da oppioidi e PK/PD glucosio-insulina](#section-7-4)
  - [7.5 Monitoraggio multicompartimentale e calibrazione dinamica](#section-7-5)
- [8. PBPK, IVIVE, interazioni farmacologiche e popolazioni speciali](#section-8)
- [9. Farmaci biologici, TMDD, ADC, CAR-T, immunogenicità e QSP](#section-9)
- [10. IA, ML, SciML e RL in farmacologia clinica e farmacometria](#section-10)
  - [10.1 Agenti LLM, MCP, RAG ed estrazione di conoscenze](#section-10-1)
  - [10.2 PINN, ODE neurali, UDE e SciML](#section-10-2)
  - [10.3 RL e apprendimento profondo per il dosaggio di precisione e il TDM](#section-10-3)
  - [10.4 Farmacometria automatizzata, covariate con ML e dati sintetici](#section-10-4)
  - [10.5 Previsione di PK umana e ADME mediante ML/DL](#section-10-5)
- [11. Dati aperti di PK clinica, benchmark e cataloghi](#section-11)
- [12. Manuali aperti e laboratori multilingue](#section-12)

---

<a name="section-1"></a>

## 1. Flussi di lavoro, editor e orchestrazione

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — Toolkit CLI di base che automatizza i flussi di lavoro NONMEM (bootstrap, SCM, VPC, SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — Motore di esecuzione CLI multipiattaforma e indipendente dallo scheduler per esecuzioni NONMEM (locale, Slurm, SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — Pacchetto R per la gestione delle corse NONMEM, il monitoraggio dell'ascendenza del modello e i registri delle corse riproducibili.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — Estende `bbr` per gestire, eseguire e riepilogare i modelli farmacometrici bayesiani utilizzando Stan e NONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — Parser e serializzatore R di basso livello per leggere e modificare a livello di codice flussi di controllo NONMEM.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — Automatizza la documentazione di convalida del software normativo (piani, matrici di tracciabilità, riepiloghi dei test) per i pacchetti R.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — Gestore delle dipendenze CLI per l'installazione e la cura di ambienti di pacchetti R isolati e riproducibili.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — Interfaccia R perfetta per eseguire simulazioni NONMEM direttamente dai flussi di controllo della stima esistenti senza modifiche manuali.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — Ponte cross-engine che traduce i modelli `nlmixr2`/`rxode2` in NONMEM, Monolix, PKNCA e PopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — Analizza e converte i flussi e gli output di controllo NONMEM in modelli `rxode2` o `nlmixr2`.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Importa e traduce i modelli e i risultati Monolix `.mlxtran` in oggetti `rxode2`/`nlmixr2`.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — Costruisce a livello di codice modelli farmacometrici da elementi costitutivi di R e li compila in flussi di controllo NONMEM.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Metapacchetto e programma di installazione che uniscono i pacchetti R farmacometrici open source di Certara e le app Shiny.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Interfaccia R in stile tidyverse con script per l'esecuzione del motore di stima Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Automatizza la creazione di modelli Monolix, la ricerca di covariate statistiche e la valutazione della convergenza da R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — Trasforma RStudio in un ambiente di sviluppo di modelli NONMEM integrato e basato su script con flussi di lavoro convogliati.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — Utilità CLI Fast Go per l'analisi di file di output NONMEM `.lst` e la gestione degli invii di esecuzione.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — GUI desktop PyQt6 multipiattaforma (alternativa Pirana) per sfogliare, confrontare ed eseguire flussi di lavoro NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — Utilità R per l'invio, il monitoraggio e la gestione dei lavori Slurm HPC direttamente da R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — Dockerfile della community per distribuzioni NONMEM e PsN multiversione riproducibili.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — Configurazione Docker multipiattaforma e script wrapper per l'esecuzione parallela NONMEM, PsN e MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — Wrapper R leggero per richiamare NONMEM direttamente dagli script R.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — Estensione VS Code per file di controllo NONMEM con evidenziazione della sintassi, snippet e descrizioni comando CN/EN bilingue.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — Estensione VS Code che fornisce intelligence linguistica, diagnostica e documenti al passaggio del mouse per NMTRAN/NONMEM.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — Plug-in dedicato per l'evidenziazione della sintassi Vim/Neovim per la modifica dei flussi di controllo NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — Modalità principale minimalista di Emacs che fornisce evidenziazione della sintassi e supporto alla modifica per NONMEM.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — Guida all'installazione in lingua cinese e script di shell per gli strumenti NONMEM, PsN, Pirana e R PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — Workbench Local-first PopPK (alternativa Pirana) per NONMEM+PsN con derivazione del modello, diagnostica e reporting.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — Workbench NONMEM in lingua francese per la creazione di flussi di controllo, gestione della corsa, grafici diagnostici, VPC e reporting.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — Pacchetto R della Saarland University per l'avvio di NONMEM e il recupero dei risultati della corsa su Windows e Linux.

---

<a name="section-2"></a>

## 2. Motori open source per NLME e ODE

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — Framework R open source per la modellazione NLME PK/PD della popolazione (FOCE-I, SAEM, nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — Risolutore ODE compilato in C ad alta velocità e simulatore di studi clinici con tabelle di eventi in stile NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — Libreria curata di modelli clinici PopPK/PD e biologici/TMDD pubblicati per `nlmixr2` e `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — Aggiunge bootstrap, selezione covariata graduale e adattamenti precondizionati a `nlmixr2`.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — DSL conciso per specificare le matrici di covarianza dei blocchi triangolari inferiori (IIV/IOV) in `nlmixr2` e `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — Simulatore ODE gerarchico veloce compilato in C++ in R con sintassi ispirata a NONMEM per PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — Repository ufficiale complementare di modelli ODE `mrgsolve` pronti per l'esecuzione, inclusi modelli TMDD e PBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — Accelera le simulazioni `mrgsolve` su larga scala tramite l'esecuzione parallela in blocchi con `parallel` o `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — Memorizza `mrgsolve` output della simulazione nei set di dati Apache Arrow per ridurre il sovraccarico della memoria su larga scala.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — ODE C++ compilato e simulatore PK/PD analitico su misura per il dosaggio clinico di precisione.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — Framework di modellazione R end-to-end che genera simulazioni, stime, report Word/PPT e app Shiny.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — Libreria farmacometrica Python e strumento AMD (Automated Model Development) su NONMEM e `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — Wrapper R ufficiale attorno a Pharmpy per lo sviluppo automatizzato di modelli e la manipolazione del flusso di controllo.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — Libreria di estensione Stan che fornisce solutori farmacometrici compartimentali/ODE ed eventi NMTRAN per PopPK/PD bayesiano.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — Implementazione R open source dell'algoritmo SAEM per la modellazione PK/PD della popolazione NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Pacchetto di simulazione e visualizzazione longitudinale PopPK/PD interfacciato con Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Modellazione PopPK/PD parametrica e non parametrica e motore di dosaggio bayesiano basato su Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — Libreria Rust ad alte prestazioni per simulazione PK/PD analitica/ODE/SDE, NCA e modelli DSL.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — Motore computazionale Core Rust che implementa algoritmi di stima PopPK non parametrici (NPAG, NPOD, NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — Motore Rust NLME open source che supporta FOCE/FOCEI, SAEM, campionamento per importanza e `.ferx` DSL.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — Framework Python nativo per ODE meccanicistico PK/PD, QSP e inferenza gerarchica Bayesiana MIPD.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — Regressione non lineare per la farmacocinetica IV/extravascolare a 1 e 2 compartimenti con selezione del modello AICc e rilevamento di valori anomali.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — Framework Python PopPK automatizzato con inizializzazione dei parametri, modelli a 1/2 compartimento, NCA e GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — Kit di strumenti PK/PD leggero solo NumPy per NCA, adattamento IV/orale a 1 compartimento e modellazione Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Libreria PK compartimentale installabile su pip (`dtp-pkmodel`) con risoluzione SciPy ODE e grafici comparativi.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — Estende la modellazione basata su regole PySB con macro di dominio per modelli PK/PD a 1, 2 e 3 compartimenti.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — Piattaforma multilingue (Julia core + API/CLI Python) per simulazione PK/PD, NLME, NCA e BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — Framework Julia NLME open source che combina ODE meccanicistiche, modelli di Markov, ODE neurali e VPC.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — Simulatore Julia leggero e ad alta velocità per PK multicompartimento durante infusioni e dosaggio in bolo.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — App GUI MATLAB SimBiology open source per simulazione PK/PD, scansione dei parametri, adattamento e NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — Simula analiticamente i profili PK compartimentali lineari e calcola esattamente $C_{\max}$, $T_{\max}$, AUC e $t_{1/2}$.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — App web cinese leggera Streamlit per l'adattamento interattivo dei parametri PK compartimentali da dati Excel.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — App di modellazione e visualizzazione PK compartimentale basata su browser basata su WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — Studio scientifico WebGPU/Wasm basato su browser con plug-in di simulazione compartimentali PK, DDI e TDM integrati.

---

<a name="section-3"></a>

## 3. Preparazione dei dati, CDISC e controllo qualità

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — Preparazione del set di dati NONMEM end-to-end, controllo di qualità strutturale (`NMcheckData`), monitoraggio delle esclusioni e fusione degli output.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — Calcoli farmacometrici essenziali leggeri (AUC trapezoidale, CV%) per riepiloghi esplorativi e di simulazione.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — Kit di strumenti per l'assemblaggio dei dati per consolidare i domini delle sperimentazioni cliniche in set di dati PMx pronti per la modellazione.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — Gestore delle specifiche dei set di dati PMx basato su YAML per la convalida automatizzata, l'etichettatura e la generazione `define.pdf`.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — Calcola rapidamente il tempo trascorso dopo l'ultima dose (TAD) e la quantità di dose più recente attraverso record di dosaggio complessi.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — Toolbox pharmaverse modulare per la creazione di set di dati CDISC ADaM inclusi `ADPC`, `ADPP` e `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — Pratica suite di utilità R per la manipolazione dei dati PMx, matematica PK in forma chiusa e analisi dell'output PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — Analizza i file di elenco NONMEM in parametri ordinati e tabelle diagnostiche, inclusi OFV, numeri di condizione e contrazione ETA.

---

<a name="section-4"></a>

## 4. Analisi non compartimentale, bioequivalenza, IVIVC e dissoluzione

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — Motore R completo per NCA dense e sparse con conversione di unità, imputazione e supporto CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — App pharmaverse Shiny interattiva per NCA clinica con selezione visiva $\lambda_z$ ed esportazione di script R riproducibili.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Pacchetto R NCA di livello industriale allineato con le formule Phoenix WinNonlin e le convenzioni CDISC SDTM.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — Generatore di report NCA PDF e RTF in stile normativo basato su `NonCompart`.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — Interfaccia web Shiny interattiva senza codice per l'esecuzione di analisi PK non compartimentali.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — Analisi statistica della bioequivalenza e stima della dimensione del campione attraverso progetti crossover che replicano SAS PROC GLM/MIXED.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — Applicazione Shiny interattiva che integra l'analisi PK non compartimentale con le statistiche di bioequivalenza.
- [cran/bear](https://github.com/cran/bear) `(R)` — Analisi statistica della bioequivalenza media (ABE) e comparativa della biodisponibilità per progetti crossover e paralleli.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — Pacchetto R standard del settore per i calcoli del potere di bioequivalenza e delle dimensioni del campione (TOST, RSABE, ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — Pacchetto di valutazione della bioequivalenza ABEL allineato all'EMA per progetti crossover replicati di farmaci altamente variabili.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — Pacchetto Pure-Python per l'elaborazione dei dati farmacocinetici e statistiche di bioequivalenza crossover/parallela.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — Libreria Julia NCA ad alte prestazioni adatta allo sviluppo di farmaci e alla post-elaborazione di simulazioni di sperimentazioni su larga scala.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — Pacchetto Julia per la valutazione della bioequivalenza normativa utilizzando effetti misti e modelli lineari generalizzati.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — Libreria di analisi PK/PD Pure-Python che supporta NCA unit-aware, I/O NONMEM/ADNCA, adattamento di curve, BE e DDI.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — Flusso di lavoro IVIVC meccanicistico basato su PBPK che collega la distribuzione delle dimensioni delle particelle e la cinetica di dissoluzione alla PK orale in vivo.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — Esegue l'IVIVC di livello lineare A tramite deconvoluzione numerica e convoluzione gestendo griglie temporali disuguali.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — Framework Python IVIVS che combina la dissoluzione GI, ODE PK compartimentali e prove Monte Carlo per prevedere BE.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — Confronto del profilo di dissoluzione allineato a FDA/EMA utilizzando il fattore di somiglianza ($f_2$) e gli IC bootstrap $f_2$ al 90%.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — Test di similarità del profilo di dissoluzione non parametrico inclusi i test $f_1$, $f_2$, bootstrap $f_2$, MCR e $T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — Script di riferimento statistico in lingua cinese per studi di bioequivalenza.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — Plugin Scipion dalla Spagna per adattamento compartimentale, NCA, potere di bioequivalenza, somiglianza di dissoluzione e flussi di lavoro IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — Simula le distribuzioni di potenza e dimensione del campione per progetti di bioequivalenza a due stadi con decisioni provvisorie.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — Utilizza la simulazione per valutare le caratteristiche operative dei progetti adattivi di bioequivalenza a due stadi.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — Pacchetto di ricerca dell'Università di Lisbona che implementa misure di similarità f₂ per Cmax, AUC e profili di concentrazione in studi pilota di bioequivalenza.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — Si adatta a modelli misti per la bioequivalenza della progettazione replicata, con esempi pratici e una directory di convalida.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — Estensione IBM SPSS che espone i calcoli di potenza PowerTOST, dimensione del campione e intervallo CV di confidenza.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — Pacchetto Open Systems Pharmacology R per valutazioni di bioequivalenza virtuale con modelli PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Applicazione Radboudumc Shiny per NCA, test di bioequivalenza, pianificazione dello studio ed esportazione di analisi riproducibili.

---

<a name="section-5"></a>

## 5. Diagnostica, visualizzazione e report automatici

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — Moderno framework diagnostico basato su `ggplot2` per la bontà di adattamento NONMEM/NLME e grafici VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — Il classico supporto per la creazione di modelli NONMEM che fornisce diagnostica GOF basata su reticolo, VPC e grafici di screening delle covariate.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — I bridge `nlmixr2` inseriscono gli oggetti nei database standard `xpose` (`xpdb`) per la diagnostica GOF.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — Routine di tracciamento del controllo predittivo visivo e diagnostico basato su `ggplot2` nativo per `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Tracciamento e reporting diagnostico GOF standardizzato allineato all'ISoP su Monolix, NONMEM e `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — Grafici diagnostici esplorativi e di bontà di adattamento standardizzati, pronti per la pubblicazione per la farmacometria.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — Motore VPC veloce supportato da `data.table` che supporta VPC binned/binless (AQR/LOESS), pcVPC e censura BLQ.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — Pacchetto R flessibile per controlli predittivi visivi continui, categorici e basati sul tempo all'evento su tutte le piattaforme.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — Controllo predittivo posteriore (PPC) basato sulla simulazione che valuta i modelli PopPK/PD tramite metriche di esposizione NCA.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — Grafici forestali covariati automatizzati con incertezza direttamente dagli output NONMEM `.cov`, PsN bootstrap o SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — Genera grafici forestali con effetti covariati personalizzabili direttamente dai parametri del modello e dalle simulazioni `mrgsolve`.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — Pacchetto R e app Shiny per la produzione di forest plot standardizzati con effetto covariato nei report PopPK/PD (vedi anche [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Supporti grafici esplorativi Novartis (`ggplot2`) per PK/PD riproducibile e grafici esposizione-risposta.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — Generatore di tabelle di riepilogo LaTeX per pubblicazioni e invii su misura per report farmacometrici.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — Analizza le directory di esecuzione NONMEM e le specifiche YAML per generare tabelle di stima dei parametri pulite e pronte per il report.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — Automatizza il salvataggio di grafici e tabelle con percorsi di script sorgente e timestamp incorporati per la tracciabilità normativa.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — Estensione dell'analisi della sensibilità dei parametri locali e grafici per i modelli `mrgsolve` PK/PD e QSP.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — Generatore di report automatizzato basato su YAML per Microsoft Word e PowerPoint per `nlmixr2` adattamenti del modello.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — Workbench modulare Shiny PMx che combina gestione dati, PKNCA, simulazione `rxode2` e reporting Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — Piattaforma Shiny interattiva basata su `mrgsolve` per la simulazione PopPK/PD in tempo reale e l'esplorazione della popolazione virtuale.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — Piattaforma di visualizzazione del modello (Shiny) con editing in tempo reale `mrgsolve`, NCA, analisi di sensibilità e dati demografici NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — Generatore automatizzato di infografiche farmacometriche di livello editoriale dagli output del modello IRT NONMEM.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — Mirror sorgente CRAN del software guidato da Inserm per errori di distribuzione delle previsioni normalizzate e diagnostica di modelli non lineari a effetti misti.

---

<a name="section-6"></a>

## 6. Farmacologia clinica regolatoria, C-QTc, definizione della dose, esposizione-risposta e FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — App interattiva di revisione farmacologica clinica della FDA statunitense che inserisce dati CDISC SDTM/ADaM per revisioni PK/sicurezza automatizzate.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Semplifica la modellazione del white paper Garnett Concentrazione-QTc (C-QTc): preelaborazione, EDA, adattamento LME e diagnostica.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Tutorial pratico riproducibile sull'analisi C-QTc che implementa la modellazione LME del white paper Garnett e le previsioni ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — Suite ufficiale di sicurezza cardiaca in silico CiPA della FDA statunitense per la cinetica hERG, MCMC Bayesian Hill e simulazioni di potenziali d'azione.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — Modelli di regressione logistica bayesiana (BLRM) con prestiti EXNEX ed EWOC per escalation di Fase I singola/combinata.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — Framework orientato agli oggetti per l'escalation della dose di Fase I basata su modelli, inclusi progetti CRM, BLRM e dual-endpoint.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — Grammatica modulare per specificare, regole di arresto della catena e simulare progetti di determinazione della dose BOIN, mTPI-2, CRM e TITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — Metodologia MCP-Mod approvata dalle normative per la pianificazione, la progettazione ottimale e l'analisi dose-risposta negli studi di Fase II.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Disegno Bayesian Optimal Interval (BOIN) per studi di Fase I con agente singolo e combinazione nell'ambito del Progetto Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — Progetti BOIN-ET di Fase I/II assistiti da modelli che ottimizzano congiuntamente l'efficacia e la tossicità per identificare la dose biologica ottimale.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — Raccolta di progetti di studi clinici bayesiani in RStan tra cui CRM, TITE-CRM ed EffTox seamless Phase I/II.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — Progetti con metodo bayesiano di rivalutazione continua (CRM) a uno e due parametri e simulazioni delle caratteristiche operative.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — Pacchetto Foundational R per la determinazione della dose di Fase I tramite CRM e CRM tempo all'evento (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — Strumenti di modellazione dose-risposta Emax bayesiani e di massima verosimiglianza personalizzati per analisi di dosaggio di Fase II.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — Toolkit di modellazione esposizione-risposta bayesiana su Stan per endpoint binari/continui e grafici forestali decisionali.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — Pipeline di simulazione metodologica che dimostra errori di confondimento della metrica dell'esposizione nelle analisi oncologiche E-R e TTE.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — Libreria curata di modelli oncologici TGI ed E-R con transpilazione in NONMEM, SBML, `rxode2` e Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — Toolkit Python per l'adattamento della curva di crescita del tumore dello xenotrapianto preclinico e il calcolo del TGI% /% T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — Piattaforma di simulazione di studi clinici (CTS) indipendente dal motore che supporta entrambi i backend `rxode2` e `mrgsolve`.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — Progettazione sperimentale ottimale per modelli NLME che utilizzano la Fisher Information Matrix (FIM) per ottimizzare il campionamento e il dosaggio.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — Pacchetto di progettazione ottimale FIM per la popolazione che supporta covariate, IOV e ottimizzazione Fedorov-Wynn/PSO.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — PHUSE App brillante che riassume i margini di esposizione alle tossine a dosi ripetute e la traduzione tra specie per la giustificazione della dose FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — Scaling allometrico e strumento di previsione dei parametri PK fisiologici da animale a uomo per la proiezione FIH precoce.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — App Shiny interattiva per la convalida dei metodi bioanalitici che copre selettività, linearità, omoschedasticità e LOD/LOQ.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — App web Python per laboratori bioanalitici regolamentati per valutare le curve di calibrazione LC-MS di più giorni e le metriche di convalida.

---

<a name="section-7"></a>

## 7. Dosaggio di precisione (MIPD), monitoraggio terapeutico (TDM), PTA degli antimicrobici e TCI

<a name="section-7-1"></a>

### 7.1 Motori MIPD generali e validazione

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — Motore di elaborazione bayesiano TDM/MIPD open source convalidato dall'ospedale con CLI e server REST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — GUI desktop clinica per interpretare le concentrazioni di farmaci e calcolare adattamenti di dosaggio personalizzati tramite Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Repository XML aperto di modelli farmacocinetici di popolazione per i farmaci a indice terapeutico ristretto utilizzati da Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — Collegamenti Python per `tucuxi-core` abilitare previsioni PK con script e valutazione TDM retrospettiva in batch.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — Pacchetto MIPD basato su `rxode2` per la stima MAP-bayesiana e l'ottimizzazione dell'AUC/dose minima target.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — Motore di stima MAP-bayesiano leggero e veloce basato su modelli `mrgsolve` PopPK per TDM clinico.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — Modelli di applicazioni R Shiny pronti per la distribuzione per la creazione di calcolatrici TDM bayesiane basate su `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — Motore modulare di stima dei parametri MAP-bayesiani che opera direttamente sui modelli `PKPDsim`.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — Inferenza MCMC completamente bayesiana tramite Stan/Torsten che quantifica l'incertezza a posteriori nelle previsioni di dosaggio personalizzate.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — Equazioni di farmacologia clinica standardizzate per la funzione renale, i descrittori del peso corporeo e la matematica di base della farmacocinetica.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — Valuta l'accuratezza predittiva e la distorsione dei modelli PK/PD della popolazione su set di dati TDM storici nell'ambito della previsione bayesiana.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — Simula gli endpoint clinici PK/PD e le metriche di raggiungimento degli obiettivi nell'ambito dei protocolli di sperimentazione MIPD adattivi.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — Quadro di valutazione esterno riproducibile per il benchmarking dei modelli PopPK/PD pubblicati su coorti TDM ospedaliere locali.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — Codice complementare CC0 e materiali per la valutazione pubblicata di `posologyr` per l'individualizzazione della dose basata su modello.

<a name="section-7-2"></a>

### 7.2 PK/PD degli antimicrobici, PTA/CFR e TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — PWA del browser offline per il dosaggio dell'AUC della vancomicina con Sawchuk-Zaske, MAP bayesiana a 2 compartimenti e avvisi clinici.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — App coreana per la vancomicina TDM Shiny che implementa un modello di dosaggio bayesiano PopPK a 2 compartimenti.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — App Shiny open source per la simulazione del dosaggio della vancomicina PopPK e l'automazione TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — Kit di strumenti Excel/VBA distribuito in ospedale per il dosaggio empirico di vancomicina e AUC24/MIC trapezoidale a livello accoppiato.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — Simulatore di dosaggio bayesiano monorepo a base lucida con moduli MIPD meropenem e piperacillina-tazobactam.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — App clinica interattiva TDM/MIPD Shiny (Università di Berna) per il dosaggio personalizzato della flucloxacillina.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — Flusso di lavoro riproducibile di simulazione PK/PD Monte Carlo che valuta PTA e CFR congiunti per ceftazidima-avibactam.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — Calcolatore del dosaggio farmacocinetico di aminoglicosidi non trapezoidali leggero basato su browser da parte di un farmacista ID.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — Calcolatore didattico del dosaggio della gentamicina che illustra le regole cliniche di dosaggio farmacocinetico e i controlli di sicurezza.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — Repository di modelli PopPK di rifampicina open source e simulatore di dosaggio interattivo `mrgsolve` Shiny.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — Ambienti di simulazione compatibili con le palestre che modellano il raggiungimento degli obiettivi PK/PD degli antibiotici e la dinamica batterica.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — Simulatore antimicrobico ospedaliero didattico con grafici concentrazione-tempo e indici PK/PD come AUC/MIC e tempo al di sopra della MIC.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — Codice di studio Monte Carlo per la valutazione della stima dell'AUC bayesiana della vancomicina con pazienti virtuali e un'implementazione di riferimento del modello Goti.

<a name="section-7-3"></a>

### 7.3 Immunosoppressori, indice terapeutico ristretto e calcolatori ospedalieri

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — Applicazione Shiny alimentata da `mapbayr` per il dosaggio di precisione basato sul modello di busulfano in pazienti pediatrici sottoposti a trapianto di cellule staminali emopoietiche.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — Previsione bayesiana e simulazione del dosaggio adattativo per la terapia di mantenimento con infliximab nell'IBD (vedi anche [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — Stima le concentrazioni plasmatiche di digossina e lo stato dell'intervallo terapeutico in base alle variabili fisiologiche e alla cronologia del dosaggio.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — Suite completa di calcolatori per farmacie ospedaliere che copre l'AUC della vancomicina, gli aminoglicosidi, la fenitoina, l'eparina e la TPN in terapia intensiva neonatale.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — Calcolatore del dosaggio pediatrico basato sul peso (mg e ml) lato cliente a dipendenza zero basato sulle linee guida NZF.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — Simulatore interattivo di addestramento ICU CRRT con monitoraggio della frazione di filtrazione in tempo reale e calcolatore integrato del dosaggio dei farmaci.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — App web completa per il supporto alle decisioni cliniche che raggruppa il dosaggio del peso renale aggiustato e i calcolatori della velocità di infusione endovenosa.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — Sistema di screening automatico delle prescrizioni cliniche (PASS) open source con avvisi a più livelli e controlli DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — Raccolta di circa 24 strumenti farmaceutici clinici basati su browser per i farmacisti giapponesi, inclusi calcolatori del dosaggio renale.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — Calcolo automatizzato delle dosi equivalenti di farmaci psicotropi utilizzando gli standard psichiatrici giapponesi.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — SPA lato client per calcoli farmacocinetici bi-esponenziali e confronti di curve multi-regime Plotly.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — Riferimento bilingue sulla medicina egiziana con strumenti per la dose pediatrica e l'interazione dei farmaci.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — App didattica di terapia intensiva per confrontare le stime della funzionalità renale ed esplorare gli aggiustamenti della dose renale per farmaci selezionati.

<a name="section-7-4"></a>

### 7.4 Anestesia TCI, trattamento del sovradosaggio da oppioidi e PK/PD glucosio-insulina

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — Libreria Python open source per la modellazione TIVA/TCI PK/PD (Schnider, Marsh, Minto, Eleveld, Gepts) e formule LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — PWA offline che simula TCI/TIVA per propofol e remifentanil con modellizzazione dell'interazione PD a doppio farmaco.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — Simulatore PK/PD per anestesia multifarmaco (BIS, MAP, gittata cardiaca) che funge da punto di riferimento per il controllo a circuito chiuso/RL.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — Simulatore completo di risposta del paziente TIVA che modella 4 farmaci, pompe TCI, stress chirurgico e dinamica dei fluidi.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — Implementa algoritmi TCI della velocità di infusione e aggiornamento bayesiano a circuito chiuso per propofol e remifentanil PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — Simulatore PK multicompartimento Python che calcola le velocità di infusione della pompa TCI e le curve del plasma rispetto al sito effettore.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — Simulatore PK/PD e TCI anestetico offline a 3 compartimenti basato su browser con bande di variabilità e previsione BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — PWA offline che simula la PK del rocuronio e il blocco neuromuscolare (TOF) in 5 modelli clinici validati.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — Simulatore TCI del sito effettore per remimazolam che implementa il modello PK Masui (2022) con esportazione CSV.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Simulatore interattivo TCI del sito degli effetti del propofol costruito sul framework PK/PD di Eleveld (2018).
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — Demo interattiva di simulazione della farmacocinetica dell'infusione FastAPI + Svelte IV ("Dr. Dosis") con visualizzazione della pompa.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — Modello meccanicistico PK/PD della FDA statunitense che simula la depressione respiratoria indotta da oppioidi e regimi di salvataggio con naloxone.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — Libreria C# e API che analizzano i segni di prescrizione a testo libero per calcolare gli equivalenti massimi di milligrammi di morfina giornalieri (MME).
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — Implementazione Python del simulatore PK/PD di glucosio-insulina UVA/Padova di tipo 1 approvato dalla FDA.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — Simula la dinamica metabolica del glucosio-insulina umana e la farmacocinetica dell'insulina per i test del pancreas artificiale a circuito chiuso.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — Identificazione e previsione personalizzata dei parametri PK/PD UVA/Padova glucosio-insulina da CGM e registri della pompa.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — Simulatore didattico che accoppia propofol e remifentanil PK/PD a un modello di circolazione Windkessel per visualizzare la pressione sanguigna e il BIS durante l'induzione dell'anestesia.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — Simulatore di ricerca TCI Remimazolam che implementa il modello Eleveld, inclusi BIS previsti, MOAA/S ed effetti del metabolita attivo.

<a name="section-7-5"></a>

### 7.5 Monitoraggio multicompartimentale e calibrazione dinamica

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — Tracker PK incentrato sulla privacy con 4 stimatori di calibrazione del livello ematico (MAP, EKF, OU-Kalman) e integrazione MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — Motore Swift PK nativo che implementa cinetica di deposito bifasica a 3 compartimenti e modelli di assorbimento multi-percorso.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — Tracker PK Web che supporta la cinetica flip-flop, l'assorbimento in cascata a 3 compartimenti e la calibrazione bayesiana/EKF.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — Simulatore web locale multilingue per curve concentrazione-tempo a 3 compartimenti in tempo reale e visualizzazione dell'AUC.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — Kit di strumenti offline Flutter multipiattaforma con simulazione della curva PK di sovrapposizione multicompartimento e sequenza temporale del dosaggio.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — Simulatore browser lato client per la PK dell'estradiolo a 3 compartimenti e l'inferenza bayesiana con regimi di dosaggio arbitrari.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — Simulatore desktop Windows per profili concentrazione-tempo con diversi programmi e formulazioni di dosaggio di ormoni e peptidi.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — Quaderni esplorativi che combinano segnali indossabili e PK semplificata dei glucocorticoidi per stimare la discrepanza tra la domanda fisiologica e l'esposizione al farmaco.

---

<a name="section-8"></a>

## 8. PBPK, IVIVE, interazioni farmacologiche e popolazioni speciali

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — Piattaforma di modellazione PBPK dell'intero corpo open source di punta con fisiologia di adulti, bambini e popolazioni speciali.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — Biosimulazione multiscala e strumento meccanicistico QSP/PBPK che integra PK-Sim per reti di reazione personalizzate.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — Motore computazionale fondamentale, strutture dati e kernel di simulazione condivisi nella suite OSP.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — Interfaccia R programmatica per simulazioni batch PK-Sim/MoBi headless, analisi dei parametri e reporting.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — Interfaccia programmatica MATLAB per la simulazione batch e l'identificazione dei parametri dei modelli PK-Sim e MoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — Automatizza flussi di lavoro di qualificazione standardizzati, diagnostica e report normativi per i modelli OSP PBPK/QSP.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — Stima programmatica dei parametri, ottimizzazione e analisi dell'incertezza per i modelli PK-Sim e MoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — Framework di visualizzazione R orientato agli oggetti (`tlf`) per tabelle, elenchi e figure di qualificazione standardizzati.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — Pacchetto di utilità condivisa che fornisce routine di convalida, controllo del tipo e supporto nei pacchetti OSP R.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — Libreria sottoposta a revisione paritaria di modelli qualificati di sostanze PBPK open source e rapporti di valutazione.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — Repository centralizzato che compila automaticamente i report di qualificazione PBPK a livello di piattaforma (DDI, pediatria, trasportatori).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — Piano di qualificazione PBPK di livello normativo e set di dati che valutano le interazioni farmaco-farmaco mediate dal CYP3A4.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — Pacchetto formale di qualificazione OSP che convalida il ridimensionamento pediatrico e l'ontogenesi dell'enzima CYP3A4 dai neonati agli adolescenti.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — Modello PBPK del corpo intero e rapporto di valutazione per la vancomicina incentrato sulla clearance renale mediata dal GFR.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — Modello PBPK validato per tutto il corpo di voriconazolo che cattura il metabolismo non lineare e gli effetti CYP2C19/CYP3A4.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — Modellazione PBPK di tutto il corpo delle interazioni farmaco-farmaco-gene clinicamente critiche tra voriconazolo e tacrolimus.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — Struttura PBPK della gravidanza di tutto il corpo che incorpora la fisiologia gestazionale e il trasferimento placentare materno-fetale.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — Elementi costitutivi del PBPK durante l'allattamento per simulare il trasferimento dei farmaci nel latte materno e l'esposizione sistemica del neonato.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — Repository di modelli PBPK e DDI/DDGI sottoposti a peer review gestito dall'Università del Saarland.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — Integra la stima dei parametri SAEM NLME con i modelli PBPK/QSP corpo intero di OSP Suite.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Pacchetto flusso di lavoro R standardizzato che gestisce progetti PBPK/QSP multi-scenario OSP Suite tramite modelli Excel.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Script ufficiali Certara R per il controllo programmatico del simulatore Simcyp e l'analisi degli output PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — Flusso di lavoro R ad alto rendimento (`SimRFlow`) che interroga le proprietà ChEMBL/PubChem per le esecuzioni batch di Simcyp PBPK.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — Pacchetto tossicocinetico ad alto rendimento (`httk`) per la modellazione PBPK generica, coefficienti di partizione e IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — Piattaforma interattiva Shiny (`PLETHEM`) che integra `httk` e `deSolve` per PBPK ad alto rendimento, IVIVE e dosimetria inversa.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — Implementa e confronta i metodi del coefficiente di partizione tissutale ($K_p$) (Rodgers & Rowland, Berezhkovskiy, ecc.) in `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — Archivio del workshop che fornisce modelli di codice `mrgsolve` pratici e casi di studio per PBPK e QSP total-body.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — Codice complementare per la modellazione `mrgsolve` PBPK/QSP inclusi script di calcolo trasparenti Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Flussi di lavoro di modellazione PBPK gerarchica bayesiana open source utilizzando Julia (Turing.jl), Stan/Torsten e R.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — Modello PBPK per tutto il corpo open source, code-first (PBPKedu) scritto in modo trasparente in `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — Framework di simulazione e reporting Python basato su `libRoadRunner` per modelli PBPK SBML riproducibili.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — Modello PBPK SBML per tutto il corpo di glimepiride che modella esplicitamente il danno renale, la cirrosi e la genetica del CYP2C9.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — Modello PBPK/PD SBML accoppiato di dapagliflozin che valuta la compromissione epatorenale e l'escrezione urinaria di glucosio.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — Modello PBPK orale Dual Python/R che cattura il metabolismo epatico di primo passaggio e la sensibilità del legame proteico ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — Flusso di lavoro ufficiale di MathWorks che collega i descrittori Python/RDKit con MATLAB SimBiology per la simulazione dell'assorbimento orale.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — Modello PBPK corpo intero MATLAB SimBiology/SBML per radiofarmaci mirati al PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — Strumento accademico di modellazione fisiologica/PBPK basato su R per la simulazione di DDI metabolici e di trasporto.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — Analisi di sensibilità globale sensibile alla correlazione per modelli PK-Sim e MoBi, inclusi endpoint PK scalari e profili completi di concentrazione e tempo.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — Costruisce modelli PBPK/PD modulari dell'intero corpo in SBML combinando la fisiologia condivisa con componenti specifici del composto.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — Flusso di lavoro PBBM orale che collega valutazione della solubilità, modelli di dissoluzione in vitro e simulazione PBPK, con un esempio vericiguat.

---

<a name="section-9"></a>

## 9. Farmaci biologici, TMDD, ADC, CAR-T, immunogenicità e QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Modelli PBPK biologici code-first/mAb per tutto il corpo con riciclo di FcRn e vasi linfatici in Julia e R.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — Modello PBPK del corpo intero per il coniugato anticorpo-farmaco (ADC) BAY-794620 che cattura la disposizione macromolecolare.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — Modellazione meccanicistica di criteri di legame, PK, identificabilità e controllo ottimale per gli attivatori bispecifici delle cellule T (TCE).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — Modello PBPK multiscala per la terapia antitumorale BiTE codificata da mRNA che cattura il traffico, la traduzione e la PK degli anticorpi.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — SimBiology PBPK framework per il rilascio di nanoparticelle lipidiche (LNP) e terapie anticorpali codificate da mRNA.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — Piattaforma di scoperta di circRNA per piccoli campioni con il primo modello circRNA PK meccanicistico a 6 compartimenti (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — Simulatore spaziotemporale 3D di PDE accoppiato che modella l'esaurimento CAR-T, la fuga dell'antigene e l'ipossia nei tumori solidi.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — Pipeline ODE Pure-Python per la cinetica di uccisione del bersaglio effettore CAR-T, l'esaurimento delle cellule T e la previsione della risposta.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — Piattaforma basata su agenti ad alte prestazioni che modella il traffico di CAR-T, l'infiltrazione e l'uccisione di organoidi tumorali.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — Strumento meccanicistico della FDA statunitense che prevede la proliferazione delle cellule T ex vivo e l’immunogenicità MHC-II/rischio ADA per i prodotti biologici.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — Raccolta Julia open source che ricostruisce e convalida i modelli di cinetica cellulare PK/PD, QSP e CAR-T pubblicati.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — Toolbox BMS MATLAB che standardizza i flussi di lavoro SimBiology QSP, analisi di sensibilità globale e calibrazione VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — App Genentech SimBiology GUI che consente la calibrazione riproducibile del modello QSP, la generazione di popolazione virtuale e la diagnostica.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — Quadro di popolazione virtuale Pfizer QSP con campionamento Metropolis-Hastings e calibrazione dell'efficacia oncologica longitudinale.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — Piattaforma QSP immuno-oncologica meccanicistica multiscala che modella le interazioni tumore-immunità e le terapie checkpoint.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — Libreria di solutori ODE rigidi accelerati da GPU di NVIDIA BioNeMo per simulazioni QSP VPop ultraveloci e su larga scala.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — Rete di reazione simbolica DSL che compila modelli QSP meccanicistici in risolutori ODE/SDE/jump ad alte prestazioni.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — Framework Python basato su regole per segnalazione biochimica modulare e modelli QSP che generano reti di reazione e ODE.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — Biologia dei sistemi Python e ambiente QSP che combinano le definizioni del modello Antimony con la simulazione SBML libRoadRunner.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — Simulatore di percorsi complessi open source che supporta la simulazione deterministica/stocastica e la stima dei parametri per SBML QSP.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — Compilatore COSBI e Università di Trento che traduce i modelli scientifici MATLAB in C ottimizzato per simulazioni QSP ripetute.

---

<a name="section-10"></a>

## 10. IA, ML, SciML e RL in farmacologia clinica e farmacometria

<a name="section-10-1"></a>

### 10.1 Agenti LLM, MCP, RAG ed estrazione di conoscenze

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — Piattaforma ad agenti open source che espone le funzioni farmacometriche R come API REST e un server MCP per LLM.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — Integra Claude Code nei flussi di lavoro farmacometrici per l'analisi e lo scripting della PK della popolazione guidati dall'intelligenza artificiale.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — Server MCP per IDE RStudio che consente agli agenti LLM di eseguire script di farmacometria R e acquisire grafici diagnostici.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — Libreria curata di flussi di controllo NONMEM PopPK/PD co-sviluppati e sottoposti a debug con LLM come benchmark di codifica.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — Suite di agenti LLM open source (incluso Talk2BioModels) per interrogare e simulare modelli farmacologici di sistemi.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — Server MCP che collega gli agenti LLM direttamente alle etichette dei farmaci openFDA, FAERS, Orange Book e Purple Book.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — Assistente RAG locale che indicizza la documentazione tecnica PK-Sim e MoBi e gli elementi costitutivi per la risoluzione dei problemi PBPK.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — Server MCP Python standard che racchiude algoritmi PK multicompartimento per la registrazione e le query della dose di agenti AI.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Il plugin Claude Code assiste i farmacologi clinici nella stesura dei protocolli di Fase 1 (FIH, SAD/MAD, DDI) e degli ICF.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — Runtime RAG agentico LangGraph per DDI basata sull'evidenza, farmacogenomica (PGx), ADR e intelligence sulle etichette FDA.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — Pipeline per l'estrazione della conoscenza, la messa a punto del LLM e il benchmarking per la previsione dell'interazione farmaco-farmaco (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — App RAG ibrida che analizza le etichette ufficiali dei farmaci FDA e fa riferimenti incrociati ai segnali FAERS per domande e risposte sulla sicurezza clinica.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — LangGraph autonomo + ChromaDB agenti RAG con riferimenti incrociati alle etichette FDA, PubMed e linee guida per le query DDI.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — Il sistema LLM multi-agente potenziato da RAG di Genentech interroga le basi di conoscenza biomedica per il ragionamento sulle proprietà molecolari.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — Classificatore di testo binario NLP/ML che seleziona automaticamente la letteratura biomedica per studi sui parametri PK in vivo.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — Analizza il pacchetto PMDA giapponese ufficiale inserendo file XML per estrarre i parametri PK e tracciare le curve di concentrazione stimate.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — Pipeline di text mining assistita da LLM che standardizza dati PK da più fonti (>1.000 farmaci) con modelli di previsione dell'emivita.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — API REST di farmacovigilanza che fornisce il controllo delle prescrizioni e l'analisi delle interazioni farmacocinetiche tra farmaci.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — LLM biomedico multimodale e framework di agenti con strumenti di previsione ADMET e analisi DDI integrati.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — Agente di progettazione di farmaci in linguaggio naturale che integra ADMET-AI per l'eliminazione, l'assorbimento, il metabolismo e lo screening della tossicità.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — Normalizza i nomi dei farmaci con RxNorm ed estrae prove di interazione dalle etichette dei farmaci FDA, con un [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — Progetto didattico dell'Università di Bari che combina caratteristiche dell'ontologia ChEBI e foreste casuali per classificare la gravità dell'interazione farmaco-farmaco.

<a name="section-10-2"></a>

### 10.2 PINN, ODE neurali, UDE e SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Applica gli ODE neurali alla previsione clinica della farmacocinetica attraverso regimi di dosaggio mai visti, confrontati con NLME e LSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — Base di codice ODE neurale per la previsione longitudinale della concentrazione-tempo della PK con covariate del paziente.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — Struttura ODE neurale interpretabile con pesi pre-addestrati per la previsione generalizzabile della curva PK basata sui dati.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — Pipeline PMx di popolazione end-to-end che combina trasformatori, ODE neurali ed effetti casuali VAE con VPC.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — Modelli a compartimenti profondi che combinano vincoli ODE compartimentali con reti neurali per l'apprendimento covariato.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — Workshop ufficiale PAGE che mostra DeepPumas (DeepNLME) che incorpora ODE e UDE neurali nei modelli PopPK/PD.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — Il repository Fraunhofer SCAI confronta SciML con PopPK meccanicistico e ML classico per la previsione della PK in oncologia.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — Reti neurali informate dal modello di compartimento (PINN/fPINN) che catturano diffusione anomala e PK/PD variabile nel tempo.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — Benchmark aperto e riproducibile della rete neurale informata dalla fisica (CMT-PINN) su dati PK pubblici in vivo.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — Accelera la calibrazione della popolazione virtuale QSP accoppiando l'inferenza NLME con modelli surrogati ML.

<a name="section-10-3"></a>

### 10.3 RL e apprendimento profondo per il dosaggio di precisione e il TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — RL profondo offline (`smdbcq`) addestrato sui dati dello studio COMBINE-AF per ottimizzare il dosaggio sequenziale di warfarin.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — RL contestuale multi-armed bandit (Linear-UCB) per il dosaggio personalizzato di warfarin con caratteristiche cliniche e genotipiche.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — Script di apprendimento automatico che prevedono dosi di mantenimento stabili di warfarin utilizzando covariate farmacogenetiche e cliniche.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — Integra la PBPK di popolazione con l'apprendimento di rinforzo per ottimizzare il dosaggio di benazepril in coorti con insufficienza renale.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — Abbina un simulatore di PDE tumorale 3D con Gymnasium/SB3 per una RL profonda guidata dalla fisica del dosaggio personalizzato della chemioterapia.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — Rete neurale ricorrente (PK-RNN-V) che sfrutta il dosaggio longitudinale dell'EHR/registrazioni di laboratorio per la previsione del TDM della vancomicina.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — RNN autoregressivo ibrido + testa PK meccanicistica a 2 compartimenti (PKRNN-2CM) per previsioni interpretabili della vancomicina.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — Pipeline ML con spiegabilità SHAP che prevede le dosi iniziali di vancomicina per raggiungere l'AUC target (400–600 mg·h/L).
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — Pipeline LSTM attenzione/consapevole del tempo end-to-end con aumento dei dati sintetici per la previsione di valle del tacrolimus.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — Pipeline modulare di deep learning GRU e app Streamlit per la previsione della valle del tacrolimus e l'aggiustamento della dose.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — La previsione ricorrente della rete neurale ha attivato le traiettorie del tempo di tromboplastina parziale (aPTT) durante la terapia con eparina IV.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — Codice di accompagnamento cartaceo che confronta gli approcci di apprendimento automatico e un nomogramma Pmetrics per la stima di una dose iniziale di daptomicina.

<a name="section-10-4"></a>

### 10.4 Farmacometria automatizzata, covariate con ML e dati sintetici

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — Automatizza la selezione strutturale e covariata NONMEM/NLME PopPK/PD utilizzando GA, RF, GBRT, processi gaussiani e PSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — Il framework CPT:PSP AutoML di Genentech semplifica la modellazione end-to-end e l'interpretabilità per la farmacologia clinica.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — Applica i valori SHAP ai modelli ML per dedurre forme funzionali matematiche ottimali delle covariate dei pazienti nella modellazione PK.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — Utilizza la selezione delle caratteristiche neurali differenziabili dei cancelli stocastici per automatizzare e accelerare lo screening delle covariate PopPK.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — Prototipo di regressione simbolica neurale per la scoperta automatizzata di strutture di covariate farmacometriche.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — Confronta ML con PMx/GWAS tradizionale per l'imputazione e la selezione di covariate SNP ad alta dimensione in PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — Valuta i generatori di dati sintetici dei pazienti che preservano la privacy (Avatar, VAE, CTGAN) per coorti di farmacologia clinica.

<a name="section-10-5"></a>

### 10.5 Previsione di PK umana e ADME mediante ML/DL

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — Quadro di deep learning di Novartis che prevede profili completi di concentrazione plasmatica nel tempo e PK compartimentale da SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — Pipeline ML a due stadi che combina descrittori chimici e PK animale prevista per prevedere CL, Vdss, t1/2 e fu umani.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — Piattaforma GNN veloce basata su Chemprop addestrata su benchmark TDC che prevedono oltre 40 proprietà ADMET e PK su larga scala.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — Quadro di apprendimento profondo multimodale con attenzione incrociata della sottostruttura che prevede la PK orale umana (CL/F, Vz/F, t1/2, AUC, F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — Combina GNN (Chemprop/D-MPNN) e ML insieme a flussi di lavoro PBPK per prevedere la PK di piccole molecole umane.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — Alberi decisionali potenziati con gradiente che prevedono i parametri PK IV umani (CL, Vd, t1/2, MRT, fu) da 1.352 composti.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — Arricchisce i modelli di base molecolare tramite l'apprendimento multi-task sequenziale guidato da ADME PK.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — Integra PBPK/TMDD minimi con classificatori ML basati su alberi per valutare la farmacologia del target iniziale di mAb e la fattibilità PK/PD.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — Quadro di modellazione PBPK assistito dall'intelligenza artificiale che prevede il rilascio di tumori tramite nanoparticelle e la farmacocinetica dei tessuti.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — Codice di benchmark industriale e set di dati di Biogen per la validazione futura di ML/DL su endpoint ADME in vitro.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — Architetture e pipeline ML scalabili di scienza aperta per la previsione riproducibile degli endpoint ADMET e DMPK.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — GNN multi-task addestrato su ChEMBL che prevede l'inibizione attraverso le 5 principali isoforme del CYP450 per lo screening della responsabilità DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Integra il set di dati PK IV umano di Lombardo con pipeline di modellazione QSP/PK per la progettazione generativa di farmaci.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — Quaderni di ricerca dell'Università di Scienze Mediche di Shahid Beheshti che stimano la frazione plasmatica non legata da descrittori molecolari e impronte digitali.

---

<a name="section-11"></a>

## 11. Dati aperti di PK clinica, benchmark e cataloghi

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — Database aperto di farmacocinetica (PK-DB) FAIR che cura le curve PK cliniche, i genotipi e il danno d'organo tramite API.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — Profili clinici concentrazione-tempo PK digitalizzati e curati e set di dati DDI dalla letteratura per la qualificazione PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — Benchmark standard e set di dati tutorial PopPK/PD (bolo/infusione a 1 e 2 compartimenti) per `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — Set di dati farmacocinetici e farmacodinamici pronti all'uso per il benchmarking e la formazione su M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — Set di dati PK reali e simulati a dose singola/multipla strutturati per la convalida delle implementazioni del software NCA e PK.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — Set di dati di benchmark ADME/PK standardizzati pronti per l'intelligenza artificiale (CL, t1/2, Caco-2, PPB, CYP) con suddivisioni dello scaffold e classifiche.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — Suite di benchmark di proprietà ADMET e PK ripulita e estratta da LLM che copre assorbimento, PPB, BBB, CYP e liquidazione.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — Directory gestita da ISoP di programmi universitari, riviste, conferenze, tutorial e libri di testo di farmacometria.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — Elenco curato della community di documenti, strumenti e risorse AI/ML per farmacometria, PBPK e QSP.

---

<a name="section-12"></a>

## 12. Manuali aperti e laboratori multilingue

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — Tutorial aperto ufficiale di PumasAI che copre la preparazione clinica della PK, l'NCA allineata alla FDA/EMA e i flussi di lavoro di dati continui in Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — Libro di testo coreano open source che insegna la pratica NCA e la valutazione della bioequivalenza in R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — Codice didattico che dimostra gli algoritmi di stima NLME (FO/FOCE/FOCE-I) che collegano R e NONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — Archivio complementare per Farmacocinetica con R con script riproducibili e un'app vancomicina TDM Shiny.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — Archivio complementare per farmacometria con NONMEM e R con flussi di controllo NONMEM verificati e codice R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — Workshop di farmacometria per principianti PIPET che copre la codifica NONMEM, la preparazione del set di dati, le covariate e il collegamento PK-PD.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — Libro di testo aperto che spiega ADME, clearance, distribuzione, NCA e PK compartimentale per lo sviluppo di farmaci.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — Compilazione basata sul Web delle linee guida normative e delle pratiche di convalida della farmacocinetica popolare coreana MFDS.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Progetti Capstone che dimostrano come trasformare i modelli meccanicistici QSP ODE in dashboard interattivi di R Shiny.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — Corso interattivo Jupyter Notebook di livello universitario che tratta la PK compartimentale, la PBPK e l'ottimizzazione del dosaggio.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — Tutorial R strutturati per l'analisi dei dati di farmacia clinica e farmacometria dell'Università del Saarland.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — App web educativa in lingua francese per l'apprendimento e il calcolo dei concetti fondamentali di farmacocinetica.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — Libro di testo OER portoghese che tratta matematica farmaceutica, diluizione, bioequivalenza e farmacocinetica computazionale.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — Corsi ENSAI con materiali francesi ed esempi pratici di modelli PK/PD non lineari a effetti misti.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Cartella di lavoro sulle equazioni differenziali in lingua spagnola con un esercizio di dosaggio farmacocinetico funzionante in Julia.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — Simulatore didattico interattivo monocompartimento che confronta la somministrazione di boli orali e IV, dosi ripetute e variabilità interindividuale.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — Applicazione didattica brillante della Saarland University per semplici simulazioni farmacocinetiche.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — Workshop giapponese `nlmixr2` e `rxode2` riguardante la selezione dei compartimenti, le covariate e la diagnostica con dati PK simulati sugli anticorpi monoclonali.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — Simulatore Shiny educativo bilingue per PK lineare a un compartimento.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Simulatore didattico bilingue per l'insegnamento del contrasto TC che utilizza il modello compartimentale dell'intero corpo Bae per tracciare le curve di potenziamento vascolare e degli organi.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — Simulatore di ricerca e insegnamento in lingua russa con una componente PK per l'assorbimento, l'eliminazione e il monitoraggio della concentrazione.

---

## Avvertenza

Questo catalogo è una selezione personale e indipendente di repository GitHub pubblici e open source, realizzata a scopo informativo e didattico. Le opinioni e le scelte sono dell’autore e non rappresentano il datore di lavoro o gli enti a cui è affiliato. L’inclusione di un repository non implica approvazione, convalida o raccomandazione di software, fornitori o metodi di dosaggio clinico, né costituisce un parere medico o normativo. Prima dell’uso, spetta a chi consulta il catalogo verificare la licenza, lo stato di convalida e la conformità normativa.
