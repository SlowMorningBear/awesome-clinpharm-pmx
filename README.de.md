# Ressourcen für klinische Pharmakokinetik und Pharmakometrie (ClinPharm und PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | **Deutsch** | [Русский](README.ru.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [فارسی](README.fa.md)

> Mehrsprachiges Verzeichnis mit **370 Open-Source-Repositorien auf GitHub** zur klinischen Pharmakokinetik, Pharmakometrie und ihren Anwendungen im Bereich der künstlichen Intelligenz. Es umfasst Werkzeuge, Forschungscode, Datensätze und Lehrmaterialien.

Die Projektbeschreibungen wurden maschinell übersetzt.

---

## Inhaltsverzeichnis

- [1. Workflows, Editoren und Orchestrierung](#section-1)
- [2. Open-Source-Engines für NLME und ODE](#section-2)
- [3. Datenaufbereitung, CDISC und Qualitätskontrolle](#section-3)
- [4. Nichtkompartimentelle Analyse, Bioäquivalenz, IVIVC und Wirkstofffreisetzung](#section-4)
- [5. Diagnostik, Visualisierung und automatisierte Berichte](#section-5)
- [6. Regulatorische klinische Pharmakologie, C-QTc, Dosisfindung, Expositions-Wirkungs-Beziehung und FIH](#section-6)
- [7. Modellgestützte Präzisionsdosierung (MIPD), TDM, antimikrobielle PTA und TCI](#section-7)
  - [7.1 Allgemeine MIPD-Software und Validierung](#section-7-1)
  - [7.2 PK/PD von Antiinfektiva, PTA/CFR und TDM](#section-7-2)
  - [7.3 Immunsuppressiva, enge therapeutische Breite und klinische Rechner](#section-7-3)
  - [7.4 TCI in der Anästhesie, Behandlung von Opioidüberdosierungen und Glukose-Insulin-PK/PD](#section-7-4)
  - [7.5 Mehrkompartiment-Tracking und dynamische Kalibrierung](#section-7-5)
- [8. PBPK, IVIVE, Arzneimittelinteraktionen und besondere Populationen](#section-8)
- [9. Biologika, TMDD, ADC, CAR-T, Immunogenität und QSP](#section-9)
- [10. KI, ML, SciML und RL in klinischer Pharmakologie und Pharmakometrie](#section-10)
  - [10.1 LLM-Agenten, MCP, RAG und Wissensextraktion](#section-10-1)
  - [10.2 PINN, neuronale ODE, UDE und SciML](#section-10-2)
  - [10.3 RL und Deep Learning für Präzisionsdosierung und TDM](#section-10-3)
  - [10.4 Automatisierte Pharmakometrie, ML-Kovariaten und synthetische Daten](#section-10-4)
  - [10.5 Vorhersage menschlicher PK und ADME mit ML/DL](#section-10-5)
- [11. Offene klinische PK-Datensätze, Benchmarks und Verzeichnisse](#section-11)
- [12. Offene Lehrbücher und mehrsprachige Workshops](#section-12)

---

<a name="section-1"></a>

## 1. Workflows, Editoren und Orchestrierung

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — Kern-CLI-Toolkit zur Automatisierung von NONMEM-Workflows (Bootstrapping, SCM, VPC, SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — Plattformübergreifende, Scheduler-unabhängige CLI-Ausführungs-Engine für NONMEM-Läufe (lokal, Slurm, SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — R-Paket für NONMEM-Laufmanagement, Modell-Abstammungsverfolgung und reproduzierbare Laufprotokolle.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — Erweitert `bbr` um die Verwaltung, Ausführung und Zusammenfassung Bayes'scher pharmakometrischer Modelle mithilfe von Stan und NONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — Low-Level-R-Parser und Serialisierer zum programmgesteuerten Lesen und Bearbeiten von NONMEM-Steuerströmen.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — Automatisiert die Dokumentation der regulatorischen Softwarevalidierung (Pläne, Rückverfolgbarkeitsmatrizen, Testzusammenfassungen) für R-Pakete.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — CLI-Abhängigkeitsmanager zum Installieren und Kuratieren reproduzierbarer, isolierter R-Paketumgebungen.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — Nahtlose R-Schnittstelle zum Ausführen von NONMEM-Simulationen direkt aus vorhandenen Schätzungskontrollströmen ohne manuelle Bearbeitungen.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — Engineübergreifende Brücke zur Übersetzung von `nlmixr2`/`rxode2`-Modellen in NONMEM, Monolix, PKNCA und PopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — Analysiert und konvertiert NONMEM-Steuerströme und -Ausgaben in `rxode2`- oder `nlmixr2`-Modelle.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Importiert und übersetzt Monolix `.mlxtran` Modelle und Ergebnisse in `rxode2`/`nlmixr2` Objekte.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — Konstruiert programmgesteuert pharmakometrische Modelle aus R-Bausteinen und kompiliert sie in NONMEM-Kontrollströme.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Metapaket und Installationsprogramm zur Vereinheitlichung der Open-Source-Pharmakometrie-R-Pakete und Shiny-Apps von Certara.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Skriptfähige R-Schnittstelle im Tidyverse-Stil zum Ausführen der Phoenix NLME-Schätzungs-Engine.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Automatisiert die Erstellung von Monolix-Modellen, die Suche nach statistischen Kovariaten und die Konvergenzbewertung aus R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — Verwandelt RStudio in eine integrierte, skriptbasierte NONMEM-Modellentwicklungsumgebung mit Pipeline-Workflows.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — Fast Go CLI-Dienstprogramme zum Parsen von NONMEM `.lst`-Ausgabedateien und zum Verwalten von Laufübermittlungen.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — Plattformübergreifende PyQt6-Desktop-GUI (Pirana-Alternative) zum Durchsuchen, Vergleichen und Ausführen von NONMEM + PsN-Workflows.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — R-Dienstprogramme zum Senden, Überwachen und Verwalten von Slurm-HPC-Jobs direkt aus R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — Community-Docker-Dateien für reproduzierbare NONMEM- und PsN-Bereitstellungen mit mehreren Versionen.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — Plattformübergreifendes Docker-Setup und Wrapper-Skripte für die parallele Ausführung von NONMEM, PsN und MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — Leichter R-Wrapper zum direkten Aufrufen von NONMEM aus R-Skripten.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — VS-Code-Erweiterung für NONMEM-Steuerdateien mit Syntaxhervorhebung, Snippets und zweisprachigen CN/EN-Tooltips.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — VS-Code-Erweiterung, die Sprachintelligenz, Diagnose und Hover-Dokumente für NMTRAN/NONMEM bereitstellt.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — Spezielles Vim/Neovim-Syntaxhervorhebungs-Plugin zum Bearbeiten von NONMEM-Kontrollströmen.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — Minimalistischer Emacs-Hauptmodus, der Syntaxhervorhebung und Bearbeitungsunterstützung für NONMEM bietet.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — Installationsanleitung und Shell-Skripte in chinesischer Sprache für die PMx-Tools NONMEM, PsN, Pirana und R.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — Local-First-PopPK-Workbench (Pirana-Alternative) für NONMEM+PsN mit Modellherkunft, Diagnose und Berichterstellung.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — Französischsprachige NONMEM-Workbench für die Erstellung von Kontrollströmen, Laufverwaltung, Diagnosediagramme, VPCs und Berichterstellung.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — R-Paket der Universität des Saarlandes zum Starten von NONMEM und zum Abrufen von Laufergebnissen unter Windows und Linux.

---

<a name="section-2"></a>

## 2. Open-Source-Engines für NLME und ODE

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — Open-Source-R-Framework für Populations-PK/PD-NLME-Modellierung (FOCE-I, SAEM, nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — Hochgeschwindigkeits-C-kompilierter ODE-Löser und Simulator für klinische Studien mit Ereignistabellen im NONMEM-Stil.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — Kuratierte Bibliothek veröffentlichter klinischer PopPK/PD- und Biologika/TMDD-Modelle für `nlmixr2` und `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — Fügt Bootstrapping, schrittweise Kovariatenauswahl und vorkonditionierte Anpassungen zu `nlmixr2` hinzu.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — Prägnantes DSL zum Spezifizieren von Blockkovarianzmatrizen des unteren Dreiecks (IIV/IOV) in `nlmixr2` und `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — Schneller C++-kompilierter hierarchischer ODE-Simulator in R mit NONMEM-inspirierter Syntax für PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — Offizielles Begleit-Repository mit sofort einsatzbereiten `mrgsolve` ODE-Vorlagen, einschließlich TMDD- und PBPK-Modellen.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — Beschleunigt groß angelegte `mrgsolve`-Simulationen durch fragmentierte parallele Ausführung mit `parallel` oder `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — Speichert `mrgsolve` Simulationsausgaben in Apache Arrow-Datensätzen, um den Speicheraufwand im großen Maßstab zu reduzieren.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — Kompilierter C++-ODE und analytischer PK/PD-Simulator, maßgeschneidert für klinische Präzisionsdosierung.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — Durchgängiges R-Modellierungsframework zur Generierung von Simulationen, Schätzungen, Word-/PPT-Berichten und Shiny-Apps.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — Python-Bibliothek für Pharmakometrie und Automated Model Development (AMD)-Tool für NONMEM und `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — Offizieller R-Wrapper rund um Pharmpy für die automatisierte Modellentwicklung und Steuerungsstrommanipulation.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — Stan-Erweiterungsbibliothek, die pharmakometrische Kompartiment-/ODE-Löser und NMTRAN-Ereignisse für Bayesian PopPK/PD bereitstellt.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — Open-Source-R-Implementierung des SAEM-Algorithmus für die NLME-Populations-PK/PD-Modellierung.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Längsschnitt-PopPK/PD-Simulations- und Visualisierungspaket mit Schnittstelle zu Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Nichtparametrische und parametrische PopPK/PD-Modellierung und Bayesian-Dosierungs-Engine von Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — Leistungsstarke Rust-Bibliothek für PK/PD-Analyse/ODE/SDE-Simulation, NCA und Modell-DSLs.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — Core Rust-Rechen-Engine, die nichtparametrische PopPK-Schätzalgorithmen (NPAG, NPOD, NPSA) implementiert.
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — Open-Source-Rust-NLME-Engine, die FOCE/FOCEI, SAEM, Wichtigkeitsstichproben und ein `.ferx` DSL unterstützt.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — Natives Python-Framework für mechanistische ODE PK/PD, QSP und hierarchische Bayes'sche MIPD-Inferenz.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — Nichtlineare Regression für 1- und 2-Kompartiment IV/extravaskuläre PK mit AICc-Modellauswahl und Ausreißererkennung.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — Automatisiertes Python-PopPK-Framework mit Parameterinitialisierung, 1-/2-Kompartiment-Modellen, NCA und GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — Leichtes PK/PD-Toolkit nur für NumPy für NCA, 1-Kompartiment-IV/orale Anpassung und Emax-Modellierung.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Pip-installierbare Kompartiment-PK-Bibliothek (`dtp-pkmodel`) mit SciPy ODE-Lösung und vergleichender Darstellung.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — Erweitert die regelbasierte PySB-Modellierung mit Domänenmakros für 1-, 2- und 3-Kompartiment-PK/PD-Modelle.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — Mehrsprachige Plattform (Julia Core + Python API/CLI) für PK/PD-Simulation, NLME, NCA und BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — Open-Source-Julia-NLME-Framework, das mechanistische ODEs, Markov-Modelle, neuronale ODEs und VPCs kombiniert.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — Leichter, schneller Julia-Simulator für die Mehrkammer-PK unter Infusionen und Bolusdosierung.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — Open-Source-GUI-App MATLAB SimBiology für PK/PD-Simulation, Parameter-Scanning, Anpassung und NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — Simuliert analytisch lineare kompartimentelle PK-Profile und berechnet exakte $C_{\max}$, $T_{\max}$, AUC und $t_{1/2}$.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — Leichte chinesische Streamlit-Web-App für die interaktive Kompartiment-PK-Parameteranpassung aus Excel-Daten.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — Browserbasierte kompartimentelle PK-Modellierungs- und Visualisierungs-App, unterstützt von WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — Browserbasiertes wissenschaftliches WebGPU/Wasm-Studio mit integrierten PK-Kompartiment-, DDI- und TDM-Simulations-Plugins.

---

<a name="section-3"></a>

## 3. Datenaufbereitung, CDISC und Qualitätskontrolle

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — End-to-End-NONMEM-Datensatzvorbereitung, strukturelle Qualitätskontrolle (`NMcheckData`), Ausschlussverfolgung und Ausgabezusammenführung.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — Leichte wesentliche pharmakometrische Berechnungen (trapezförmige AUC, CV%) für explorative und Simulationszusammenfassungen.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — Datenassemblierungs-Toolkit zur Konsolidierung klinischer Studiendomänen in modellierungsbereite PMx-Datensätze.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — YAML-basierter PMx-Datensatz-Spezifikationsmanager für automatisierte Validierung, Kennzeichnung und `define.pdf`-Generierung.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — Berechnet schnell die Zeit nach der letzten Dosis (TAD) und die letzte Dosismenge über komplexe Dosierungsaufzeichnungen hinweg.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — Modulare Pharmaverse-Toolbox zum Erstellen von CDISC ADaM-Datensätzen, einschließlich `ADPC`, `ADPP` und `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — Praktische R-Utility-Suite für PMx-Datenbearbeitung, geschlossene PK-Mathematik und PsN-Ausgabeanalyse.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — Analysiert NONMEM-Listendateien in übersichtliche Parameter- und Diagnosetabellen, einschließlich OFV, Zustandsnummern und ETA-Schrumpfung.

---

<a name="section-4"></a>

## 4. Nichtkompartimentelle Analyse, Bioäquivalenz, IVIVC und Wirkstofffreisetzung

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — Umfassende R-Engine für dichtes und spärliches NCA mit Einheitenumrechnung, Imputation und CDISC-Unterstützung.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — Interaktive Pharmaverse Shiny-App für klinische NCA mit visueller $\lambda_z$-Auswahl und reproduzierbarem R-Skript-Export.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Industrietaugliches R NCA-Paket, abgestimmt auf Phoenix WinNonlin-Formeln und CDISC SDTM-Konventionen.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — PDF- und RTF-NCA-Berichtsgenerator im regulatorischen Stil, der auf `NonCompart` aufbaut.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — Interaktive Shiny-Weboberfläche ohne Code zum Ausführen nichtkompartimenteller PK-Analyse.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — Statistische Bioäquivalenzanalyse und Schätzung der Stichprobengröße über Crossover-Designs hinweg, die SAS PROC GLM/MIXED replizieren.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — Interaktive Shiny-Anwendung, die nichtkompartimentelle PK-Analyse mit Bioäquivalenzstatistiken integriert.
- [cran/bear](https://github.com/cran/bear) `(R)` — Durchschnittliche Bioäquivalenz (ABE) und vergleichende statistische Analyse der Bioverfügbarkeit für Crossover- und Paralleldesigns.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — Industriestandardisiertes R-Paket für Bioäquivalenzstärke- und Stichprobengrößenberechnungen (TOST, RSABE, ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — An die EMA angepasstes ABEL-Bioäquivalenz-Bewertungspaket für replizierte Crossover-Designs hochvariabler Arzneimittel.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — Pure-Python-Paket für die Verarbeitung pharmakokinetischer Daten und Crossover-/Parallel-Bioäquivalenzstatistiken.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — Leistungsstarke Julia NCA-Bibliothek, geeignet für die Arzneimittelentwicklung und die Nachbearbeitung von groß angelegten Versuchssimulationen.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — Julia-Paket zur Bewertung der regulatorischen Bioäquivalenz unter Verwendung gemischter Effekte und verallgemeinerter linearer Modelle.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — Pure-Python PK/PD-Analysebibliothek, die einheitenbewusstes NCA, NONMEM/ADNCA I/O, Kurvenanpassung, BE und DDI unterstützt.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — Mechanistischer PBPK-basierter IVIVC-Workflow, der die Partikelgrößenverteilung und Auflösungskinetik mit der oralen In-vivo-PK verknüpft.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — Führt lineares Level-A-IVIVC über numerische Dekonvolution und Faltung durch, die ungleiche Zeitgitter verarbeiten.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — Python IVIVS-Framework, das GI-Auflösung, kompartimentelle PK-ODEs und Monte-Carlo-Versuche kombiniert, um BE vorherzusagen.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — FDA/EMA-abgestimmter Auflösungsprofilvergleich mit Ähnlichkeitsfaktor ($f_2$) und Bootstrap $f_2$ 90 %-KIs.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — Nichtparametrische Ähnlichkeitstests für Auflösungsprofile, einschließlich $f_1$-, $f_2$-, Bootstrap-$f_2$-, MCR- und $T^2$-Tests.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — Chinesischsprachige statistische Referenzskripte für Bioäquivalenzstudien.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — Scipion-Plugin aus Spanien für Kompartimentanpassung, NCA, Bioäquivalenzkraft, Auflösungsähnlichkeit und IVIVC-Workflows.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — Simuliert Trennschärfe- und Stichprobengrößenverteilungen für zweistufige Bioäquivalenzdesigns mit Zwischenentscheidungen.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — Verwendet Simulation zur Bewertung der Betriebseigenschaften adaptiver zweistufiger Bioäquivalenzdesigns.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — Forschungspaket der Universität Lissabon zur Implementierung von f₂-Ähnlichkeitsmaßen für Cmax, AUC und Konzentrationsprofile in Pilotstudien zur Bioäquivalenz.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — Passt zu gemischten Modellen für die Bioäquivalenz im Replikatdesign, mit ausgearbeiteten Beispielen und einem Validierungsverzeichnis.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — IBM SPSS-Erweiterung, die PowerTOST-Leistungs-, Stichprobengrößen- und CV-aus-Konfidenzintervall-Berechnungen ermöglicht.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — Open Systems Pharmacology R-Paket für virtuelle Bioäquivalenzbewertungen mit PBPK-Modellen.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Radboudumc Shiny-Anwendung für NCA, Bioäquivalenztests, Studienplanung und Export reproduzierbarer Analysen.

---

<a name="section-5"></a>

## 5. Diagnostik, Visualisierung und automatisierte Berichte

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — Modernes `ggplot2`-basiertes Diagnose-Framework für NONMEM/NLME-Anpassungsgüte und VPC-Diagramme.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — Klassische NONMEM-Modellierungshilfe, die gitterbasierte GOF-Diagnosen, VPCs und Kovariaten-Screening-Plots bereitstellt.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — Brücken `nlmixr2` passen Objekte für die GOF-Diagnose in Standard-`xpose`-Datenbanken (`xpdb`) ein.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — Native `ggplot2`-basierte Routinen zur Diagnose und visuellen Vorhersageprüfung für `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Standardisierte ISoP-ausgerichtete GOF-Diagnosedarstellung und -Berichterstattung für Monolix, NONMEM und `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — Standardisierte, publikationsreife explorative und Anpassungsdiagnostikdiagramme für die Pharmakometrie.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — Schnelle `data.table`-gestützte VPC-Engine, die Binned/Binless (AQR/LOESS) VPCs, pcVPC und BLQ-Zensur unterstützt.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — Flexibles R-Paket für kontinuierliche, kategoriale und ereignisbezogene visuelle Vorhersageprüfungen auf allen Plattformen.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — Simulationsbasierter posteriorer prädiktiver Check (PPC) zur Bewertung von PopPK/PD-Modellen anhand von NCA-Expositionsmetriken.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — Automatisierte kovariate Waldparzellen mit Unsicherheit direkt aus NONMEM `.cov`-, PsN-Bootstrap- oder SIR-Ausgaben.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — Erzeugt anpassbare Walddiagramme mit Kovariateneffekten direkt aus Modellparametern und `mrgsolve` Simulationen.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — R-Paket und Shiny-App zur Erstellung standardisierter Walddiagramme mit Kovariateneffekt in PopPK/PD-Berichten (siehe auch [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Novartis-Explorationsgrafiken (`ggplot2`)-Helfer für reproduzierbare PK/PD- und Expositions-Reaktions-Diagramme.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — LaTeX-Zusammenfassungstabellengenerator für Veröffentlichungen und Einreichungen, maßgeschneidert für pharmakometrische Berichte.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — Analysiert NONMEM-Ausführungsverzeichnisse und YAML-Spezifikationen, um saubere, berichtsbereite Parameterschätzungstabellen zu generieren.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — Automatisiert das Speichern von Diagrammen und Tabellen mit eingebetteten Quellskriptpfaden und Zeitstempeln für die Rückverfolgbarkeit durch Vorschriften.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — Erweiterung der lokalen und grafischen Parametersensitivitätsanalyse für `mrgsolve` PK/PD- und QSP-Modelle.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — YAML-gesteuerter automatisierter Microsoft Word- und PowerPoint-Berichtsgenerator für `nlmixr2` Modellanpassungen.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — Modulare Shiny PMx-Workbench, die Datenverarbeitung, PKNCA, `rxode2`-Simulation und Word-/PPT-/Excel-Berichte kombiniert.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — Interaktive `mrgsolve`-basierte Shiny-Plattform für PopPK/PD-Simulation in Echtzeit und virtuelle Bevölkerungserkundung.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — Modellvisualisierungsplattform (Shiny) mit Live-`mrgsolve`-Bearbeitung, NCA, Sensitivitätsanalyse und NHANES-Demografie.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — Automatisierter pharmakometrischer Infografik-Generator in Veröffentlichungsqualität aus NONMEM IRT-Modellausgaben.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — CRAN-Quellenspiegel der von Inserm geleiteten Software für normalisierte Vorhersageverteilungsfehler und Diagnose nichtlinearer Mixed-Effects-Modelle.

---

<a name="section-6"></a>

## 6. Regulatorische klinische Pharmakologie, C-QTc, Dosisfindung, Expositions-Wirkungs-Beziehung und FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — Interaktive klinische Pharmakologie-Überprüfungs-App der US-amerikanischen FDA, die CDISC SDTM/ADaM-Daten für automatisierte PK-/Sicherheitsüberprüfungen aufnimmt.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Optimiert das Garnett-Whitepaper Concentration-QTc (C-QTc)-Modellierung: Vorverarbeitung, EDA, LME-Anpassung und Diagnose.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Reproduzierbares praktisches C-QTc-Analyse-Tutorial zur Implementierung der LME-Modellierung und ΔΔQTc-Vorhersagen im Whitepaper von Garnett.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — Offizielle US-amerikanische FDA CiPA in silico Herzsicherheitssuite für hERG-Kinetik, Bayesian Hill MCMC und Aktionspotentialsimulationen.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — Bayesianische logistische Regressionsmodelle (BLRM) mit EXNEX-Kreditaufnahme und EWOC für Einzel-/Kombinations-Phase-I-Eskalation.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — Objektorientiertes Framework für die modellbasierte Dosiseskalation der Phase I, einschließlich CRM-, BLRM- und Dual-Endpoint-Designs.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — Modulare Grammatik zum Spezifizieren, Verkettenstoppen von Regeln und Simulieren von BOIN-, mTPI-2-, CRM- und TITE-CRM-Dosisfindungsdesigns.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — Von der Aufsichtsbehörde genehmigte MCP-Mod-Methodik für Planung, optimales Design und Dosis-Wirkungs-Analyse in Phase-II-Studien.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Bayesian Optimal Interval (BOIN)-Design für Einzelwirkstoff- und Kombinationsstudien der Phase I im Rahmen des Projekts Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — Modellgestützte Phase-I/II-BOIN-ET-Designs optimieren gemeinsam Wirksamkeit und Toxizität, um die optimale biologische Dosis zu ermitteln.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — Sammlung bayesianischer klinischer Studiendesigns in RStan, einschließlich CRM, TITE-CRM und EffTox nahtloser Phase I/II.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — Ein- und zweiparameterige Bayesian Continual Reassessment Method (CRM)-Designs und Betriebscharakteristiksimulationen.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — Grundlegendes R-Paket für die Dosisfindung der Phase I über CRM und Time-to-Event CRM (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — Bayes'sche und Maximum-Likelihood-Emax-Dosis-Wirkungs-Modellierungswerkzeuge, die auf Dosisbereichsanalysen der Phase II zugeschnitten sind.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — Bayesianisches Expositions-Reaktions-Modellierungs-Toolkit über Stan für binäre/kontinuierliche Endpunkte und Entscheidungswalddiagramme.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — Methodische Simulationspipeline, die expositionsmetrische Verzerrungsverzerrungen in onkologischen E-R- und TTE-Analysen demonstriert.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — Kuratierte onkologische TGI- und E-R-Modellbibliothek mit Transpilation nach NONMEM, SBML, `rxode2` und Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — Python-Toolkit für die präklinische Anpassung der Xenotransplantat-Tumorwachstumskurve und TGI%/%T/C-Berechnung.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — Engine-agnostische CTS-Plattform (Clinical Trial Simulation), die sowohl `rxode2`- als auch `mrgsolve`-Backends unterstützt.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — Optimales experimentelles Design für NLME-Modelle unter Verwendung der Fisher Information Matrix (FIM) zur Optimierung der Probenahme und Dosierung.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — Optimales Populations-FIM-Designpaket, das Kovariaten, IOV und Fedorov-Wynn/PSO-Optimierung unterstützt.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — Die PHUSE Shiny-App fasst die Tox-Expositionsspannen bei wiederholter Gabe und die speziesübergreifende Übersetzung zur FIH-Dosisbegründung zusammen.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — Allometrische Skalierung und physiologisches Tier-zu-Mensch-PK-Parameter-Vorhersagetool für die frühe FIH-Projektion.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — Interaktive Shiny-App zur bioanalytischen Methodenvalidierung, die Selektivität, Linearität, Homoskedastizität und LOD/LOQ umfasst.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — Python-Web-App für regulierte bioanalytische Labore zur Auswertung mehrtägiger LC-MS-Kalibrierungskurven und Validierungsmetriken.

---

<a name="section-7"></a>

## 7. Modellgestützte Präzisionsdosierung (MIPD), TDM, antimikrobielle PTA und TCI

<a name="section-7-1"></a>

### 7.1 Allgemeine MIPD-Software und Validierung

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — Von Krankenhäusern validierte Open-Source-Bayesian-TDM/MIPD-Rechner-Engine mit CLI und REST-Server.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — Klinische Desktop-GUI zur Interpretation von Medikamentenkonzentrationen und zur Berechnung individueller Dosierungsanpassungen über Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Offenes XML-Repository für Populations-PK-Arzneimittelmodelle für von Tucuxi verwendete Arzneimittel mit engem therapeutischen Index.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — Python-Bindungen für `tucuxi-core`, die skriptgesteuerte PK-Vorhersagen und eine retrospektive Batch-TDM-Auswertung ermöglichen.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — `rxode2`-basiertes MIPD-Paket für die MAP-Bayes'sche Schätzung und Ziel-AUC/Taldosis-Optimierung.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — Leichte, schnelle MAP-Bayes'sche Schätzmaschine basierend auf `mrgsolve` PopPK-Modellen für klinisches TDM.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — Einsatzbereite R Shiny-Anwendungsvorlagen zum Erstellen von `mapbayr`-basierten Bayes'schen TDM-Rechnern.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — Modulare MAP-Bayesian-Parameterschätzungs-Engine, die direkt auf `PKPDsim`-Modellen arbeitet.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — Vollständig bayesianische MCMC-Inferenz über Stan/Torsten zur Quantifizierung der posterioren Unsicherheit bei individuellen Dosierungsvorhersagen.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — Standardisierte klinische Pharmakologiegleichungen für Nierenfunktion, Körpergewichtsdeskriptoren und grundlegende PK-Mathematik.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — Bewertet die Vorhersagegenauigkeit und Verzerrung von Populations-PK/PD-Modellen anhand historischer TDM-Datensätze unter Bayes'scher Prognose.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — Simuliert klinische PK/PD-Endpunkte und Zielerreichungsmetriken unter adaptiven MIPD-Studienprotokollen.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — Reproduzierbarer externer Bewertungsrahmen für das Benchmarking veröffentlichter PopPK/PD-Modelle an TDM-Kohorten lokaler Krankenhäuser.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — CC0-Begleitcode und Materialien für die veröffentlichte Evaluierung von `posologyr` zur modellbasierten Dosisindividualisierung.

<a name="section-7-2"></a>

### 7.2 PK/PD von Antiinfektiva, PTA/CFR und TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — Offline-Browser-PWA für Vancomycin-AUC-Dosierung mit Sawchuk-Zaske, 2-Kompartiment-Bayesian-MAP und klinischen Warnungen.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — Die koreanische Vancomycin-TDM-Shiny-App implementiert ein 2-Kompartiment-PopPK-Bayesian-Dosierungsmodell.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — Open-Source-App Shiny für Vancomycin-PopPK-Dosierungssimulation und TDM-Automatisierung.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — Im Krankenhaus eingesetztes Excel/VBA-Toolkit für die empirische Dosierung von Vancomycin und die trapezförmige AUC24/MIC auf gepaarten Ebenen.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — Shiny-basierter Bayesian-Dosierungssimulator-Monorepo mit Meropenem- und Piperacillin-Tazobactam-MIPD-Modulen.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — Interaktive klinische TDM/MIPD Shiny-Web-App (Universität Bern) zur personalisierten Flucloxacillin-Dosierung.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — Reproduzierbarer Monte-Carlo-PK/PD-Simulationsworkflow zur Bewertung der gemeinsamen PTA und CFR für Ceftazidim-Avibactam.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — Leichter browserbasierter pharmakokinetischer Dosierungsrechner für nicht-trapezförmige Aminoglykoside von einem ID-Apotheker.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — Pädagogischer Gentamicin-Dosierungsrechner, der klinische pharmakokinetische Dosierungsregeln und Sicherheitsprüfungen demonstriert.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — Open-Source-Repository für Rifampicin-PopPK-Modelle und interaktiver `mrgsolve` Shiny-Dosierungssimulator.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — Turnhallenkompatible Simulationsumgebungen zur Modellierung der Zielerreichung von Antibiotika-PK/PD und der Bakteriendynamik.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — Antibiotika-Simulator für Bildungskrankenhäuser mit Konzentrations-Zeit-Diagrammen und PK/PD-Indizes wie AUC/MIC und Zeit über MIC.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — Monte-Carlo-Studiencode zur Bewertung der Bayes'schen Vancomycin-AUC-Schätzung mit virtuellen Patienten und einer Referenzimplementierung des Goti-Modells.

<a name="section-7-3"></a>

### 7.3 Immunsuppressiva, enge therapeutische Breite und klinische Rechner

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — `mapbayr`-basierte Shiny-Anwendung zur modellbasierten Präzisionsdosierung von Busulfan bei pädiatrischen HSCT-Patienten.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — Bayesianische Prognose und adaptive Dosierungssimulation für die Infliximab-Erhaltungstherapie bei IBD (siehe auch [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — Schätzt Digoxin-Plasmakonzentrationen und den Status im therapeutischen Bereich anhand physiologischer Variablen und der Dosierungshistorie.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — Umfassende Berechnungssuite für Krankenhausapotheken, die Vancomycin-AUC, Aminoglykoside, Phenytoin, Heparin und NICU-TPN abdeckt.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — Kundenseitiger, gewichtsbasierter Dosierungsrechner für Kinder ohne Abhängigkeit (mg und ml) basierend auf den NZF-Richtlinien.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — Interaktiver CRRT-Trainingssimulator für die Intensivstation mit Echtzeitüberwachung der Filtrationsfraktion und integriertem Arzneimitteldosierungsrechner.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — Vollständige Web-App zur Unterstützung klinischer Entscheidungen, die renal angepasste Gewichtsdosierung und Rechner für die intravenöse Infusionsrate bündelt.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — Open-Source-Automatisches Screening-System für klinische Verschreibungen (PASS) mit abgestuften Warnungen und DDI-Prüfungen.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — Sammlung von ca. 24 browserbasierten klinischen Pharmazie-Tools für japanische Apotheker, einschließlich Nieren-Dosierungsrechnern.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — Automatisierte Berechnung von Psychopharmaka-Äquivalentdosen nach japanischen psychiatrischen Standards.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — Clientseitiges SPA für biexponentielle pharmakokinetische Berechnungen und Plotly-Kurvenvergleiche mit mehreren Behandlungsschemata.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — Zweisprachige Referenz zur ägyptischen Medizin mit pädiatrischen Dosierungs- und Arzneimittelwechselwirkungstools.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — Lehr-App für die Intensivpflege zum Vergleichen von Nierenfunktionsschätzungen und zum Erkunden von Nierendosisanpassungen für ausgewählte Medikamente.

<a name="section-7-4"></a>

### 7.4 TCI in der Anästhesie, Behandlung von Opioidüberdosierungen und Glukose-Insulin-PK/PD

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — Open-Source-Python-Bibliothek für TIVA/TCI PK/PD-Modellierung (Schnider, Marsh, Minto, Eleveld, Gepts) und LBM-Formeln.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — Offline-PWA zur Simulation von TCI/TIVA für Propofol und Remifentanil mit Dual-Drug-PD-Wechselwirkungsmodellierung.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — Multimedikamenten-Anästhesie-PK/PD-Simulator (BIS, MAP, Herzzeitvolumen), der als Benchmark für die Closed-Loop-/RL-Steuerung dient.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — Umfassender TIVA-Simulator für Patientenreaktionen, der 4 Medikamente, TCI-Pumpen, chirurgische Belastung und Flüssigkeitsdynamik modelliert.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — Implementiert TCI-Infusionsratenalgorithmen und Bayes'sche Aktualisierung mit geschlossenem Regelkreis für Propofol und Remifentanil PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — Python-Multikompartiment-PK-Simulator zur Berechnung der TCI-Pumpeninfusionsraten und Plasma-gegen-Wirkstelle-Kurven.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — Offline-browserbasierter 3-Kompartiment-Anästhesie-PK/PD- und TCI-Simulator mit Variabilitätsbändern und BIS-Vorhersage.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — Offline-PWA zur Simulation von Rocuronium-PK und neuromuskulärer Blockade (TOF) in 5 validierten klinischen Modellen.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — Effektort-TCI-Simulator für Remimazolam, der das PK-Modell von Masui (2022) mit CSV-Export implementiert.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Interaktiver Propofol-Wirkungsstellen-TCI-Simulator, der auf dem PK/PD-Framework von Eleveld (2018) basiert.
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — Interaktive FastAPI + Svelte IV-Infusions-Pharmakokinetik-Simulationsdemo („Dr. Dosis“) mit Pumpenvisualisierung.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — Mechanistisches PK/PD-Modell der US-amerikanischen FDA zur Simulation einer opioidinduzierten Atemdepression und Naloxon-Rettungstherapien.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — C#-Bibliothek und API analysieren Freitext-Verschreibungszeichen, um die maximalen täglichen Morphin-Milligramm-Äquivalente (MME) zu berechnen.
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — Python-Implementierung des von der FDA zugelassenen Glukose-Insulin-PK/PD-Simulators für UVA/Padova-Typ-1-Diabetes.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — Simuliert die Stoffwechseldynamik von menschlichem Glukose-Insulin und die Insulin-PK für Tests der künstlichen Bauchspeicheldrüse im geschlossenen Kreislauf.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — Identifizierung und Vorhersage personalisierter UVA/Padova-Glukose-Insulin-PK/PD-Parameter anhand von CGM- und Pumpenprotokollen.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — Lehrsimulator, der Propofol und Remifentanil PK/PD an ein Windkessel-Kreislaufmodell koppelt, um Blutdruck und BIS während der Narkoseeinleitung zu visualisieren.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — Remimazolam TCI-Forschungssimulator zur Umsetzung des Eleveld-Modells, einschließlich vorhergesagter BIS-, MOAA/S- und aktiver Metaboliteneffekte.

<a name="section-7-5"></a>

### 7.5 Mehrkompartiment-Tracking und dynamische Kalibrierung

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — Datenschutzorientierter PK-Tracker mit 4 Blutspiegel-Kalibrierungsschätzern (MAP, EKF, OU-Kalman) und MCP-Integration.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — Native Swift PK-Engine, die eine zweiphasige Depotkinetik mit drei Kammern und Absorptionsmodelle mit mehreren Routen implementiert.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — Web-PK-Tracker, der Flip-Flop-Kinetik, 3-Kompartiment-Kaskadenabsorption und Bayesian/EKF-Kalibrierung unterstützt.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — Mehrsprachiger lokaler Websimulator für Echtzeit-3-Kompartiment-Konzentrations-Zeit-Kurven und AUC-Visualisierung.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — Plattformübergreifendes Flutter-Offline-Toolkit mit Multikompartiment-Überlagerungs-PK-Kurvensimulation und Dosierungszeitleiste.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — Clientseitiger Browsersimulator für 3-Kompartiment-Östradiol-PK und Bayes'sche Inferenz unter beliebigen Dosierungsschemata.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — Windows-Desktop-Simulator für Konzentrations-Zeit-Profile unter verschiedenen Hormon- und Peptid-Dosierungsplänen und -Formulierungen.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — Erkundungsnotizbücher, die tragbare Signale und vereinfachte Glukokortikoid-PK kombinieren, um die Diskrepanz zwischen physiologischem Bedarf und Arzneimittelexposition abzuschätzen.

---

<a name="section-8"></a>

## 8. PBPK, IVIVE, Arzneimittelinteraktionen und besondere Populationen

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — Flaggschiff-Open-Source-Ganzkörper-PBPK-Modellierungsplattform mit Physiologie für Erwachsene, Kinder und spezielle Bevölkerungsgruppen.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — Multiskalen-Biosimulation und mechanistisches QSP/PBPK-Tool als Ergänzung zu PK-Sim für kundenspezifische Reaktionsnetzwerke.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — Grundlegende Kern-Rechenmaschine, Datenstrukturen und Simulationskernel, die in der gesamten OSP Suite gemeinsam genutzt werden.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — Programmatische R-Schnittstelle für kopflose PK-Sim/MoBi-Batch-Simulationen, Parameter-Sweeps und Berichterstellung.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — Programmatische MATLAB-Schnittstelle zur Batch-Simulation und Parameteridentifizierung von PK-Sim- und MoBi-Modellen.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — Automatisiert standardisierte Qualifizierungsabläufe, Diagnosen und behördliche Berichte für OSP PBPK/QSP-Modelle.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — Programmatische Parameterschätzung, Optimierung und Unsicherheitsanalyse für PK-Sim- und MoBi-Modelle.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — Objektorientiertes R-Visualisierungsframework (`tlf`) für standardisierte Tabellen, Auflistungen und Qualifikationszahlen.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — Gemeinsam genutztes Dienstprogrammpaket, das Validierungs-, Typprüfungs- und Hilfsroutinen für alle OSP R-Pakete bereitstellt.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — Von Experten begutachtete Bibliothek qualifizierter Open-Source-PBPK-Substanzmodelle und Bewertungsberichte.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — Zentralisiertes Repository zur automatischen Kompilierung plattformweiter PBPK-Qualifizierungsberichte (DDIs, Pädiatrie, Transporter).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — PBPK-Qualifizierungsplan und Datensätze auf regulatorischer Ebene zur Bewertung CYP3A4-vermittelter Arzneimittelwechselwirkungen.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — Formales OSP-Qualifizierungspaket zur Validierung der pädiatrischen Skalierung und der Ontogenese des CYP3A4-Enzyms vom Säugling bis zum Jugendlichen.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — Ganzkörper-PBPK-Modell und Bewertungsbericht für Vancomycin mit Schwerpunkt auf der GFR-vermittelten renalen Clearance.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — Validiertes Ganzkörper-PBPK-Modell von Voriconazol zur Erfassung des nichtlinearen Metabolismus und der CYP2C19/CYP3A4-Effekte.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — Ganzkörper-PBPK-Modellierung klinisch kritischer Arzneimittel-Gen-Wechselwirkungen zwischen Voriconazol und Tacrolimus.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — Ganzkörper-Schwangerschafts-PBPK-Framework unter Einbeziehung der Schwangerschaftsphysiologie und des Mutter-Fötal-Plazentatransfers.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — Laktations-PBPK-Bausteine ​​zur Simulation des Arzneimitteltransfers in die Muttermilch und der systemischen Exposition des Säuglings.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — Peer-reviewtes PBPK- und DDI/DDGI-Modell-Repository, verwaltet von der Universität des Saarlandes.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — Integriert die SAEM-NLME-Parameterschätzung mit Ganzkörper-PBPK/QSP-Modellen der OSP Suite.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Standardisiertes R-Workflow-Paket zur Verwaltung von OSP Suite PBPK/QSP-Projekten mit mehreren Szenarien über Excel-Vorlagen.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Offizielle Certara R-Skripte zur programmgesteuerten Steuerung des Simcyp-Simulators und zum Parsen von PBPK-Ausgaben.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — R-Workflow mit hohem Durchsatz (`SimRFlow`) zur Abfrage von ChEMBL/PubChem-Eigenschaften für Batch-Simcyp-PBPK-Läufe.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — Hochdurchsatz-Toxikokinetik-Paket (`httk`) für generische PBPK-Modellierung, Verteilungskoeffizienten und IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — Interaktive Shiny-Plattform (`PLETHEM`), die `httk` und `deSolve` für Hochdurchsatz-PBPK, IVIVE und umgekehrte Dosimetrie integriert.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — Implementiert und vergleicht Methoden des Gewebeverteilungskoeffizienten ($K_p$) (Rodgers & Rowland, Berezhkovskiy usw.) in `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — Workshop-Repository mit praktischen `mrgsolve`-Codevorlagen und Fallstudien für Ganzkörper-PBPK und QSP.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — Begleitcode für `mrgsolve` PBPK/QSP-Modellierung einschließlich transparenter Berechnungsskripte von Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Bayesianische hierarchische PBPK-Modellierungsworkflows unter Verwendung von Julia (Turing.jl), Stan/Torsten und R.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — Open-Source-Code-First-Ganzkörper-PBPK-Modell (PBPKedu), transparent geschrieben in `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — Auf `libRoadRunner` basierendes Python-Simulations- und Berichtsframework für reproduzierbare SBML-PBPK-Modelle.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — Ganzkörper-SBML-PBPK-Modell von Glimepirid, das explizit Nierenfunktionsstörung, Zirrhose und CYP2C9-Genetik modelliert.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — Gekoppeltes PBPK/PD-SBML-Modell von Dapagliflozin zur Bewertung der hepatorenalen Beeinträchtigung und der Glukoseausscheidung im Urin.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — Duales orales Python/R-PBPK-Modell zur Erfassung des hepatischen First-Pass-Metabolismus und der Proteinbindungsempfindlichkeit ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — Offizieller MathWorks-Workflow, der Python/RDKit-Deskriptoren mit MATLAB SimBiology für die mündliche Absorptionssimulation verbindet.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — MATLAB SimBiology/SBML-Ganzkörper-PBPK-Modell für PSMA-gerichtete Radiopharmazeutika.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — Akademisches R-basiertes physiologisches/PBPK-Modellierungstool zur Simulation von Stoffwechsel- und Transporter-DDIs.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — Korrelationsbewusste globale Sensitivitätsanalyse für PK-Sim- und MoBi-Modelle, einschließlich skalarer PK-Endpunkte und vollständiger Konzentrations-Zeit-Profile.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — Erstellt modulare Ganzkörper-PBPK/PD-Modelle in SBML durch die Kombination gemeinsamer Physiologie mit verbindungsspezifischen Komponenten.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — Oraler PBBM-Workflow, der Löslichkeitsbewertung, In-vitro-Auflösungsmodelle und PBPK-Simulation verbindet, mit einem Vericiguat-Beispiel.

---

<a name="section-9"></a>

## 9. Biologika, TMDD, ADC, CAR-T, Immunogenität und QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Code-First-Biologika/mAb-Ganzkörper-PBPK-Modelle mit FcRn-Recycling und Lymphgefäßen in Julia und R.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — Ganzkörper-PBPK-Modell für das Antikörper-Wirkstoff-Konjugat (ADC) BAY-794620 zur Erfassung der makromolekularen Disposition.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — Mechanistische Modellierung von Bindungskriterien, PK, Identifizierbarkeit und optimaler Kontrolle für bispezifische T-Zell-Engager (TCEs).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — Multiskaliges PBPK-Modell für die mRNA-kodierte BiTE-Krebstherapie, das Traffic, Translation und Antikörper-PK erfasst.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — SimBiology PBPK-Framework für die Abgabe von Lipid-Nanopartikeln (LNP) und mRNA-kodierte Antikörpertherapeutika.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — circRNA-Entdeckungsplattform für kleine Proben mit dem ersten 6-Kompartiment-mechanistischen circRNA-PK-Modell (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — Räumlich-zeitlicher 3D-gekoppelter PDE-Simulator zur Modellierung von CAR-T-Erschöpfung, Antigen-Flucht und Hypoxie bei soliden Tumoren.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — Pure-Python-ODE-Pipeline für CAR-T-Effektor-Target-Tötungskinetik, T-Zell-Erschöpfung und Reaktionsvorhersage.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — Leistungsstarke, agentenbasierte Plattform zur Modellierung des CAR-T-Handels, der Infiltration und der Abtötung von Tumororganoiden.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — Mechanistisches Tool der US-amerikanischen FDA zur Vorhersage der Ex-vivo-T-Zell-Proliferation und des MHC-II-Immunogenitäts-/ADA-Risikos für Biologika.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — Open-Source-Julia-Sammlung zur Rekonstruktion und Validierung veröffentlichter PK/PD-, QSP- und CAR-T-Zellkinetikmodelle.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — BMS MATLAB-Toolbox zur Standardisierung von SimBiology QSP-Workflows, globaler Sensitivitätsanalyse und VPop-Kalibrierung.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — Genentech SimBiology GUI-App ermöglicht reproduzierbare QSP-Modellkalibrierung, virtuelle Populationsgenerierung und Diagnose.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — Pfizer QSP virtuelles Populations-Framework mit Metropolis-Hastings-Stichprobenentnahme und longitudinaler onkologischer Wirksamkeitskalibrierung.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — Mechanistische Multiskalen-Immunonkologie-QSP-Plattform zur Modellierung von Tumor-Immun-Interaktionen und Checkpoint-Therapien.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — GPU-beschleunigte steife ODE-Solver-Bibliothek von NVIDIA BioNeMo für ultraschnelle, umfangreiche QSP-VPop-Simulationen.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — Symbolisches Reaktionsnetzwerk DSL, das mechanistische QSP-Modelle in leistungsstarke ODE/SDE/Sprunglöser kompiliert.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — Regelbasiertes Python-Framework für modulare biochemische Signal- und QSP-Modelle zur Generierung von Reaktionsnetzwerken und ODEs.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — Python-Systembiologie und QSP-Umgebung, die Antimony-Modelldefinitionen mit der libRoadRunner-SBML-Simulation kombinieren.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — Open-Source-Complex-Pathway-Simulator, der deterministische/stochastische Simulation und Parameterschätzung für SBML QSP unterstützt.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — Der Compiler von COSBI und der Universität Trient übersetzt wissenschaftliche MATLAB-Modelle in optimiertes C für wiederholte QSP-Simulationen.

---

<a name="section-10"></a>

## 10. KI, ML, SciML und RL in klinischer Pharmakologie und Pharmakometrie

<a name="section-10-1"></a>

### 10.1 LLM-Agenten, MCP, RAG und Wissensextraktion

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — Open-Source-Agentenplattform, die R-Pharmakometriefunktionen als REST-APIs und einen MCP-Server für LLMs verfügbar macht.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — Integriert Claude Code in Pharmakometrie-Workflows für KI-gesteuerte Populations-PK-Analyse und Skripterstellung.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — MCP-Server für RStudio IDE, der es LLM-Agenten ermöglicht, R-Pharmakometrie-Skripte auszuführen und Diagnosediagramme zu erfassen.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — Kuratierte Bibliothek von NONMEM PopPK/PD-Kontrollströmen, die gemeinsam mit LLMs als Codierungs-Benchmark entwickelt und debuggt wurden.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — Open-Source-LLM-Agentensuite (einschließlich Talk2BioModels) zum Abfragen und Simulieren systempharmakologischer Modelle.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — MCP-Server, der LLM-Agenten direkt mit openFDA-Arzneimitteletiketten, FAERS, Orange Book und Purple Book verbindet.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — Lokaler RAG-Assistent, der die technische Dokumentation und Bausteine ​​von PK-Sim und MoBi für die PBPK-Fehlerbehebung indiziert.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — Standard-Python-MCP-Server, der mehrere Kompartiment-PK-Algorithmen für die Protokollierung und Abfrage der KI-Wirkstoffdosis umschließt.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Das Claude-Code-Plugin unterstützt klinische Pharmakologen bei der Erstellung von Phase-1-Protokollen (FIH, SAD/MAD, DDI) und ICFs.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — LangGraph-Agenten-RAG-Laufzeit für evidenzbasierte DDI-, Pharmakogenomik- (PGx), ADR- und FDA-Label-Intelligence.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — Pipelines für die Wissensextraktion, LLM-Feinabstimmung und Benchmarking für die Vorhersage von Arzneimittelwechselwirkungen (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — Hybride RAG-App, die offizielle FDA-Arzneimitteletiketten analysiert und FAERS-Signale für Fragen und Antworten zur klinischen Sicherheit vergleicht.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — Autonomer LangGraph + ChromaDB-Agent-RAG-Querverweis auf FDA-Labels, PubMed und Richtlinien für DDI-Abfragen.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — Das RAG-erweiterte Multiagenten-LLM-System von Genentech fragt biomedizinische Wissensdatenbanken nach molekularen Eigenschaften ab.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — NLP/ML-Binärtextklassifikator, der biomedizinische Literatur automatisch nach In-vivo-PK-Parameterstudien durchsucht.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — Analysiert offizielle japanische PMDA-Paketeinfügungs-XML-Dateien, um PK-Parameter zu extrahieren und geschätzte Konzentrationskurven zu zeichnen.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — LLM-gestützte Text-Mining-Pipeline zur Standardisierung von PK-Daten aus mehreren Quellen (>1.000 Medikamente) mit Halbwertszeit-Vorhersagemodellen.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — Pharmakovigilanz-REST-API zur Verschreibungsprüfung und PK-Analyse von Arzneimittelwechselwirkungen.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — Multimodales biomedizinisches LLM- und Agenten-Framework mit integrierten ADMET-Vorhersage- und DDI-Analysetools.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — Wirkstoffdesign-Agent in natürlicher Sprache, der ADMET-AI für Clearance-, Absorptions-, Metabolismus- und Toxizitäts-Screening integriert.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — Normalisiert Arzneimittelnamen mit RxNorm und extrahiert Interaktionsnachweise aus FDA-Arzneimitteletiketten mit einem [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — Lehrprojekt der Universität Bari, das ChEBI-Ontologiemerkmale und Zufallswälder kombiniert, um den Schweregrad von Arzneimittelwechselwirkungen zu klassifizieren.

<a name="section-10-2"></a>

### 10.2 PINN, neuronale ODE, UDE und SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Wendet neuronale ODEs auf die klinische PK-Prognose für unbekannte Dosierungsschemata an, verglichen mit NLME und LSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — Neuronale ODE-Codebasis für die longitudinale PK-Konzentrations-Zeit-Vorhersage mit Patientenkovariaten.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — Interpretierbares neuronales ODE-Framework mit vorab trainierten Gewichten für verallgemeinerbare datengesteuerte PK-Kurvenvorhersage.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — End-to-End-Populations-PMx-Pipeline, die Transformatoren, neuronale ODEs und VAE-Zufallseffekte mit VPCs kombiniert.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — Deep-Compartment-Modelle, die kompartimentelle ODE-Beschränkungen mit neuronalen Netzen für kovariates Lernen kombinieren.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — Offizieller PAGE-Workshop zur Demonstration der Einbettung neuronaler ODEs und UDEs durch DeepPumas (DeepNLME) in PopPK/PD-Modelle.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — Das Fraunhofer SCAI-Repository vergleicht SciML mit mechanistischer PopPK und klassischer ML für die PK-Vorhersage in der Onkologie.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — Kompartimentmodellinformierte neuronale Netze (PINNs/fPINNs) erfassen anomale Diffusion und zeitlich variierende PK/PD.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — Offener, reproduzierbarer kompartimenteller Physics-Informed Neural Network (CMT-PINN)-Benchmark anhand öffentlicher In-vivo-PK-Daten.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — Beschleunigt die Kalibrierung der virtuellen QSP-Population durch die Kopplung von NLME-Inferenz mit ML-Ersatzmodellen.

<a name="section-10-3"></a>

### 10.3 RL und Deep Learning für Präzisionsdosierung und TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — Offline-Deep-RL (`smdbcq`), trainiert anhand von COMBINE-AF-Studiendaten, um die sequentielle Warfarin-Dosierung zu optimieren.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — Kontextueller mehrarmiger Bandit (Linear-UCB) RL für individuelle Warfarin-Dosierung mit klinischen und genotypischen Merkmalen.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — Skripte für maschinelles Lernen zur Vorhersage stabiler Warfarin-Erhaltungsdosen mithilfe pharmakogenetischer und klinischer Kovariaten.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — Integriert Populations-PBPK mit Verstärkungslernen, um die Benazepril-Dosierung in Kohorten mit eingeschränkter Nierenfunktion zu optimieren.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — Koppelt einen 3D-Tumor-PDE-Simulator mit Gymnasium/SB3 für eine physikgesteuerte Tiefen-RL der personalisierten Chemotherapie-Dosierung.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — Rekurrentes neuronales Netzwerk (PK-RNN-V), das longitudinale EHR-Dosierungs-/Laboraufzeichnungen für die Vancomycin-TDM-Prognose nutzt.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — Hybrider autoregressiver RNN + mechanistischer 2-Kompartiment-PK-Kopf (PKRNN-2CM) für interpretierbare Vancomycin-Prognose.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — ML-Pipeline mit SHAP-Erklärbarkeit, die anfängliche Vancomycin-Dosen vorhersagt, um die Ziel-AUC (400–600 mg·h/L) zu erreichen.
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — Durchgängige aufmerksamkeits-/zeitbewusste LSTM-Pipeline mit synthetischer Datenerweiterung für Tacrolimus-Talspiegelprognosen.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — Modulare GRU-Deep-Learning-Pipeline und Streamlit-App für Tacrolimus-Talspiegelvorhersage und Dosisanpassungen.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — Wiederkehrendes neuronales Netzwerk, das die Trajektorien der aktivierten partiellen Thromboplastinzeit (aPTT) während einer intravenösen Heparintherapie vorhersagt.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — Papierbegleitcode zum Vergleich von maschinellen Lernansätzen und einem Pmetrics-Nomogramm zur Schätzung einer anfänglichen Daptomycindosis.

<a name="section-10-4"></a>

### 10.4 Automatisierte Pharmakometrie, ML-Kovariaten und synthetische Daten

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — Automatisiert die Struktur- und Kovariatenauswahl von NONMEM/NLME PopPK/PD mithilfe von GA, RF, GBRT, Gaußschen Prozessen und PSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — Das CPT:PSP AutoML-Framework von Genentech optimiert die End-to-End-Modellierung und Interpretierbarkeit für die klinische Pharmakologie.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — Wendet SHAP-Werte auf ML-Modelle an, um optimale mathematische Funktionsformen von Patientenkovariaten in der PK-Modellierung abzuleiten.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — Verwendet die differenzierbare Auswahl neuronaler Stochastic-Gates-Merkmale, um das PopPK-Kovariaten-Screening zu automatisieren und zu beschleunigen.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — Neuronaler symbolischer Regressionsprototyp für die automatisierte Entdeckung pharmakometrischer Kovariatenstrukturen.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — Vergleicht ML mit herkömmlichem PMx/GWAS für die hochdimensionale SNP-Kovariatenimputation und -auswahl in PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — Evaluiert datenschutzerhaltende synthetische Patientendatengeneratoren (Avatar, VAE, CTGAN) für Kohorten der klinischen Pharmakologie.

<a name="section-10-5"></a>

### 10.5 Vorhersage menschlicher PK und ADME mit ML/DL

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — Novartis Deep-Learning-Framework zur Vorhersage vollständiger Plasmakonzentrations-Zeit-Profile und kompartimenteller PK aus SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — Zweistufige ML-Pipeline, die chemische Deskriptoren und vorhergesagte tierische PK kombiniert, um menschliche CL, Vdss, t1/2 und fu vorherzusagen.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — Schnelle Chemprop-basierte GNN-Plattform, die auf TDC-Benchmarks trainiert wurde und mehr als 40 ADMET- und PK-Liegenschaften im großen Maßstab vorhersagt.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — Multimodales Deep-Learning-Framework mit Substruktur-Kreuzaufmerksamkeit zur Vorhersage menschlicher oraler PK (CL/F, Vz/F, t1/2, AUC, F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — Kombiniert GNNs (Chemprop/D-MPNN) und Ensemble-ML mit PBPK-Workflows, um die PK menschlicher kleiner Moleküle vorherzusagen.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — Gradientenverstärkte Entscheidungsbäume zur Vorhersage menschlicher IV-PK-Parameter (CL, Vd, t1/2, MRT, fu) aus 1.352 Verbindungen.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — Bereichert molekulare Grundlagenmodelle durch sequentielles ADME PK-gesteuertes Multitasking-Lernen.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — Integriert minimale PBPK/TMDD mit baumbasierten ML-Klassifikatoren, um die frühe mAb-Zielpharmakologie und PK/PD-Machbarkeit zu bewerten.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — KI-gestützter PBPK-Modellierungsrahmen zur Vorhersage der Tumorabgabe von Nanopartikeln und der Gewebepharmakokinetik.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — Biogens industrieller Benchmark-Code und Datensätze für die prospektive Validierung von ML/DL an In-vitro-ADME-Endpunkten.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — Skalierbare Open-Science-ML-Architekturen und Pipelines für reproduzierbare ADMET- und DMPK-Endpunktvorhersage.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — Multitasking-GNN, das auf ChEMBL trainiert wurde und die Hemmung über fünf wichtige CYP450-Isoformen für das DDI-Haftungsscreening vorhersagt.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Integriert den humanen IV-PK-Datensatz von Lombardo mit QSP/PK-Modellierungspipelines für generatives Arzneimitteldesign.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — Forschungsnotizbücher der Shahid Beheshti University of Medical Sciences zur Schätzung der ungebundenen Plasmafraktion anhand molekularer Deskriptoren und Fingerabdrücke.

---

<a name="section-11"></a>

## 11. Offene klinische PK-Datensätze, Benchmarks und Verzeichnisse

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — FAIR offene Pharmakokinetik-Datenbank (PK-DB), die klinische PK-Kurven, Genotypen und Organbeeinträchtigungen über API kuratiert.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — Kuratierte digitalisierte klinische PK-Konzentrations-Zeit-Profile und DDI-Datensätze aus der Literatur für die PBPK-Qualifizierung.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — Standard-Benchmark- und Tutorial-PopPK/PD-Datensätze (1- und 2-Kompartiment-Bolus/Infusion) für `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — Kuratierte gebrauchsfertige pharmakokinetische und pharmakodynamische Datensätze für M&S-Benchmarking und Ausbildung.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — Reale und simulierte Einzel-/Mehrfachdosis-PK-Datensätze, strukturiert zur Validierung von NCA- und PK-Softwareimplementierungen.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — Standardisierte KI-fähige ADME/PK-Benchmark-Datensätze (CL, t1/2, Caco-2, PPB, CYP) mit Gerüstaufteilungen und Bestenlisten.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — Bereinigte, LLM-abgebaute ADMET- und PK-Benchmark-Suite für Liegenschaften, die Absorption, PPB, BBB, CYP und Räumung abdeckt.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — Vom ISoP verwaltetes Verzeichnis der Universitätsprogramme, Zeitschriften, Konferenzen, Tutorials und Lehrbücher der Pharmakometrie.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — Kuratierte Community-Liste mit AI/ML-Artikeln, Tools und Ressourcen für Pharmakometrie, PBPK und QSP.

---

<a name="section-12"></a>

## 12. Offene Lehrbücher und mehrsprachige Workshops

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — Offizielles offenes PumasAI-Tutorial zur klinischen PK-Vorbereitung, FDA/EMA-ausgerichtetem NCA und kontinuierlichen Daten-Workflows in Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — Koreanisches Open-Source-Lehrbuch, das praktische NCA- und Bioäquivalenzbewertung in R lehrt.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — Bildungscode, der NLME-Schätzalgorithmen (FO/FOCE/FOCE-I) demonstriert, die R und NONMEM verbinden.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — Begleitendes Repository für Pharmakokinetik mit R mit reproduzierbaren Skripten und einer Vancomycin TDM Shiny-App.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — Begleit-Repository für Pharmakometrie mit NONMEM und R mit verifizierten NONMEM-Kontrollströmen und R-Code.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — PIPET-Pharmakometrie-Workshop für Einsteiger zu den Themen NONMEM-Codierung, Datensatzvorbereitung, Kovariaten und PK-PD-Verknüpfung.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — Offenes Lehrbuch, das ADME, Clearance, Verteilung, NCA und kompartimentelle PK für die Arzneimittelentwicklung erklärt.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — Webbasierte Zusammenstellung der regulatorischen Richtlinien und Validierungspraktiken des Korea MFDS Population Pharmacokinetics.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Capstone-Projekte demonstrieren, wie man mechanistische QSP-ODE-Modelle in interaktive R Shiny-Dashboards umwandelt.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — Interaktiver Jupyter-Notebook-Kurs auf Universitätsniveau über Kompartiment-PK, PBPK und Dosierungsoptimierung.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — Strukturierte R-Tutorials zur Datenanalyse in der klinischen Pharmazie und Pharmakometrie der Universität des Saarlandes.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — Französischsprachige pädagogische Web-App zum Erlernen und Berechnen grundlegender pharmakokinetischer Konzepte.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — Portugiesisches OER-Lehrbuch zu pharmazeutischer Mathematik, Verdünnung, Bioäquivalenz und rechnergestützter Pharmakokinetik.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — ENSAI-Kursarbeit mit französischen Materialien und ausgearbeiteten Beispielen der nichtlinearen PK/PD-Modellierung mit gemischten Effekten.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Spanischsprachiges Differentialgleichungs-Arbeitsbuch mit einer ausgearbeiteten pharmakokinetischen Dosierungsübung in Julia.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — Interaktiver Lehrsimulator mit einem Fach, der die orale und intravenöse Bolusdosierung, wiederholte Dosen und interindividuelle Variabilität vergleicht.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — Shiny-Lernanwendung der Universität des Saarlandes für einfache pharmakokinetische Simulationen.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — Japanischer `nlmixr2`- und `rxode2`-Workshop zu Kompartimentauswahl, Kovariaten und Diagnostik mit simulierten PK-Daten zu monoklonalen Antikörpern.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — Zweisprachiger, pädagogischer Shiny-Simulator für lineare Ein-Fach-PK.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Zweisprachiger CT-Kontrast-Lehrsimulator unter Verwendung des Bae-Ganzkörper-Kompartimentmodells zur Darstellung von Gefäß- und Organverstärkungskurven.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — Russischsprachiger Forschungs- und Lehrsimulator mit einer PK-Komponente zur Aufnahme-, Ausscheidungs- und Konzentrationsverfolgung.

---

## Haftungsausschluss

Dieses Verzeichnis ist eine persönliche und unabhängige Auswahl öffentlich zugänglicher Open-Source-Repositorien auf GitHub und dient der Information und Lehre. Die Ansichten und die Auswahl geben allein die Auffassung des Autors wieder und stehen nicht für seinen Arbeitgeber oder andere verbundene Einrichtungen. Die Aufnahme eines Repositoriums stellt weder eine Billigung, Validierung oder Empfehlung von Software, Anbietern oder klinischen Dosierungsmethoden noch eine medizinische oder regulatorische Beratung dar. Vor der Nutzung sind Lizenz, Validierungsstatus und Einhaltung regulatorischer Anforderungen zu prüfen.
