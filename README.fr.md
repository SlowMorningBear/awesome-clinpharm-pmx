# Sélection de ressources en pharmacocinétique clinique et en pharmacométrie (ClinPharm et PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | **Français** | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Deutsch](README.de.md) | [Русский](README.ru.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [فارسی](README.fa.md)

> Répertoire multilingue de **370 dépôts GitHub open source** consacré à la pharmacocinétique clinique, à la pharmacométrie et à leurs applications en intelligence artificielle. Il réunit des outils, du code de recherche, des jeux de données et des supports pédagogiques.

Les descriptions des projets ont été traduites automatiquement.

---

## Sommaire

- [1. Flux de travail, éditeurs et orchestration](#section-1)
- [2. Moteurs NLME et d’EDO open source](#section-2)
- [3. Préparation des données, CDISC et contrôle qualité](#section-3)
- [4. Analyse non compartimentale, bioéquivalence, IVIVC et dissolution](#section-4)
- [5. Diagnostics, visualisation et rapports automatisés](#section-5)
- [6. Pharmacologie clinique réglementaire, C-QTc, recherche de dose, exposition-réponse et FIH](#section-6)
- [7. Dosage de précision (MIPD), suivi thérapeutique (TDM), PTA des antimicrobiens et TCI](#section-7)
  - [7.1 Moteurs MIPD généralistes et validation](#section-7-1)
  - [7.2 PK/PD des antimicrobiens, PTA/CFR et TDM](#section-7-2)
  - [7.3 Immunosuppresseurs, marge thérapeutique étroite et calculateurs hospitaliers](#section-7-3)
  - [7.4 Anesthésie TCI, traitement des surdoses d’opioïdes et PK/PD glucose-insuline](#section-7-4)
  - [7.5 Suivi multicompartimental et calibration dynamique](#section-7-5)
- [8. PBPK, IVIVE, interactions médicamenteuses et populations particulières](#section-8)
- [9. Biomédicaments, TMDD, ADC, CAR-T, immunogénicité et QSP](#section-9)
- [10. IA, ML, SciML et RL en pharmacologie clinique et pharmacométrie](#section-10)
  - [10.1 Agents LLM, MCP, RAG et extraction de connaissances](#section-10-1)
  - [10.2 PINN, EDO neuronales, UDE et SciML](#section-10-2)
  - [10.3 RL et apprentissage profond pour le dosage de précision et le TDM](#section-10-3)
  - [10.4 Pharmacométrie automatisée, covariables par ML et données synthétiques](#section-10-4)
  - [10.5 Prédiction de la PK humaine et de l’ADME par ML/DL](#section-10-5)
- [11. Données ouvertes de PK clinique, bancs d’essai et répertoires](#section-11)
- [12. Manuels ouverts et ateliers multilingues](#section-12)

---

<a name="section-1"></a>

## 1. Flux de travail, éditeurs et orchestration

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — Boîte à outils Core CLI automatisant les workflows NONMEM (bootstrapping, SCM, VPC, SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — Moteur d'exécution CLI multiplateforme et indépendant du planificateur pour les exécutions NONMEM (locales, Slurm, SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — Package R pour la gestion des exécutions NONMEM, le suivi de l'ascendance des modèles et les journaux d'exécution reproductibles.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — Étend `bbr` pour gérer, exécuter et résumer les modèles pharmacométriques bayésiens à l'aide de Stan et NONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — Analyseur et sérialiseur R de bas niveau pour la lecture et l'édition par programmation des flux de contrôle NONMEM.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — Automatise la documentation réglementaire de validation des logiciels (plans, matrices de traçabilité, résumés de tests) pour les packages R.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — Gestionnaire de dépendances CLI pour l'installation et la gestion d'environnements de packages R reproductibles et isolés.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — Interface R transparente pour exécuter des simulations NONMEM directement à partir des flux de contrôle d'estimation existants sans modifications manuelles.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — Pont multimoteur traduisant les modèles `nlmixr2`/`rxode2` en NONMEM, Monolix, PKNCA et PopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — Analyse et convertit les flux et sorties de contrôle NONMEM en modèles `rxode2` ou `nlmixr2`.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Importe et traduit les modèles et résultats Monolix `.mlxtran` en objets `rxode2`/`nlmixr2`.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — Construit par programme des modèles pharmacométriques à partir des éléments de base R et les compile dans des flux de contrôle NONMEM.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Méta-package et installateur unifiant les packages R pharmacométriques open source de Certara et les applications Shiny.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Interface R scriptable de style Tidyverse pour exécuter le moteur d'estimation Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Automatise la création de modèles Monolix, la recherche de covariables statistiques et l'évaluation de la convergence à partir de R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — Transforme RStudio en un environnement de développement de modèles NONMEM intégré, basé sur des scripts, avec des flux de travail redirigés.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — Utilitaires Fast Go CLI pour analyser les fichiers de sortie NONMEM `.lst` et gérer les soumissions d'exécution.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — Interface graphique de bureau PyQt6 multiplateforme (alternative Pirana) pour parcourir, comparer et exécuter des flux de travail NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — Utilitaires R pour soumettre, surveiller et gérer les tâches Slurm HPC directement depuis R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — Fichiers Docker communautaires pour les déploiements NONMEM et PsN multiversions reproductibles.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — Configuration Docker multiplateforme et scripts wrapper pour l'exécution parallèle NONMEM, PsN et MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — Wrapper R léger pour appeler NONMEM directement à partir de scripts R.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — Extension VS Code pour les fichiers de contrôle NONMEM avec coloration syntaxique, extraits de code et info-bulles bilingues CN/EN.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — Extension VS Code fournissant des informations linguistiques, des diagnostics et des documents de survol pour NMTRAN/NONMEM.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — Plugin de coloration syntaxique Vim/Neovim dédié pour l'édition des flux de contrôle NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — Mode majeur minimaliste d'Emacs fournissant la coloration syntaxique et la prise en charge de l'édition pour NONMEM.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — Guide d'installation en chinois et scripts shell pour les outils NONMEM, PsN, Pirana et R PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — Premier atelier PopPK local (alternative Pirana) pour NONMEM+PsN avec lignée de modèles, diagnostics et rapports.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — Établi NONMEM en français pour la création de flux de contrôle, la gestion des exécutions, les tracés de diagnostic, les VPC et les rapports.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — Package R de l'Université de la Sarre pour lancer NONMEM et récupérer les résultats d'exécution sous Windows et Linux.

---

<a name="section-2"></a>

## 2. Moteurs NLME et d’EDO open source

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — Framework R open source pour la modélisation PK/PD NLME de population (FOCE-I, SAEM, nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — Solveur ODE et simulateur d'essais cliniques à grande vitesse compilé en C avec tables d'événements de style NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — Bibliothèque organisée de modèles cliniques publiés PopPK/PD et biologiques/TMDD pour `nlmixr2` et `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — Ajoute le bootstrap, la sélection de covariables étape par étape et les ajustements préconditionnés à `nlmixr2`.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — DSL concis pour spécifier les matrices de covariance de blocs triangulaires inférieurs (IIV/IOV) dans `nlmixr2` et `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — Simulateur ODE hiérarchique rapide compilé en C++ dans R avec une syntaxe inspirée de NONMEM pour PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — Dépôt compagnon officiel de modèles `mrgsolve` ODE prêts à l'emploi, y compris les modèles TMDD et PBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — Accélère les simulations `mrgsolve` à grande échelle via une exécution parallèle fragmentée avec `parallel` ou `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — Stocke `mrgsolve` les sorties de simulation dans les ensembles de données Apache Arrow pour réduire la surcharge de mémoire à grande échelle.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — ODE C++ compilé et simulateur analytique PK/PD adapté au dosage de précision clinique.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — Cadre de modélisation R de bout en bout générant des simulations, des estimations, des rapports Word/PPT et des applications Shiny.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — Bibliothèque pharmacométrique Python et outil de développement automatisé de modèles (AMD) dans NONMEM et `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — Wrapper R officiel autour de Pharmpy pour le développement automatisé de modèles et la manipulation de flux de contrôle.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — Bibliothèque d'extensions Stan fournissant des solveurs pharmacométriques compartimentés/ODE et des événements NMTRAN pour Bayesian PopPK/PD.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — Implémentation R open source de l'algorithme SAEM pour la modélisation PK/PD de la population NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Package de simulation et de visualisation PopPK/PD longitudinale interfacé avec Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Modélisation PopPK/PD non paramétrique et paramétrique et moteur de dosage bayésien alimenté par Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — Bibliothèque Rust hautes performances pour la simulation PK/PD analytique/ODE/SDE, NCA et modèles DSL.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — Moteur de calcul Core Rust implémentant des algorithmes d'estimation PopPK non paramétriques (NPAG, NPOD, NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — Moteur Rust NLME open source prenant en charge FOCE/FOCEI, SAEM, l'échantillonnage par importance et un DSL `.ferx`.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — Framework Python natif pour l'inférence mécaniste ODE PK/PD, QSP et hiérarchique bayésienne MIPD.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — Régression non linéaire pour la pharmacocinétique IV/extravasculaire à 1 et 2 compartiments avec sélection de modèle AICc et détection des valeurs aberrantes.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — Framework Python PopPK automatisé avec initialisation des paramètres, modèles à 1/2 compartiments, NCA et GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — Boîte à outils PK/PD légère NumPy uniquement pour NCA, raccord IV/oral à 1 compartiment et modélisation Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Bibliothèque PK compartimentée installable par Pip (`dtp-pkmodel`) avec résolution SciPy ODE et traçage comparatif.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — Étend la modélisation basée sur des règles PySB avec des macros de domaine pour les modèles PK/PD à 1, 2 et 3 compartiments.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — Plateforme multilingue (Julia core + Python API/CLI) pour la simulation PK/PD, NLME, NCA et BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — Framework Julia NLME open source combinant des ODE mécanistes, des modèles de Markov, des ODE neuronales et des VPC.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — Simulateur Julia léger et rapide pour la pharmacocinétique multi-compartiments sous perfusions et dosage en bolus.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — Application GUI MATLAB SimBiology open source pour la simulation PK/PD, l'analyse des paramètres, l'ajustement et la NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — Simule analytiquement les profils PK compartimentaux linéaires et calcule exactement $C_{\max}$, $T_{\max}$, AUC et $t_{1/2}$.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — Application Web chinoise légère Streamlit pour l'ajustement interactif des paramètres PK compartimentés à partir de données Excel.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — Application de modélisation et de visualisation PK compartimentée basée sur un navigateur et optimisée par WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — Studio scientifique WebGPU/Wasm basé sur un navigateur avec plugins de simulation PK compartimentés, DDI et TDM intégrés.

---

<a name="section-3"></a>

## 3. Préparation des données, CDISC et contrôle qualité

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — Préparation de bout en bout des ensembles de données NONMEM, contrôle qualité structurel (`NMcheckData`), suivi des exclusions et fusion des sorties.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — Calculs pharmacométriques essentiels légers (AUC trapézoïdale, CV%) pour les résumés exploratoires et de simulation.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — Boîte à outils d'assemblage de données pour consolider les domaines d'essais cliniques dans des ensembles de données PMx prêts à être modélisés.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — Gestionnaire de spécifications d'ensembles de données PMx basé sur YAML pour la validation, l'étiquetage et la génération `define.pdf` automatisés.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — Calcule rapidement le temps écoulé depuis la dernière dose (TAD) et la dose la plus récente dans des enregistrements de dosage complexes.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — Boîte à outils modulaire pharmaverse pour créer des ensembles de données CDISC ADaM, notamment `ADPC`, `ADPP` et `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — Suite d'utilitaires R pratiques pour la manipulation des données PMx, les mathématiques PK de forme fermée et l'analyse des sorties PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — Analyse les fichiers de liste NONMEM en tableaux de paramètres et de diagnostic bien rangés, y compris OFV, les numéros de condition et le retrait ETA.

---

<a name="section-4"></a>

## 4. Analyse non compartimentale, bioéquivalence, IVIVC et dissolution

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — Moteur R complet pour NCA dense et clairsemée avec conversion d'unités, imputation et prise en charge CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — Application interactive pharmaverse Shiny pour NCA clinique avec sélection visuelle $\lambda_z$ et exportation de script R reproductible.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Package R NCA de qualité industrielle aligné sur les formules Phoenix WinNonlin et les conventions CDISC SDTM.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — Générateur de rapports PDF et RTF NCA de style réglementaire construit sur `NonCompart`.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — Interface Web Shiny interactive sans code pour exécuter une analyse PK non compartimentée.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — Analyse statistique de bioéquivalence et estimation de la taille de l'échantillon dans des conceptions croisées répliquant SAS PROC GLM/MIXED.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — Application Shiny interactive intégrant l'analyse non compartimentale PK avec des statistiques de bioéquivalence.
- [cran/bear](https://github.com/cran/bear) `(R)` — Analyse statistique de bioéquivalence moyenne (ABE) et de biodisponibilité comparative pour les conceptions croisées et parallèles.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — Package R standard de l’industrie pour les calculs de puissance de bioéquivalence et de taille d’échantillon (TOST, RSABE, ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — Package d'évaluation de bioéquivalence ABEL aligné sur l'EMA pour les conceptions croisées répliquées de médicaments très variables.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — Package Pure-Python pour le traitement des données pharmacocinétiques et les statistiques de bioéquivalence croisée/parallèle.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — Bibliothèque Julia NCA hautes performances adaptée au développement de médicaments et au post-traitement de simulation d'essais à grande échelle.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — Package Julia pour l'évaluation de la bioéquivalence réglementaire à l'aide de modèles linéaires à effets mixtes et généralisés.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — Bibliothèque d'analyse Pure-Python PK/PD prenant en charge les E/S NCA, NONMEM/ADNCA, l'ajustement de courbe, BE et DDI prenant en charge les unités.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — Flux de travail IVIVC mécaniste basé sur la PBPK reliant la distribution granulométrique et la cinétique de dissolution à la pharmacocinétique orale in vivo.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — Effectue un IVIVC de niveau linéaire A via une déconvolution numérique et une convolution gérant des grilles de temps inégales.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — Cadre Python IVIVS combinant la dissolution gastro-intestinale, les ODE PK compartimentées et les essais de Monte Carlo pour prédire l'EB.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — Comparaison des profils de dissolution alignés sur la FDA/EMA à l'aide du facteur de similarité ($f_2$) et du bootstrap $f_2$ IC à 90 %.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — Tests de similarité de profil de dissolution non paramétriques comprenant les tests $f_1$, $f_2$, bootstrap $f_2$, MCR et $T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — Scripts de référence statistique en chinois pour les études de bioéquivalence.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — Plugin Scipion d'Espagne pour l'ajustement compartimental, la NCA, le pouvoir de bioéquivalence, la similarité de dissolution et les flux de travail IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — Simule les distributions de puissance et de taille d'échantillon pour les conceptions de bioéquivalence en deux étapes avec des décisions intermédiaires.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — Utilise la simulation pour évaluer les caractéristiques de fonctionnement des conceptions adaptatives de bioéquivalence en deux étapes.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — Programme de recherche de l'Université de Lisbonne mettant en œuvre des mesures de similarité f₂ pour les profils de Cmax, d'AUC et de concentration dans des études pilotes de bioéquivalence.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — S'adapte aux modèles mixtes pour la bioéquivalence de conceptions répétées, avec des exemples concrets et un répertoire de validation.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — Extension IBM SPSS exposant les calculs de puissance PowerTOST, de taille d'échantillon et de CV à partir de l'intervalle de confiance.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — Package R de pharmacologie des systèmes ouverts pour les évaluations virtuelles de bioéquivalence avec des modèles PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Application Radboudumc Shiny pour NCA, tests de bioéquivalence, planification d'études et exportation d'analyses reproductibles.

---

<a name="section-5"></a>

## 5. Diagnostics, visualisation et rapports automatisés

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — Cadre de diagnostic moderne basé sur `ggplot2` pour l'adéquation de l'ajustement NONMEM/NLME et les tracés VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — Aide classique à la création de modèles NONMEM fournissant des diagnostics GOF basés sur un réseau, des VPC et des tracés de criblage de covariables.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — Les ponts `nlmixr2` placent les objets dans des bases de données standard `xpose` (`xpdb`) pour les diagnostics GOF.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — Routines natives de traçage de contrôles de diagnostic et de contrôle prédictif visuel basées sur `ggplot2` pour `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Traçage et reporting de diagnostic GOF standardisés et alignés sur l'ISOP sur Monolix, NONMEM et `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — Graphiques de diagnostic exploratoires et d'adéquation d'ajustement standardisés et prêts à être publiés pour la pharmacométrie.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — Moteur VPC rapide soutenu par `data.table` prenant en charge les VPC avec/sans bin (AQR/LOESS), pcVPC et la censure BLQ.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — Package R flexible pour des contrôles visuels prédictifs continus, catégoriques et ponctuels sur toutes les plateformes.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — Contrôle prédictif postérieur (PPC) basé sur la simulation évaluant les modèles PopPK/PD via des mesures d'exposition NCA.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — Graphiques forestiers covariables automatisés avec incertitude directement à partir des sorties NONMEM `.cov`, PsN bootstrap ou SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — Génère des tracés forestiers à effet covariable personnalisables directement à partir des paramètres du modèle et des simulations `mrgsolve`.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — Package R et application Shiny pour produire des parcelles forestières standardisées à effet de covariable dans les rapports PopPK/PD (voir aussi [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Aides graphiques exploratoires Novartis (`ggplot2`) pour un tracé PK/PD et exposition-réponse reproductible.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — Générateur de tableaux récapitulatifs LaTeX de qualité publication et soumission, adapté aux rapports pharmacométriques.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — Analyse les répertoires d'exécution NONMEM et les spécifications YAML pour générer des tableaux d'estimation de paramètres propres et prêts pour le rapport.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — Automatise l'enregistrement des tracés et des tableaux avec des chemins de script source et des horodatages intégrés pour la traçabilité réglementaire.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — Extension de l'analyse de sensibilité des paramètres locaux et graphiques pour les modèles `mrgsolve` PK/PD et QSP.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — Générateur de rapports Microsoft Word et PowerPoint automatisé piloté par YAML pour les ajustements de modèles `nlmixr2`.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — Établi modulaire Shiny PMx combinant la gestion des données, PKNCA, la simulation `rxode2` et les rapports Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — Plateforme Shiny interactive alimentée par `mrgsolve` pour la simulation PopPK/PD en temps réel et l'exploration de la population virtuelle.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — Plateforme de visualisation de modèles (Shiny) avec édition `mrgsolve` en direct, NCA, analyse de sensibilité et données démographiques NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — Générateur d'infographies pharmacométriques automatisé de qualité publication à partir des sorties du modèle NONMEM IRT.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — Miroir source CRAN du logiciel Inserm pour les erreurs de distribution de prédiction normalisées et le diagnostic des modèles non linéaires à effets mixtes.

---

<a name="section-6"></a>

## 6. Pharmacologie clinique réglementaire, C-QTc, recherche de dose, exposition-réponse et FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — Application interactive d'examen de pharmacologie clinique de la FDA américaine ingérant les données CDISC SDTM/ADaM pour des examens automatisés de pharmacocinétique/de sécurité.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Rationalise la modélisation du livre blanc Garnett Concentration-QTc (C-QTc) : prétraitement, EDA, ajustement LME et diagnostics.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Tutoriel pratique reproductible d'analyse C-QTc implémentant la modélisation LME du livre blanc Garnett et les prédictions ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — Suite officielle de sécurité cardiaque CiPA in silico de la FDA américaine pour la cinétique hERG, le Bayesian Hill MCMC et les simulations de potentiel d'action.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — Modèles de régression logistique bayésienne (BLRM) avec emprunt EXNEX et EWOC pour une escalade simple/combinée de phase I.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — Cadre orienté objet pour l'augmentation de dose de phase I basée sur un modèle, y compris les conceptions CRM, BLRM et à double point de terminaison.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — Grammaire modulaire pour spécifier, enchaîner les règles d'arrêt et simuler les conceptions de recherche de dose BOIN, mTPI-2, CRM et TITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — Méthodologie MCP-Mod approuvée par la réglementation pour la planification, la conception optimale et l'analyse dose-réponse dans les essais de phase II.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Conception d'intervalle bayésien optimal (BOIN) pour les essais de phase I avec un seul agent et une combinaison dans le cadre du projet Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — Les conceptions BOIN-ET de phase I/II assistées par modèle optimisent conjointement l'efficacité et la toxicité pour identifier la dose biologique optimale.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — Collection de modèles d'essais cliniques bayésiens dans RStan, notamment CRM, TITE-CRM et EffTox de phase I/II transparente.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — Conceptions de la méthode de réévaluation continue bayésienne (CRM) à un et deux paramètres et simulations des caractéristiques de fonctionnement.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — Package R fondamental pour la recherche de dose de phase I via CRM et Time-to-Event CRM (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — Outils de modélisation dose-réponse Emax bayésiens et à vraisemblance maximale adaptés aux analyses de détermination de dose de phase II.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — Boîte à outils de modélisation bayésienne exposition-réponse sur Stan pour les paramètres binaires/continus et les parcelles de forêt de décision.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — Pipeline de simulation méthodologique démontrant les biais confondants des mesures d'exposition dans les analyses E-R et TTE en oncologie.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — Bibliothèque de modèles TGI et E-R d'oncologie organisée avec transpilation vers NONMEM, SBML, `rxode2` et Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — Boîte à outils Python pour l'ajustement préclinique de la courbe de croissance tumorale de xénogreffe et le calcul TGI% / %T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — Plateforme de simulation d'essais cliniques (CTS) indépendante du moteur prenant en charge les backends `rxode2` et `mrgsolve`.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — Conception expérimentale optimale pour les modèles NLME utilisant la Fisher Information Matrix (FIM) pour optimiser l’échantillonnage et le dosage.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — Package de conception optimale FIM de population prenant en charge l'optimisation des covariables, de l'IOV et de Fedorov-Wynn/PSO.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — Application PHUSE Shiny résumant les marges d'exposition toxique à doses répétées et la traduction inter-espèces pour la justification de la dose FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — Outil de mise à l'échelle allométrique et de prédiction des paramètres pharmacocinétiques physiologiques de l'animal à l'humain pour une projection FIH précoce.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — Application Interactive Shiny pour la validation de méthodes bioanalytiques couvrant la sélectivité, la linéarité, l'homoscédasticité et la LOD/LOQ.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — Application Web Python destinée aux laboratoires de bioanalyse réglementés pour évaluer les courbes d'étalonnage LC-MS sur plusieurs jours et les mesures de validation.

---

<a name="section-7"></a>

## 7. Dosage de précision (MIPD), suivi thérapeutique (TDM), PTA des antimicrobiens et TCI

<a name="section-7-1"></a>

### 7.1 Moteurs MIPD généralistes et validation

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — Moteur informatique bayésien TDM/MIPD open source validé par l'hôpital avec CLI et serveur REST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — Interface graphique de bureau clinique pour interpréter les concentrations de médicaments et calculer les adaptations de dosage individualisées via Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Référentiel XML ouvert de modèles de médicaments PK de population pour les médicaments à indice thérapeutique étroit utilisés par Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — Liaisons Python pour `tucuxi-core` permettant des prédictions PK scriptées et une évaluation TDM rétrospective par lots.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — Package MIPD basé sur `rxode2` pour l'estimation MAP-bayésienne et l'optimisation de l'AUC/dose minimale cible.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — Moteur d'estimation MAP-bayésien léger et rapide construit sur les modèles `mrgsolve` PopPK pour le TDM clinique.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — Modèles d'application R Shiny prêts à déployer pour créer des calculatrices TDM bayésiennes alimentées par `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — Moteur modulaire d'estimation de paramètres MAP-Bayésien fonctionnant directement sur les modèles `PKPDsim`.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — Inférence MCMC entièrement bayésienne via Stan/Torsten quantifiant l'incertitude a posteriori dans les prédictions de dosage individualisées.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — Équations de pharmacologie clinique standardisées pour la fonction rénale, les descripteurs de poids corporel et les mathématiques pharmacocinétiques de base.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — Évalue l'exactitude prédictive et les biais des modèles PK/PD de population sur des ensembles de données TDM historiques dans le cadre de la prévision bayésienne.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — Simule les paramètres cliniques PK/PD et les mesures d’atteinte des objectifs dans le cadre des protocoles d’essai adaptatifs MIPD.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — Cadre d'évaluation externe reproductible pour l'analyse comparative des modèles PopPK/PD publiés sur les cohortes TDM des hôpitaux locaux.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — Code compagnon CC0 et matériel pour l'évaluation publiée de `posologyr` pour l'individualisation de la dose basée sur un modèle.

<a name="section-7-2"></a>

### 7.2 PK/PD des antimicrobiens, PTA/CFR et TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — PWA du navigateur hors ligne pour le dosage de l'ASC de la vancomycine avec Sawchuk-Zaske, MAP bayésienne à 2 compartiments et alertes cliniques.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — Application coréenne vancomycine TDM Shiny implémentant un modèle de dosage bayésien PopPK à 2 compartiments.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — Application Shiny open source pour la simulation du dosage de vancomycine PopPK et l'automatisation TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — Boîte à outils Excel/VBA déployée en milieu hospitalier pour le dosage empirique de la vancomycine et l'AUC24/CMI trapézoïdale à deux niveaux.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — Monorepo de simulateur de dosage bayésien basé sur Shiny comprenant les modules MIPD de méropénem et de pipéracilline-tazobactam.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — Application Web clinique interactive TDM/MIPD Shiny (Université de Berne) pour un dosage personnalisé de flucloxacilline.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — Flux de travail reproductible de simulation Monte Carlo PK/PD évaluant la PTA et le CFR conjoints pour la ceftazidime-avibactam.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — Calculateur de dosage pharmacocinétique d'aminosides non trapézoïdaux léger basé sur un navigateur par un pharmacien ID.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — Calculateur de dosage éducatif de gentamicine démontrant les règles de dosage pharmacocinétique clinique et les contrôles de sécurité.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — Référentiel de modèles PopPK de rifampicine open source et simulateur de dosage interactif `mrgsolve` Shiny.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — Environnements de simulation compatibles avec les gymnases modélisant l’atteinte des cibles PK/PD des antibiotiques et la dynamique bactérienne.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — Simulateur antimicrobien hospitalier éducatif avec tracés concentration-temps et indices PK/PD tels que l'AUC/CMI et le temps au-dessus de la CMI.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — Code d'étude Monte Carlo pour évaluer l'estimation bayésienne de l'ASC de la vancomycine avec des patients virtuels et une implémentation de référence du modèle Goti.

<a name="section-7-3"></a>

### 7.3 Immunosuppresseurs, marge thérapeutique étroite et calculateurs hospitaliers

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — Application Shiny alimentée par `mapbayr` pour un dosage précis du busulfan basé sur un modèle chez les patients pédiatriques HSCT.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — Prévision bayésienne et simulation de dosage adaptatif pour le traitement d'entretien par infliximab dans les MII (voir aussi [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — Estimation des concentrations plasmatiques de digoxine et de l'état de la plage thérapeutique à partir de variables physiologiques et de l'historique de dosage.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — Suite complète de calculateurs de pharmacie hospitalière couvrant l'ASC de la vancomycine, les aminosides, la phénytoïne, l'héparine et le TPN de l'USIN.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — Calculateur de dosage pédiatrique basé sur le poids (mg et ml) côté client, sans dépendance, basé sur les directives du NZF.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — Simulateur interactif de formation ICU CRRT avec surveillance des fractions de filtration en temps réel et calculateur de dosage de médicaments intégré.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — Application Web complète d'aide à la décision clinique regroupant des calculateurs de dosage pondéral ajusté en fonction des reins et de débit de perfusion IV.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — Système de dépistage automatique de prescriptions cliniques (PASS) open source avec alertes hiérarchisées et contrôles DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — Collection d'environ 24 outils de pharmacie clinique basés sur un navigateur pour les pharmaciens japonais, y compris des calculateurs de dosage rénal.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — Calcul automatisé des doses équivalentes de médicaments psychotropes en utilisant les normes psychiatriques japonaises.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — SPA côté client pour les calculs pharmacocinétiques bi-exponentiels et les comparaisons de courbes multi-régimes Plotly.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — Référence bilingue de médecine égyptienne avec des outils de dose pédiatrique et d'interaction médicamenteuse.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — Application pédagogique en soins intensifs permettant de comparer les estimations de la fonction rénale et d'explorer les ajustements de dose rénale pour certains médicaments.

<a name="section-7-4"></a>

### 7.4 Anesthésie TCI, traitement des surdoses d’opioïdes et PK/PD glucose-insuline

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — Bibliothèque Python open source pour la modélisation TIVA/TCI PK/PD (Schnider, Marsh, Minto, Eleveld, Gepts) et les formules LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — PWA hors ligne simulant TCI/TIVA pour le propofol et le rémifentanil avec modélisation des interactions bimédicamenteuses contre la MP.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — Simulateur PK/PD d'anesthésie multi-médicaments (BIS, MAP, débit cardiaque) servant de référence pour le contrôle en boucle fermée/RL.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — Simulateur complet de réponse du patient TIVA modélisant 4 médicaments, les pompes TCI, le stress chirurgical et la dynamique des fluides.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — Implémente des algorithmes de débit de perfusion TCI et une mise à jour bayésienne en boucle fermée pour le propofol et le rémifentanil PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — Simulateur PK multi-compartiments Python calculant les débits de perfusion de la pompe TCI et les courbes plasma/site d'effet.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — Simulateur PK/PD et TCI d'anesthésie à 3 compartiments basé sur un navigateur hors ligne avec bandes de variabilité et prédiction BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — PWA hors ligne simulant la pharmacocinétique du rocuronium et le blocage neuromusculaire (TOF) sur 5 modèles cliniques validés.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — Simulateur TCI sur site d'effet pour le remimazolam implémentant le modèle PK Masui (2022) avec exportation CSV.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Simulateur TCI interactif du site d'effet propofol construit sur le cadre PK/PD d'Eleveld (2018).
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — Démonstration interactive de simulation pharmacocinétique de perfusion FastAPI + Svelte IV (« Dr. Dosis ») avec visualisation de la pompe.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — Modèle mécaniste PK/PD de la FDA américaine simulant la dépression respiratoire induite par les opioïdes et les régimes de sauvetage à la naloxone.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — Bibliothèque C# et API analysant les signatures de prescription en texte libre pour calculer les équivalents quotidiens maximaux en morphine milligramme (MME).
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — Implémentation Python du simulateur PK/PD de glucose-insuline de diabète de type 1 UVA/Padova approuvé par la FDA.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — Simule la dynamique métabolique glucose-insuline humaine et la pharmacocinétique de l’insuline pour les tests du pancréas artificiel en boucle fermée.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — Identification et prévision personnalisées des paramètres PK/PD UVA/Padova glucose-insuline à partir des journaux de CGM et de pompe.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — Simulateur d'enseignement couplant le propofol et le rémifentanil PK/PD à un modèle de circulation Windkessel pour visualiser la pression artérielle et le BIS pendant l'induction anesthésique.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — Simulateur de recherche Remimazolam TCI mettant en œuvre le modèle Eleveld, y compris les effets prévus du BIS, du MOAA/S et des métabolites actifs.

<a name="section-7-5"></a>

### 7.5 Suivi multicompartimental et calibration dynamique

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — Tracker PK axé sur la confidentialité, doté de 4 estimateurs d'étalonnage du niveau sanguin (MAP, EKF, OU-Kalman) et d'une intégration MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — Moteur natif Swift PK implémentant une cinétique de dépôt biphasique à 3 compartiments et des modèles d'absorption multi-voies.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — Tracker Web PK prenant en charge la cinétique de bascule, l'absorption en cascade à 3 compartiments et l'étalonnage bayésien/EKF.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — Simulateur Web local multilingue pour les courbes de concentration en temps réel à 3 compartiments et la visualisation de l'ASC.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — Boîte à outils hors ligne multiplateforme Flutter avec simulation de courbe PK à superposition multi-compartiments et chronologie de dosage.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — Simulateur de navigateur côté client pour la pharmacocinétique de l'estradiol à 3 compartiments et l'inférence bayésienne sous des schémas posologiques arbitraires.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — Simulateur de bureau Windows pour les profils concentration-temps sous différents programmes et formulations de dosage d'hormones et de peptides.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — Carnets exploratoires combinant des signaux portables et une pharmacocinétique simplifiée des glucocorticoïdes pour estimer l'inadéquation entre la demande physiologique et l'exposition aux médicaments.

---

<a name="section-8"></a>

## 8. PBPK, IVIVE, interactions médicamenteuses et populations particulières

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — Plateforme phare de modélisation PBPK du corps entier open source avec physiologie adulte, pédiatrique et de populations spéciales.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — Outil de biosimulation multi-échelle et mécaniste QSP/PBPK complétant PK-Sim pour les réseaux de réactions personnalisés.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — Moteur de calcul de base, structures de données et noyau de simulation partagés dans la suite OSP.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — Interface R programmatique pour les simulations par lots PK-Sim/MoBi sans tête, les balayages de paramètres et les rapports.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — Interface programmatique MATLAB pour la simulation par lots et l'identification des paramètres des modèles PK-Sim et MoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — Automatise les flux de travail de qualification standardisés, les diagnostics et les rapports réglementaires pour les modèles OSP PBPK/QSP.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — Estimation, optimisation et analyse d'incertitude des paramètres programmatiques pour les modèles PK-Sim et MoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — Cadre de visualisation R orienté objet (`tlf`) pour les tableaux, listes et chiffres de qualification standardisés.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — Package utilitaire partagé fournissant des routines de validation, de vérification de type et d'assistance dans les packages OSP R.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — Bibliothèque évaluée par des pairs de modèles de substances PBPK open source qualifiés et de rapports d'évaluation.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — Référentiel centralisé compilant automatiquement les rapports de qualification PBPK à l’échelle de la plateforme (DDI, pédiatrie, transporteurs).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — Plan de qualification PBPK de niveau réglementaire et ensembles de données évaluant les interactions médicamenteuses médiées par le CYP3A4.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — Kit de qualification OSP formel validant le détartrage pédiatrique et l'ontogenèse de l'enzyme CYP3A4, des nourrissons aux adolescents.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — Modèle PBPK du corps entier et rapport d'évaluation de la vancomycine axé sur la clairance rénale médiée par le DFG.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — Modèle PBPK corps entier validé du voriconazole capturant le métabolisme non linéaire et les effets CYP2C19/CYP3A4.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — Modélisation PBPK du corps entier des interactions médicament-médicament-gène cliniquement critiques entre le voriconazole et le tacrolimus.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — Cadre PBPK de grossesse du corps entier intégrant la physiologie gestationnelle et le transfert placentaire materno-fœtal.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — Éléments constitutifs du PBPK en lactation pour simuler le transfert de médicaments dans le lait maternel et l'exposition systémique du nourrisson.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — Référentiel de modèles PBPK et DDI/DDGI évalués par des pairs et maintenu par l'Université de la Sarre.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — Intègre l’estimation des paramètres SAEM NLME aux modèles PBPK/QSP du corps entier de la suite OSP.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Package de workflow R standardisé gérant des projets multi-scénarios OSP Suite PBPK/QSP via des modèles Excel.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Scripts officiels Certara R pour contrôler par programme le simulateur Simcyp et analyser les sorties PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — Workflow R à haut débit (`SimRFlow`) interrogeant les propriétés ChEMBL/PubChem pour les exécutions par lots de Simcyp PBPK.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — Package toxicocinétique à haut débit (`httk`) pour la modélisation générique PBPK, les coefficients de partage et IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — Plateforme Interactive Shiny (`PLETHEM`) intégrant `httk` et `deSolve` pour la PBPK à haut débit, l'IVIVE et la dosimétrie inverse.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — Implémente et compare les méthodes du coefficient de partage tissulaire ($K_p$) (Rodgers & Rowland, Berezhkovskiy, etc.) en `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — Référentiel d'ateliers fournissant des modèles de code `mrgsolve` pratiques et des études de cas pour le PBPK et le QSP du corps entier.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — Code compagnon pour la modélisation `mrgsolve` PBPK/QSP incluant les scripts de calcul transparents Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Workflows de modélisation PBPK hiérarchique bayésienne open source utilisant Julia (Turing.jl), Stan/Torsten et R.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — Modèle PBPK du corps entier open source (PBPKedu), écrit de manière transparente en `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — Cadre de simulation et de reporting Python basé sur `libRoadRunner` pour les modèles SBML PBPK reproductibles.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — Modèle SBML PBPK du glimépiride pour le corps entier modélisant explicitement l'insuffisance rénale, la cirrhose et la génétique du CYP2C9.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — Modèle couplé PBPK/PD SBML de dapagliflozine évaluant l'insuffisance hépato-rénale et l'excrétion urinaire de glucose.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — Modèle PBPK oral Dual Python/R capturant le métabolisme hépatique de premier passage et la sensibilité à la liaison aux protéines ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — Flux de travail officiel MathWorks reliant les descripteurs Python/RDKit avec MATLAB SimBiology pour la simulation de l'absorption orale.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — Modèle PBPK corps entier MATLAB SimBiology/SBML pour les produits radiopharmaceutiques ciblés PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — Outil de modélisation physiologique/PBPK académique basé sur R pour simuler les DDI métaboliques et de transport.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — Analyse de sensibilité globale tenant compte de la corrélation pour les modèles PK-Sim et MoBi, y compris les paramètres pharmacocinétiques scalaires et les profils concentration-temps complets.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — Construit des modèles modulaires PBPK/PD du corps entier dans SBML en combinant une physiologie partagée avec des composants spécifiques à un composé.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — Flux de travail PBBM oral reliant l'évaluation de la solubilité, les modèles de dissolution in vitro et la simulation PBPK, avec un exemple vericiguat.

---

<a name="section-9"></a>

## 9. Biomédicaments, TMDD, ADC, CAR-T, immunogénicité et QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Modèles PBPK corps entier de produits biologiques/mAb Code-first avec recyclage de FcRn et lymphatiques chez Julia et R.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — Modèle PBPK corps entier pour le conjugué anticorps-médicament (ADC) BAY-794620 capturant la disposition macromoléculaire.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — Modélisation mécaniste des critères de liaison, de la pharmacocinétique, de l'identifiabilité et du contrôle optimal des engageurs bispécifiques des lymphocytes T (TCE).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — Modèle PBPK multi-échelle pour la thérapie anticancéreuse BiTE codée par ARNm capturant le trafic, la traduction et la pharmacocinétique des anticorps.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — Cadre SimBiology PBPK pour l'administration de nanoparticules lipidiques (LNP) et les thérapies par anticorps codés par ARNm.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — Plateforme de découverte de circRNA sur petits échantillons présentant le premier modèle mécaniste circRNA PK à 6 compartiments (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — Simulateur PDE couplé spatio-temporel 3D modélisant l’épuisement du CAR-T, la fuite d’antigène et l’hypoxie dans les tumeurs solides.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — Pipeline ODE en Python pur pour la cinétique de destruction des effecteurs-cibles CAR-T, l'épuisement des lymphocytes T et la prédiction de la réponse.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — Plateforme basée sur des agents haute performance modélisant le trafic, l'infiltration et la destruction des organoïdes tumoraux de CAR-T.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — Outil mécanistique de la FDA américaine prédisant la prolifération des lymphocytes T ex vivo et le risque d'immunogénicité/ADA du CMH-II pour les produits biologiques.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — Collection Julia open source reconstruisant et validant les modèles de cinétique cellulaire PK/PD, QSP et CAR-T publiés.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — Boîte à outils BMS MATLAB standardisant les flux de travail SimBiology QSP, l'analyse de sensibilité globale et l'étalonnage VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — Application GUI Genentech SimBiology permettant un étalonnage reproductible du modèle QSP, la génération de population virtuelle et des diagnostics.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — Cadre de population virtuelle Pfizer QSP avec échantillonnage Metropolis-Hastings et étalonnage longitudinal de l'efficacité en oncologie.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — Plateforme QSP mécaniste d'immuno-oncologie multi-échelle modélisant les interactions tumeur-immunité et les thérapies par points de contrôle.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — Bibliothèque de solveurs ODE rigides accélérés par GPU de NVIDIA BioNeMo pour des simulations QSP VPop ultra-rapides et à grande échelle.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — Réseau de réaction symbolique DSL compilant des modèles QSP mécanistes dans des solveurs ODE/SDE/jump hautes performances.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — Cadre Python basé sur des règles pour la signalisation biochimique modulaire et les modèles QSP générant des réseaux de réactions et des ODE.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — Biologie des systèmes Python et environnement QSP combinant les définitions de modèles Antimony avec la simulation libRoadRunner SBML.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — Simulateur de chemin complexe open source prenant en charge la simulation déterministe/stochastique et l'estimation des paramètres pour SBML QSP.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — Compilateur COSBI et Université de Trente traduisant les modèles scientifiques MATLAB en C optimisé pour les simulations QSP répétées.

---

<a name="section-10"></a>

## 10. IA, ML, SciML et RL en pharmacologie clinique et pharmacométrie

<a name="section-10-1"></a>

### 10.1 Agents LLM, MCP, RAG et extraction de connaissances

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — Plateforme agentique open source exposant les fonctions pharmacométriques R en tant qu'API REST et un serveur MCP pour les LLM.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — Intègre Claude Code dans les flux de travail pharmacométriques pour l'analyse et la création de scripts pharmacocinétiques de population basés sur l'IA.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — Serveur MCP pour RStudio IDE permettant aux agents LLM d'exécuter des scripts pharmacométriques R et de capturer des tracés de diagnostic.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — Bibliothèque organisée de flux de contrôle NONMEM PopPK/PD co-développés et débogués avec des LLM comme référence de codage.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — Suite d'agents LLM open source (y compris Talk2BioModels) pour interroger et simuler des modèles pharmacologiques de systèmes.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — Serveur MCP connectant les agents LLM directement aux étiquettes de médicaments openFDA, FAERS, Orange Book et Purple Book.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — Assistant RAG local indexant la documentation technique PK-Sim et MoBi et les éléments de base pour le dépannage PBPK.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — Serveur Python MCP standard encapsulant des algorithmes PK multi-compartiments pour l'enregistrement et les requêtes de dose d'agent IA.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Plugin Claude Code assistant les pharmacologues cliniciens dans la rédaction des protocoles de Phase 1 (FIH, SAD/MAD, DDI) et ICF.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — Runtime RAG agentique LangGraph pour des informations fondées sur des preuves en matière de DDI, de pharmacogénomique (PGx), d'ADR et d'étiquettes FDA.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — Pipelines pour l'extraction de connaissances, le réglage fin du LLM et l'analyse comparative pour la prédiction des interactions médicamenteuses (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — Application Hybrid RAG analysant les étiquettes officielles des médicaments de la FDA et croisant les signaux FAERS pour les questions et réponses sur la sécurité clinique.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — Agent RAG autonome LangGraph + ChromaDB faisant référence aux étiquettes FDA, PubMed et aux directives pour les requêtes DDI.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — Le système LLM multi-agent amélioré RAG de Genentech interroge les bases de connaissances biomédicales pour le raisonnement sur les propriétés moléculaires.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — Le classificateur de texte binaire NLP/ML examine automatiquement la littérature biomédicale pour les études de paramètres pharmacocinétiques in vivo.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — Analyse les fichiers XML d'insertion du package PMDA japonais officiel pour extraire les paramètres PK et tracer les courbes de concentration estimées.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — Pipeline d'exploration de texte assisté par LLM normalisant les données pharmacocinétiques multi-sources (> 1 000 médicaments) avec des modèles de prédiction de demi-vie.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — API REST de pharmacovigilance permettant la vérification des prescriptions et l'analyse des interactions médicamenteuses PK.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — Cadre LLM et agents biomédicaux multimodaux comprenant des outils intégrés de prédiction ADMET et d'analyse DDI.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — Agent de conception de médicaments en langage naturel intégrant ADMET-AI pour la clairance, l’absorption, le métabolisme et le dépistage de la toxicité.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — Normalise les noms de médicaments avec RxNorm et extrait les preuves d'interaction des étiquettes des médicaments de la FDA, avec un [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — Projet d'enseignement de l'Université de Bari combinant les caractéristiques de l'ontologie ChEBI et les forêts aléatoires pour classer la gravité des interactions médicamenteuses.

<a name="section-10-2"></a>

### 10.2 PINN, EDO neuronales, UDE et SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Applique les ODE neuronales à la prévision pharmacocinétique clinique sur des schémas posologiques inédits, comparés au NLME et au LSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — Base de code Neural ODE pour la prédiction longitudinale du temps de concentration PK avec les covariables du patient.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — Cadre Neural ODE interprétable avec poids pré-entraînés pour une prévision généralisable de la courbe PK basée sur les données.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — Pipeline PMx de population de bout en bout combinant des transformateurs, des ODE neuronales et des effets aléatoires VAE avec des VPC.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — Modèles à compartiments profonds combinant des contraintes ODE compartimentées avec des réseaux de neurones pour l'apprentissage covariable.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — Atelier PAGE officiel démontrant DeepPumas (DeepNLME) intégrant des ODE neuronales et des UDE dans des modèles PopPK/PD.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — Le référentiel Fraunhofer SCAI compare SciML à PopPK mécaniste et au ML classique pour la prédiction PK en oncologie.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — Réseaux de neurones basés sur un modèle de compartiment (PINN/fPINN) capturant la diffusion anormale et la PK/PD variable dans le temps.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — Benchmark ouvert et reproductible du réseau neuronal compartimenté fondé sur la physique (CMT-PINN) sur les données PK publiques in vivo.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — Accélère l'étalonnage de la population virtuelle QSP en couplant l'inférence NLME avec des modèles de substitution ML.

<a name="section-10-3"></a>

### 10.3 RL et apprentissage profond pour le dosage de précision et le TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — RL profond hors ligne (`smdbcq`) formé sur les données de l'essai COMBINE-AF pour optimiser le dosage séquentiel de warfarine.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — Bandit multi-armé contextuel (Linear-UCB) RL pour un dosage individualisé de warfarine avec des caractéristiques cliniques et génotypiques.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — Scripts d'apprentissage automatique prédisant des doses d'entretien stables de warfarine à l'aide de covariables pharmacogénétiques et cliniques.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — Intègre le PBPK de population avec un apprentissage par renforcement pour optimiser le dosage du bénazépril dans les cohortes d'insuffisance rénale.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — Associe un simulateur PDE de tumeur 3D avec Gymnasium/SB3 pour une RL profonde guidée par la physique du dosage personnalisé de chimiothérapie.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — Réseau neuronal récurrent (PK-RNN-V) exploitant les enregistrements longitudinaux de dosage/laboratoire du DSE pour la prévision du TDM de la vancomycine.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — RNN autorégressif hybride + tête PK mécaniste à 2 compartiments (PKRNN-2CM) pour une prévision interprétable de la vancomycine.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — Pipeline ML avec explicabilité SHAP prédisant les doses initiales de vancomycine pour atteindre l'ASC cible (400–600 mg·h/L).
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — Pipeline LSTM de bout en bout attentif à l'attention et au temps avec augmentation des données synthétiques pour la prévision des creux du tacrolimus.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — Pipeline d'apprentissage profond GRU modulaire et application Streamlit pour la prévision des creux du tacrolimus et les ajustements de dose.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — Réseau neuronal récurrent prévoyant les trajectoires du temps de céphaline partielle activée (aPTT) pendant le traitement par héparine IV.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — Code compagnon papier comparant les approches d'apprentissage automatique et un nomogramme Pmetrics pour estimer une dose initiale de daptomycine.

<a name="section-10-4"></a>

### 10.4 Pharmacométrie automatisée, covariables par ML et données synthétiques

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — Automatise la sélection structurelle et covariable NONMEM/NLME PopPK/PD à l’aide de GA, RF, GBRT, processus gaussiens et PSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — Le framework CPT:PSP AutoML de Genentech rationalise la modélisation et l'interprétabilité de bout en bout pour la pharmacologie clinique.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — Applique les valeurs SHAP aux modèles ML pour déduire des formes fonctionnelles mathématiques optimales des covariables du patient dans la modélisation PK.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — Utilise la sélection de caractéristiques neuronales différenciables Stochastic Gates pour automatiser et accélérer le criblage des covariables PopPK.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — Prototype de régression symbolique neuronale pour la découverte automatisée de structures de covariables pharmacométriques.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — Compare ML par rapport au PMx/GWAS traditionnel pour l'imputation et la sélection de covariables SNP de haute dimension dans PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — Évalue les générateurs de données synthétiques sur les patients (Avatar, VAE, CTGAN) préservant la confidentialité pour les cohortes de pharmacologie clinique.

<a name="section-10-5"></a>

### 10.5 Prédiction de la PK humaine et de l’ADME par ML/DL

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — Cadre d'apprentissage profond de Novartis prédisant les profils complets de concentration plasmatique en fonction du temps et la pharmacocinétique compartimentale de SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — Pipeline ML en deux étapes combinant des descripteurs chimiques et la pharmacocinétique animale prévue pour prévoir la CL, le Vdss, le t1/2 et le fu humains.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — Plateforme GNN rapide basée sur Chemprop, formée sur les références TDC prédisant plus de 40 propriétés ADMET et PK à grande échelle.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — Cadre d'apprentissage profond multimodal avec sous-structure d'attention croisée prédisant la pharmacocinétique orale humaine (CL/F, Vz/F, t1/2, AUC, F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — Combine les GNN (Chemprop/D-MPNN) et l'ensemble ML avec les flux de travail PBPK pour prédire la pharmacocinétique des petites molécules humaines.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — Arbres de décision améliorés par gradient prédisant les paramètres de pharmacocinétique IV humaine (CL, Vd, t1/2, MRT, fu) à partir de 1 352 composés.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — Enrichit les modèles de fondations moléculaires via un apprentissage multitâche séquentiel guidé par ADME PK.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — Intègre un minimum de PBPK/TMDD avec des classificateurs ML basés sur des arbres pour évaluer la pharmacologie cible précoce des mAb et la faisabilité PK/PD.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — Cadre de modélisation PBPK assisté par IA prédisant l'administration de tumeurs par des nanoparticules et la pharmacocinétique tissulaire.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — Code de référence industrielle et ensembles de données de Biogen pour la validation prospective de ML/DL sur les paramètres ADME in vitro.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — Architectures et pipelines de ML de science ouverte évolutifs pour une prédiction reproductible des points de terminaison ADMET et DMPK.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — GNN multitâche formé sur ChEMBL prédisant l'inhibition de 5 isoformes majeures du CYP450 pour le dépistage de la responsabilité DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Intègre l'ensemble de données Lombardo Human IV PK avec les pipelines de modélisation QSP/PK pour la conception générative de médicaments.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — Cahiers de recherche de l'Université des sciences médicales Shahid Beheshti estimant la fraction non liée du plasma à partir de descripteurs moléculaires et d'empreintes digitales.

---

<a name="section-11"></a>

## 11. Données ouvertes de PK clinique, bancs d’essai et répertoires

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — Base de données pharmacocinétique ouverte FAIR (PK-DB) conservant les courbes pharmacocinétiques cliniques, les génotypes et les déficiences organiques via API.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — Profils de concentration-temps cliniques PK numérisés et ensembles de données DDI issus de la littérature pour la qualification PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — Ensembles de données de référence et didacticiels standards PopPK/PD (bolus/perfusion à 1 et 2 compartiments) pour `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — Ensembles de données pharmacocinétiques et pharmacodynamiques prêts à l'emploi pour l'analyse comparative et l'éducation M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — Ensembles de données PK réelles et simulées à doses uniques/multiples structurées pour valider les implémentations des logiciels NCA et PK.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — Ensembles de données de référence ADME/PK standardisés prêts pour l'IA (CL, t1/2, Caco-2, PPB, CYP) avec répartitions d'échafaudage et classements.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — Suite de références de propriétés ADMET et PK nettoyées et extraites par LLM couvrant l'absorption, le PPB, le BBB, le CYP et la clairance.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — Répertoire géré par ISoP des programmes universitaires, revues, conférences, tutoriels et manuels de pharmacométrie.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — Liste communautaire organisée d'articles, d'outils et de ressources IA/ML pour la pharmacométrie, PBPK et QSP.

---

<a name="section-12"></a>

## 12. Manuels ouverts et ateliers multilingues

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — Tutoriel ouvert officiel de PumasAI couvrant la préparation clinique PK, la NCA alignée sur la FDA/EMA et les flux de travail de données continues dans Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — Manuel coréen open source enseignant la NCA pratique et l'évaluation de la bioéquivalence dans R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — Code pédagogique démontrant les algorithmes d'estimation NLME (FO/FOCE/FOCE-I) reliant R et NONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — Référentiel compagnon pour la pharmacocinétique avec R avec des scripts reproductibles et une application vancomycine TDM Shiny.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — Référentiel compagnon pour la pharmacométrie avec NONMEM et R avec flux de contrôle NONMEM vérifiés et code R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — Atelier de pharmacométrie pour débutants PIPET couvrant le codage NONMEM, la préparation des ensembles de données, les covariables et la liaison PK-PD.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — Manuel ouvert expliquant l'ADME, l'autorisation, la distribution, la NCA et la PK compartimentée pour le développement de médicaments.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — Compilation en ligne des directives réglementaires et des pratiques de validation en matière de pharmacocinétique de population du MFDS coréen.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Projets Capstone démontrant comment transformer des modèles mécanistes QSP ODE en tableaux de bord interactifs R Shiny.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — Cours interactif Jupyter Notebook de niveau universitaire couvrant la PK compartimentale, la PBPK et l'optimisation du dosage.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — Tutoriels R structurés pour l'analyse des données de pharmacie clinique et de pharmacométrie de l'Université de la Sarre.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — Application web éducative en français pour apprendre et calculer les concepts fondamentaux de la pharmacocinétique.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — Manuel REL portugais couvrant les mathématiques pharmaceutiques, la dilution, la bioéquivalence et la pharmacocinétique informatique.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — Cours de l'ENSAI avec du matériel français et des exemples concrets de modélisation PK/PD non linéaire à effets mixtes.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Cahier d'exercices d'équations différentielles en espagnol avec un exercice de dosage pharmacocinétique travaillé chez Julia.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — Simulateur pédagogique interactif à un compartiment comparant le dosage des bolus oraux et IV, les doses répétées et la variabilité interindividuelle.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — Application Shiny éducative de l'Université de la Sarre pour des simulations pharmacocinétiques simples.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — Atelier japonais `nlmixr2` et `rxode2` couvrant la sélection des compartiments, les covariables et les diagnostics avec des données PK d'anticorps monoclonaux simulées.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — Simulateur Shiny éducatif bilingue pour PK linéaire à un compartiment.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Simulateur d'enseignement bilingue de contraste CT utilisant le modèle compartimental du corps entier Bae pour tracer les courbes de rehaussement vasculaire et organique.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — Simulateur de recherche et d'enseignement en langue russe avec un composant PK pour le suivi de l'absorption, de l'élimination et de la concentration.

---

## Avis de non-responsabilité

Ce répertoire indépendant est une sélection personnelle de dépôts GitHub open source, publiée à des fins d’information et de formation. Les choix et opinions exprimés n’engagent que l’auteur et ne représentent ni son employeur ni ses organismes d’affiliation. L’inclusion d’un dépôt ne vaut ni approbation, ni validation, ni recommandation d’un logiciel, d’un fournisseur ou d’une méthode de dosage clinique. Elle ne constitue pas un avis médical ou réglementaire. Il appartient aux utilisateurs de vérifier la licence, le statut de validation et la conformité réglementaire de chaque dépôt avant toute utilisation.
