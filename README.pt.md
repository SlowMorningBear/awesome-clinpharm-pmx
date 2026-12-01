# Recursos de farmacocinética clínica e farmacometria (ClinPharm e PMx)

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | **Português** | [Italiano](README.it.md) | [Deutsch](README.de.md) | [Русский](README.ru.md) | [日本語](README.ja.md) | [العربية](README.ar.md) | [فارسی](README.fa.md)

> Diretório multilíngue de **370 repositórios de código aberto no GitHub** sobre farmacocinética clínica, farmacometria e inteligência artificial aplicada a essas áreas. Reúne ferramentas, código de pesquisa, conjuntos de dados e materiais didáticos.

As descrições dos projetos foram traduzidas automaticamente.

---

## Sumário

- [1. Fluxos de trabalho, editores e orquestração](#section-1)
- [2. Motores de código aberto para NLME e EDO](#section-2)
- [3. Preparação de dados, CDISC e controle de qualidade](#section-3)
- [4. Análise não compartimental, bioequivalência, IVIVC e dissolução](#section-4)
- [5. Diagnóstico, visualização e relatórios automatizados](#section-5)
- [6. Farmacologia clínica regulatória, C-QTc, seleção de dose, exposição-resposta e FIH](#section-6)
- [7. Dosagem de precisão (MIPD), monitoramento terapêutico (TDM), PTA de antimicrobianos e TCI](#section-7)
  - [7.1 Motores gerais de MIPD e validação](#section-7-1)
  - [7.2 PK/PD de antimicrobianos, PTA/CFR e TDM](#section-7-2)
  - [7.3 Imunossupressores, índice terapêutico estreito e calculadoras hospitalares](#section-7-3)
  - [7.4 Anestesia por TCI, tratamento de sobredose de opioides e PK/PD glicose-insulina](#section-7-4)
  - [7.5 Acompanhamento multicompartimental e calibração dinâmica](#section-7-5)
- [8. PBPK, IVIVE, interações medicamentosas e populações especiais](#section-8)
- [9. Medicamentos biológicos, TMDD, ADC, CAR-T, imunogenicidade e QSP](#section-9)
- [10. IA, ML, SciML e RL em farmacologia clínica e farmacometria](#section-10)
  - [10.1 Agentes LLM, MCP, RAG e extração de conhecimento](#section-10-1)
  - [10.2 PINN, EDO neurais, UDE e SciML](#section-10-2)
  - [10.3 RL e aprendizado profundo para dosagem de precisão e TDM](#section-10-3)
  - [10.4 Farmacometria automatizada, covariáveis por ML e dados sintéticos](#section-10-4)
  - [10.5 Predição de PK humana e ADME por ML/DL](#section-10-5)
- [11. Dados abertos de PK clínica, bancos de testes e diretórios](#section-11)
- [12. Livros abertos e oficinas multilíngues](#section-12)

---

<a name="section-1"></a>

## 1. Fluxos de trabalho, editores e orquestração

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — Kit de ferramentas CLI central que automatiza fluxos de trabalho NONMEM (bootstrapping, SCM, VPC, SIR).
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — Mecanismo de execução CLI de plataforma cruzada e independente de agendador para execuções NONMEM (local, Slurm, SGE).
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — Pacote R para gerenciamento de execução NONMEM, rastreamento de ancestralidade de modelo e logs de execução reproduzíveis.
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — Estende `bbr` para gerenciar, executar e resumir modelos farmacométricos bayesianos usando Stan e NONMEM.
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — Analisador e serializador R de baixo nível para leitura e edição programática de fluxos de controle NONMEM.
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — Automatiza a documentação regulatória de validação de software (planos, matrizes de rastreabilidade, resumos de testes) para pacotes R.
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — Gerenciador de dependências CLI para instalação e curadoria de ambientes de pacotes R isolados e reproduzíveis.
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — Interface R perfeita para executar simulações NONMEM diretamente de fluxos de controle de estimativa existentes, sem edições manuais.
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — Ponte cross-engine traduzindo modelos `nlmixr2`/`rxode2` para NONMEM, Monolix, PKNCA e PopED.
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — Analisa e converte fluxos de controle e saídas NONMEM em modelos `rxode2` ou `nlmixr2`.
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Importa e traduz modelos e resultados Monolix `.mlxtran` em objetos `rxode2`/`nlmixr2`.
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — Constrói modelos farmacométricos programaticamente a partir de blocos de construção R e os compila em fluxos de controle NONMEM.
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Metapacote e instalador unificando os pacotes R farmacométricos de código aberto da Certara e os aplicativos Shiny.
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Interface R programável no estilo tidyverse para executar o mecanismo de estimativa Phoenix NLME.
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Automatiza a construção de modelo Monolix, pesquisa estatística de covariáveis e avaliação de convergência de R.
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — Transforma o RStudio em um ambiente de desenvolvimento de modelo NONMEM integrado e baseado em script com fluxos de trabalho canalizados.
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — Utilitários Fast Go CLI para analisar arquivos de saída NONMEM `.lst` e gerenciar envios de execução.
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — GUI de desktop PyQt6 multiplataforma (alternativa Pirana) para navegar, comparar e executar fluxos de trabalho NONMEM + PsN.
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — Utilitários R para enviar, monitorar e gerenciar trabalhos Slurm HPC diretamente do R.
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — Dockerfiles da comunidade para implantações NONMEM e PsN multiversão reproduzíveis.
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — Scripts de wrapper e configuração do Docker de plataforma cruzada para execução paralela NONMEM, PsN e MPICH.
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — Wrapper R leve para invocar NONMEM diretamente de scripts R.
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — Extensão VS Code para arquivos de controle NONMEM com destaque de sintaxe, trechos e dicas de ferramentas CN/EN bilíngues.
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — Extensão do VS Code que fornece inteligência de linguagem, diagnósticos e documentos flutuantes para NMTRAN/NONMEM.
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — Plugin dedicado de realce de sintaxe Vim/Neovim para edição de fluxos de controle NONMEM.
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — Modo principal minimalista do Emacs que fornece realce de sintaxe e suporte de edição para NONMEM.
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — Guia de instalação em chinês e scripts de shell para ferramentas NONMEM, PsN, Pirana e R PMx.
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — Bancada de trabalho PopPK local (alternativa Pirana) para NONMEM + PsN com linhagem de modelo, diagnóstico e relatórios.
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — Ambiente de trabalho NONMEM em francês para criação de fluxo de controle, gerenciamento de execução, gráficos de diagnóstico, VPCs e relatórios.
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — Pacote R da Saarland University para iniciar o NONMEM e recuperar resultados de execução no Windows e Linux.

---

<a name="section-2"></a>

## 2. Motores de código aberto para NLME e EDO

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — Estrutura R de código aberto para modelagem NLME PK/PD populacional (FOCE-I, SAEM, nlme).
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — Solucionador ODE compilado em C de alta velocidade e simulador de ensaios clínicos com tabelas de eventos estilo NONMEM.
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — Biblioteca com curadoria de modelos clínicos PopPK/PD e biológicos/TMDD publicados para `nlmixr2` e `rxode2`.
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — Adiciona bootstrapping, seleção de covariáveis ​​passo a passo e ajustes pré-condicionados a `nlmixr2`.
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — DSL conciso para especificar matrizes de covariância de bloco triangular inferior (IIV/IOV) em `nlmixr2` e `rxode2`.
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — Simulador ODE hierárquico rápido compilado em C++ em R com sintaxe inspirada em NONMEM para PopPK/PBPK/QSP.
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — Repositório oficial complementar de modelos ODE `mrgsolve` prontos para execução, incluindo modelos TMDD e PBPK.
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — Acelera simulações `mrgsolve` em grande escala por meio de execução paralela fragmentada com `parallel` ou `future`.
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — Armazena resultados de simulação `mrgsolve` em conjuntos de dados Apache Arrow para reduzir a sobrecarga de memória em escala.
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — ODE C++ compilado e simulador PK/PD analítico adaptado para dosagem clínica de precisão.
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — Estrutura de modelagem R ponta a ponta gerando simulações, estimativas, relatórios Word/PPT e aplicativos Shiny.
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — Biblioteca farmacométrica Python e ferramenta de desenvolvimento automatizado de modelo (AMD) em NONMEM e `nlmixr2`.
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — Wrapper R oficial do Pharmpy para desenvolvimento automatizado de modelos e manipulação de fluxo de controle.
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — Biblioteca de extensão Stan que fornece solucionadores farmacométricos compartimentais/ODE e eventos NMTRAN para Bayesian PopPK/PD.
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — Implementação R de código aberto do algoritmo SAEM para modelagem PK/PD da população NLME.
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Pacote longitudinal de simulação e visualização PopPK/PD com interface com Monolix/Simulx.
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Modelagem PopPK/PD não paramétrica e paramétrica e mecanismo de dosagem bayesiana desenvolvido com Rust.
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — Biblioteca Rust de alto desempenho para simulação analítica/ODE/SDE PK/PD, NCA e DSLs de modelo.
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — Motor computacional Core Rust que implementa algoritmos de estimativa PopPK não paramétricos (NPAG, NPOD, NPSA).
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — Mecanismo Rust NLME de código aberto com suporte para FOCE/FOCEI, SAEM, amostragem de importância e um `.ferx` DSL.
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — Estrutura Python nativa para ODE PK/PD mecanicista, QSP e inferência MIPD bayesiana hierárquica.
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — Regressão não linear para PK IV/extravascular de 1 e 2 compartimentos com seleção de modelo AICc e detecção de valores discrepantes.
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — Estrutura Python PopPK automatizada com inicialização de parâmetros, modelos de 1/2 compartimento, NCA e GOF.
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — Kit de ferramentas PK/PD leve somente NumPy para NCA, adaptação IV/oral de 1 compartimento e modelagem Emax.
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Biblioteca PK compartimental instalável em Pip (`dtp-pkmodel`) com resolução SciPy ODE e plotagem comparativa.
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — Estende a modelagem baseada em regras PySB com macros de domínio para modelos PK/PD de 1, 2 e 3 compartimentos.
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — Plataforma multilíngue (núcleo Julia + Python API/CLI) para simulação PK/PD, NLME, NCA e BE.
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — Estrutura Julia NLME de código aberto combinando ODEs mecanicistas, modelos de Markov, ODEs neurais e VPCs.
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — Simulador Julia leve e de alta velocidade para PK multicompartimental sob infusões e dosagem em bolus.
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — Aplicativo MATLAB SimBiology GUI de código aberto para simulação PK/PD, varredura de parâmetros, ajuste e NCA.
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — Simula analiticamente perfis PK compartimentais lineares e calcula $C_{\max}$, $T_{\max}$, AUC e $t_{1/2}$ exatos.
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — Aplicativo da web Streamlit chinês leve para ajuste de parâmetros PK compartimentais interativos a partir de dados do Excel.
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — Aplicativo de modelagem e visualização PK compartimental baseado em navegador desenvolvido por WebAssembly (Pyodide).
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — Estúdio científico WebGPU/Wasm baseado em navegador com plug-ins de simulação PK compartimentados, DDI e TDM integrados.

---

<a name="section-3"></a>

## 3. Preparação de dados, CDISC e controle de qualidade

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — Preparação de conjunto de dados NONMEM ponta a ponta, controle de qualidade estrutural (`NMcheckData`), rastreamento de exclusão e fusão de resultados.
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — Cálculos farmacométricos essenciais leves (AUC trapezoidal, CV%) para resumos exploratórios e de simulação.
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — Kit de ferramentas de montagem de dados para consolidar domínios de ensaios clínicos em conjuntos de dados PMx prontos para modelagem.
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — Gerenciador de especificação de conjunto de dados PMx baseado em YAML para validação, rotulagem e geração automatizada de `define.pdf`.
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — Calcula rapidamente o tempo após a última dose (TAD) e a quantidade de dose mais recente em registros de dosagem complexos.
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — Caixa de ferramentas modular pharmaverse para construção de conjuntos de dados CDISC ADaM, incluindo `ADPC`, `ADPP` e `ADPPK`.
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — Conjunto prático de utilitários R para manipulação de dados PMx, matemática PK de formato fechado e análise de saída PsN.
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — Analisa arquivos de listagem NONMEM em tabelas organizadas de parâmetros e diagnósticos, incluindo OFV, números de condição e redução de ETA.

---

<a name="section-4"></a>

## 4. Análise não compartimental, bioequivalência, IVIVC e dissolução

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — Mecanismo R abrangente para NCA denso e esparso com conversão de unidade, imputação e suporte CDISC.
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — Aplicativo pharmaverse Shiny interativo para NCA clínico com seleção visual $\lambda_z$ e exportação de script R reproduzível.
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Pacote R NCA de força industrial alinhado com as fórmulas Phoenix WinNonlin e as convenções CDISC SDTM.
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — Gerador de relatórios NCA em PDF e RTF de estilo regulatório construído sobre `NonCompart`.
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — Interface web Shiny interativa sem código para executar análises PK não compartimentais.
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — Análise estatística de bioequivalência e estimativa do tamanho da amostra em projetos cruzados replicando SAS PROC GLM/MIXED.
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — Aplicativo interativo Shiny que integra análise não compartimental de PK com estatísticas de bioequivalência.
- [cran/bear](https://github.com/cran/bear) `(R)` — Análise estatística de bioequivalência média (ABE) e biodisponibilidade comparativa para desenhos cruzados e paralelos.
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — Pacote R padrão da indústria para cálculos de poder de bioequivalência e tamanho de amostra (TOST, RSABE, ABEL).
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — Pacote de avaliação de bioequivalência ABEL alinhado pela EMA para replicar designs cruzados de medicamentos altamente variáveis.
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — Pacote Pure-Python para processamento de dados farmacocinéticos e estatísticas de bioequivalência cruzada/paralela.
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — Biblioteca Julia NCA de alto desempenho adequada para desenvolvimento de medicamentos e pós-processamento de simulação de testes em larga escala.
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — Pacote Julia para avaliação de bioequivalência regulatória usando efeitos mistos e modelos lineares generalizados.
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — Biblioteca de análise Pure-Python PK/PD com suporte para NCA com reconhecimento de unidade, E/S NONMEM/ADNCA, ajuste de curva, BE e DDI.
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — Fluxo de trabalho mecanístico IVIVC baseado em PBPK ligando a distribuição do tamanho das partículas e a cinética de dissolução à PK oral in vivo.
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — Executa IVIVC Linear Nível A por meio de deconvolução numérica e convolução, lidando com grades de tempo desiguais.
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — Estrutura Python IVIVS combinando dissolução GI, PK ODEs compartimentais e testes de Monte Carlo para prever BE.
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — Comparação do perfil de dissolução alinhado pela FDA/EMA usando fator de similaridade ($f_2$) e bootstrap $f_2$ ICs de 90%.
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — Testes não paramétricos de similaridade de perfil de dissolução, incluindo testes $f_1$, $f_2$, bootstrap $f_2$, MCR e $T^2$.
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — Scripts de referência estatística em chinês para estudos de bioequivalência.
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — Plugin Scipion da Espanha para ajuste compartimental, NCA, poder de bioequivalência, similaridade de dissolução e fluxos de trabalho IVIVC.
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — Simula distribuições de poder e tamanho de amostra para projetos de bioequivalência em dois estágios com decisões provisórias.
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — Usa simulação para avaliar características operacionais de projetos adaptativos de bioequivalência em dois estágios.
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — Pacote de investigação da Universidade de Lisboa que implementa medidas de similaridade f₂ para Cmax, AUC e perfis de concentração em estudos piloto de bioequivalência.
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — Adapta-se a modelos mistos para bioequivalência de design replicado, com exemplos trabalhados e um diretório de validação.
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — Extensão IBM SPSS expondo o poder do PowerTOST, tamanho da amostra e cálculos de CV a partir do intervalo de confiança.
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — Pacote Open Systems Pharmacology R para avaliações virtuais de bioequivalência com modelos PBPK.
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Aplicativo Radboudumc Shiny para NCA, testes de bioequivalência, planejamento de estudos e exportação de análises reprodutíveis.

---

<a name="section-5"></a>

## 5. Diagnóstico, visualização e relatórios automatizados

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — Estrutura de diagnóstico moderna baseada em `ggplot2` para gráficos de adequação de ajuste NONMEM/NLME e gráficos VPC.
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — Auxílio clássico à construção de modelo NONMEM, fornecendo diagnósticos GOF baseados em rede, VPCs e gráficos de triagem covariáveis.
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — As pontes `nlmixr2` ajustam objetos em bancos de dados `xpose` padrão (`xpdb`) para diagnósticos GOF.
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — Rotinas de plotagem de verificação preditiva visual e diagnóstico baseado em `ggplot2` nativo para `nlmixr2`.
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Plotagem e relatórios de diagnóstico GOF padronizados e alinhados com ISoP em Monolix, NONMEM e `nlmixr2`.
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — Gráficos diagnósticos exploratórios e de adequação padronizados e prontos para publicação para farmacometria.
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — Mecanismo VPC rápido com suporte `data.table` que suporta VPCs com/sem compartimento (AQR/LOESS), pcVPC e censura BLQ.
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — Pacote R flexível para verificações preditivas visuais contínuas, categóricas e de tempo até o evento em todas as plataformas.
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — Verificação preditiva posterior (PPC) baseada em simulação avaliando modelos PopPK/PD por meio de métricas de exposição NCA.
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — Gráficos florestais covariáveis ​​automatizados com incerteza diretamente de NONMEM `.cov`, bootstrap PsN ou resultados SIR.
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — Gera gráficos florestais de efeito covariável personalizáveis ​​diretamente dos parâmetros do modelo e simulações `mrgsolve`.
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — Pacote R e aplicativo Shiny para produzir gráficos florestais padronizados de efeito covariável em relatórios PopPK/PD (consulte também [smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot)).
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Gráficos exploratórios da Novartis (`ggplot2`) auxiliares para PK/PD reproduzíveis e plotagem de resposta à exposição.
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — Gerador de tabela de resumo LaTeX com grau de publicação e envio adaptado para relatórios farmacométricos.
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — Analisa diretórios de execução NONMEM e especificações YAML para gerar tabelas de estimativa de parâmetros limpas e prontas para relatório.
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — Automatiza o salvamento de gráficos e tabelas com caminhos de script de origem incorporados e carimbos de data/hora para rastreabilidade regulatória.
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — Extensão de análise de sensibilidade de parâmetros locais e gráficos para modelos `mrgsolve` PK/PD e QSP.
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — Gerador de relatórios automatizado do Microsoft Word e PowerPoint baseado em YAML para ajustes de modelo `nlmixr2`.
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — Ambiente de trabalho modular Shiny PMx que combina organização de dados, PKNCA, simulação `rxode2` e relatórios Word/PPT/Excel.
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — Plataforma Shiny interativa com tecnologia `mrgsolve` para simulação PopPK/PD em tempo real e exploração virtual de população.
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — Plataforma de visualização de modelo (Shiny) com edição `mrgsolve` ao vivo, NCA, análise de sensibilidade e dados demográficos NHANES.
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — Gerador automatizado de infográficos farmacométricos de nível de publicação a partir de resultados do modelo NONMEM IRT.
- [cran/npde](https://github.com/cran/npde) `(R | France)` — Espelho de origem CRAN do software liderado pelo Inserm para erros de distribuição de predição normalizados e diagnóstico de modelos não lineares de efeitos mistos.

---

<a name="section-6"></a>

## 6. Farmacologia clínica regulatória, C-QTc, seleção de dose, exposição-resposta e FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — Aplicativo interativo de revisão de farmacologia clínica da FDA dos EUA que ingere dados CDISC SDTM/ADaM para análises automatizadas de farmacocinética/segurança.
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Simplifica a modelagem de concentração-QTc (C-QTc) do white paper da Garnett: pré-processamento, EDA, ajuste de LME e diagnóstico.
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Tutorial prático reproduzível de análise C-QTc implementando modelagem LME do white paper Garnett e previsões ΔΔQTc.
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — Conjunto oficial de segurança cardíaca in silico da FDA CiPA dos EUA para cinética hERG, Bayesian Hill MCMC e simulações de potencial de ação.
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — Modelos de regressão logística bayesiana (BLRM) com empréstimo EXNEX e EWOC para escalonamento de Fase I único/combinado.
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — Estrutura orientada a objetos para escalonamento de dose de Fase I baseado em modelo, incluindo CRM, BLRM e designs de endpoint duplo.
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — Gramática modular para especificar, encadear regras de parada e simular projetos de determinação de dose BOIN, mTPI-2, CRM e TITE-CRM.
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — Metodologia MCP-Mod aprovada pela regulamentação para planejamento, projeto ideal e análise dose-resposta em ensaios de Fase II.
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Projeto de Intervalo Ótimo Bayesiano (BOIN) para ensaios de Fase I de agente único e combinação no âmbito do Projeto Optimus.
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — Projetos BOIN-ET de Fase I/II assistidos por modelo, otimizando conjuntamente a eficácia e a toxicidade para identificar a Dose Biológica Ideal.
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — Coleção de projetos de ensaios clínicos bayesianos em RStan, incluindo CRM, TITE-CRM e EffTox Fase I/II contínua.
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — Projetos do Método Bayesiano de Reavaliação Contínua (CRM) de um e dois parâmetros e simulações de características operacionais.
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — Pacote R básico para determinação de dose de Fase I via CRM e CRM Time-to-Event (TITE-CRM).
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — Ferramentas de modelagem dose-resposta Bayesiana e Emax de máxima verossimilhança adaptadas para análises de variação de dose de Fase II.
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — Kit de ferramentas de modelagem bayesiana de resposta à exposição sobre Stan para terminais binários/contínuos e gráficos de floresta de decisão.
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — Pipeline de simulação metodológica demonstrando viés de confusão da métrica de exposição em análises oncológicas ER e TTE.
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — Biblioteca de modelos TGI e ER de oncologia com curadoria com transpilação para NONMEM, SBML, `rxode2` e Pumas.
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — Kit de ferramentas Python para ajuste de curva de crescimento de tumor de xenoenxerto pré-clínico e cálculo de TGI% /% T/C.
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — Plataforma de simulação de ensaio clínico (CTS) independente de mecanismo, com suporte para back-ends `rxode2` e `mrgsolve`.
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — Projeto experimental ideal para modelos NLME usando a Matriz de Informação Fisher (FIM) para otimizar amostragem e dosagem.
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — Pacote de design ideal de população FIM com suporte para covariáveis, IOV e otimização Fedorov-Wynn/PSO.
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — Aplicativo PHUSE Shiny que resume as margens de exposição a toxinas em doses repetidas e tradução entre espécies para justificativa da dose de FIH.
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — Escala alométrica e ferramenta de previsão de parâmetros PK fisiológicos de animal para humano para projeção inicial de FIH.
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — Aplicativo Shiny interativo para validação de métodos bioanalíticos cobrindo seletividade, linearidade, homocedasticidade e LOD/LOQ.
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — Aplicativo web Python para laboratórios bioanalíticos regulamentados para avaliar curvas de calibração de LC-MS de vários dias e métricas de validação.

---

<a name="section-7"></a>

## 7. Dosagem de precisão (MIPD), monitoramento terapêutico (TDM), PTA de antimicrobianos e TCI

<a name="section-7-1"></a>

### 7.1 Motores gerais de MIPD e validação

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — Mecanismo de computação Bayesian TDM/MIPD de código aberto validado por hospital com CLI e servidor REST.
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — GUI de desktop clínico para interpretar concentrações de medicamentos e calcular adaptações de dosagem individualizadas via Tucuxi.
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Repositório XML aberto de modelos de medicamentos farmacocinéticos populacionais para medicamentos de índice terapêutico estreito usados ​​por Tucuxi.
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — Ligações Python para `tucuxi-core` habilitando previsões PK com script e avaliação TDM retrospectiva em lote.
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — Pacote MIPD baseado em `rxode2` para estimativa MAP-Bayesiana e otimização de AUC/dose mínima alvo.
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — Mecanismo de estimativa MAP-Bayesiano leve e rápido, construído em modelos `mrgsolve` PopPK para TDM clínico.
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — Modelos de aplicativos R Shiny prontos para implantação para a construção de calculadoras TDM bayesianas com tecnologia `mapbayr`.
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — Mecanismo modular de estimativa de parâmetros MAP-Bayesianos operando diretamente em modelos `PKPDsim`.
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — Inferência MCMC totalmente bayesiana via Stan/Torsten quantificando a incerteza posterior em previsões de dosagem individualizadas.
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — Equações de farmacologia clínica padronizadas para função renal, descritores de peso corporal e matemática básica de PK.
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — Avalia a precisão preditiva e o viés de modelos PK/PD populacionais em conjuntos de dados históricos TDM sob previsão bayesiana.
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — Simula endpoints clínicos de PK/PD e métricas de alcance de metas sob protocolos de teste MIPD adaptativos.
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — Estrutura de avaliação externa reproduzível para benchmarking de modelos PopPK/PD publicados em coortes de TDM de hospitais locais.
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — Código complementar CC0 e materiais para a avaliação publicada de `posologyr` para individualização de dose baseada em modelo.

<a name="section-7-2"></a>

### 7.2 PK/PD de antimicrobianos, PTA/CFR e TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — PWA de navegador offline para dosagem de AUC de vancomicina com Sawchuk-Zaske, MAP bayesiano de 2 compartimentos e alertas clínicos.
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — Aplicativo coreano vancomicina TDM Shiny implementando um modelo de dosagem PopPK Bayesian de 2 compartimentos.
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — Aplicativo Shiny de código aberto para simulação de dosagem de vancomicina PopPK e automação TDM.
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — Kit de ferramentas Excel/VBA implantado em hospital para dosagem empírica de vancomicina e AUC24/MIC trapezoidal de nível pareado.
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — Monorepo do Simulador de Dosagem Bayesiana baseado em Shiny com módulos MIPD de meropenem e piperacilina-tazobactam.
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — Aplicativo clínico interativo TDM/MIPD Shiny web (Universidade de Berna) para dosagem personalizada de flucloxacilina.
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — Fluxo de trabalho de simulação Monte Carlo PK/PD reproduzível avaliando PTA e CFR conjuntos para ceftazidima-avibactam.
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — Calculadora de dosagem farmacocinética de aminoglicosídeo não trapezoidal leve, baseada em navegador, feita por um farmacêutico de identificação.
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — Calculadora educacional de dosagem de gentamicina demonstrando regras de dosagem farmacocinética clínica e verificações de segurança.
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — Repositório de modelo PopPK de rifampicina de código aberto e simulador de dosagem `mrgsolve` Shiny interativo.
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — Ambientes de simulação compatíveis com ginásios, modelando o alcance da meta de PK/PD de antibióticos e a dinâmica bacteriana.
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — Simulador antimicrobiano hospitalar educacional com gráficos concentração-tempo e índices PK/PD, como AUC/CIM e tempo acima da CIM.
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — Código de estudo de Monte Carlo para avaliar a estimativa Bayesiana da AUC da vancomicina com pacientes virtuais e uma implementação de referência do modelo Goti.

<a name="section-7-3"></a>

### 7.3 Imunossupressores, índice terapêutico estreito e calculadoras hospitalares

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — Aplicativo Shiny com potência `mapbayr` para dosagem precisa de busulfan baseada em modelo em pacientes pediátricos de TCTH.
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — Previsão bayesiana e simulação de dosagem adaptativa para terapia de manutenção com infliximabe na DII (ver também [wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)).
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — Estima as concentrações plasmáticas de digoxina e o status da faixa terapêutica a partir de variáveis ​​​​fisiológicas e histórico de dosagem.
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — Conjunto abrangente de calculadoras de farmácia hospitalar cobrindo AUC de vancomicina, aminoglicosídeos, fenitoína, heparina e NPT de UTIN.
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — Calculadora de dosagem pediátrica baseada em peso (mg e mL) do lado do cliente com dependência zero e baseada nas diretrizes da NZF.
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — Simulador de treinamento interativo de UTI CRRT com monitoramento de fração de filtração em tempo real e calculadora integrada de dosagem de medicamentos.
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — Aplicativo da web completo para suporte à decisão clínica, agrupando calculadoras de dosagem de peso ajustada para rim e taxa de infusão intravenosa.
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — Sistema de triagem automática de prescrição clínica (PASS) de código aberto com alertas em camadas e verificações DDI.
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — Coleção de aproximadamente 24 ferramentas de farmácia clínica baseadas em navegador para farmacêuticos japoneses, incluindo calculadoras de dosagem renal.
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — Cálculo automatizado de doses equivalentes de medicamentos psicotrópicos usando padrões psiquiátricos japoneses.
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — SPA do lado do cliente para cálculos farmacocinéticos biexponenciais e comparações de curvas multi-regimes Plotly.
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — Referência bilíngue da medicina egípcia com doses pediátricas e ferramentas de interação medicamentosa.
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — Aplicativo de ensino de cuidados intensivos para comparar estimativas de função renal e explorar ajustes de dose renal para medicamentos selecionados.

<a name="section-7-4"></a>

### 7.4 Anestesia por TCI, tratamento de sobredose de opioides e PK/PD glicose-insulina

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — Biblioteca Python de código aberto para modelagem TIVA/TCI PK/PD (Schnider, Marsh, Minto, Eleveld, Gepts) e fórmulas LBM.
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — PWA off-line simulando TCI/TIVA para propofol e remifentanil com modelagem de interação dual-droga PD.
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — Simulador PK/PD de anestesia multidrogas (BIS, MAP, débito cardíaco) servindo como referência para controle de circuito fechado/RL.
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — Simulador abrangente de resposta do paciente TIVA, modelando 4 medicamentos, bombas TCI, estresse cirúrgico e dinâmica de fluidos.
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — Implementa algoritmos de taxa de infusão TCI e atualização bayesiana de circuito fechado para propofol e remifentanil PK/PD.
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — Simulador PK multicompartimento Python computando taxas de infusão da bomba TCI e curvas de plasma versus local de efeito.
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — Simulador anestésico PK/PD e TCI de 3 compartimentos baseado em navegador offline com bandas de variabilidade e previsão de BIS.
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — PWA offline simulando PK de rocurônio e bloqueio neuromuscular (TOF) em 5 modelos clínicos validados.
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — Simulador TCI do local de efeito para remimazolam implementando o modelo Masui (2022) PK com exportação CSV.
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Simulador interativo de TCI no local do efeito de propofol construído na estrutura PK/PD Eleveld (2018).
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — Demonstração interativa de simulação farmacocinética de infusão FastAPI + Svelte IV ("Dr. Dosis") com visualização da bomba.
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — Modelo mecanístico de PK/PD da FDA dos EUA simulando depressão respiratória induzida por opióides e regimes de resgate de naloxona.
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — Biblioteca C# e API analisando sinais de prescrição de texto livre para calcular equivalentes diários máximos de miligramas de morfina (MME).
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — Implementação em Python do simulador PK/PD de glicose-insulina para diabetes tipo 1 UVA/Padova aprovado pela FDA.
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — Simula a dinâmica metabólica da glicose-insulina humana e a PK da insulina para testes de pâncreas artificial em circuito fechado.
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — Identificação e previsão personalizada de parâmetros PK/PD de glicose-insulina UVA/Padova a partir de CGM e registros de bomba.
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — Simulador de ensino acoplando propofol e remifentanil PK/PD a um modelo de circulação Windkessel para visualizar a pressão arterial e o BIS durante a indução anestésica.
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — Simulador de pesquisa Remimazolam TCI implementando o modelo Eleveld, incluindo BIS previsto, MOAA/S e efeitos de metabólito ativo.

<a name="section-7-5"></a>

### 7.5 Acompanhamento multicompartimental e calibração dinâmica

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — Rastreador PK de privacidade com 4 estimadores de calibração de nível sanguíneo (MAP, EKF, OU-Kalman) e integração MCP.
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — Mecanismo Swift PK nativo implementando cinética de depósito bifásico de 3 compartimentos e modelos de absorção de múltiplas rotas.
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — Rastreador Web PK com suporte para cinética de flip-flop, absorção em cascata de 3 compartimentos e calibração Bayesiana/EKF.
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — Simulador web local multilíngue para curvas de concentração-tempo de 3 compartimentos em tempo real e visualização de AUC.
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — Kit de ferramentas off-line Flutter multiplataforma com simulação de curva PK de superposição de vários compartimentos e cronograma de dosagem.
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — Simulador de navegador do lado do cliente para PK de estradiol de 3 compartimentos e inferência bayesiana sob regimes de dosagem arbitrários.
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — Simulador de desktop do Windows para perfis de concentração-tempo sob diferentes cronogramas e formulações de dosagem de hormônios e peptídeos.
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — Cadernos exploratórios que combinam sinais vestíveis e farmacocinética simplificada de glicocorticóides para estimar a incompatibilidade entre a demanda fisiológica e a exposição a medicamentos.

---

<a name="section-8"></a>

## 8. PBPK, IVIVE, interações medicamentosas e populações especiais

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — Plataforma de modelagem PBPK de corpo inteiro de código aberto com fisiologia adulta, pediátrica e de populações especiais.
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — Biossimulação multiescala e ferramenta mecanística QSP/PBPK complementando o PK-Sim para redes de reação personalizadas.
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — Mecanismo computacional central, estruturas de dados e kernel de simulação compartilhados por todo o OSP Suite.
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — Interface R programática para simulações em lote PK-Sim/MoBi sem cabeça, varreduras de parâmetros e relatórios.
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — Interface programática MATLAB para simulação em lote e identificação de parâmetros de modelos PK-Sim e MoBi.
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — Automatiza fluxos de trabalho de qualificação padronizados, diagnósticos e relatórios regulatórios para modelos OSP PBPK/QSP.
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — Estimativa de parâmetros programáticos, otimização e análise de incerteza para modelos PK-Sim e MoBi.
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — Estrutura de visualização R orientada a objetos (`tlf`) para tabelas padronizadas, listagens e números de qualificação.
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — Pacote de utilitários compartilhados que fornece validação, verificação de tipo e rotinas auxiliares em pacotes OSP R.
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — Biblioteca revisada por pares de modelos qualificados de substâncias PBPK de código aberto e relatórios de avaliação.
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — Repositório centralizado com compilação automática de relatórios de qualificação PBPK em toda a plataforma (DDIs, pediatria, transportadores).
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — Plano de qualificação PBPK de nível regulatório e conjuntos de dados que avaliam interações medicamentosas mediadas pelo CYP3A4.
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — Pacote formal de qualificação OSP que valida o dimensionamento pediátrico e a ontogenia da enzima CYP3A4 de bebês a adolescentes.
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — Modelo PBPK de corpo inteiro e relatório de avaliação para vancomicina com foco na depuração renal mediada pela TFG.
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — Modelo PBPK validado de corpo inteiro de voriconazol que captura o metabolismo não linear e os efeitos do CYP2C19/CYP3A4.
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — Modelagem PBPK de corpo inteiro de interações medicamentosas-genes clinicamente críticas entre voriconazol e tacrolimus.
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — Estrutura PBPK para gravidez de corpo inteiro incorporando fisiologia gestacional e transferência placentária materno-fetal.
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — Lactação Blocos de construção PBPK para simular a transferência de medicamentos para o leite materno e a exposição sistêmica infantil.
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — Repositório de modelos PBPK e DDI/DDGI revisado por pares, mantido pela Saarland University.
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — Integra a estimativa de parâmetros SAEM NLME com modelos PBPK/QSP de corpo inteiro do OSP Suite.
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Pacote de fluxo de trabalho R padronizado que gerencia projetos PBPK/QSP do OSP Suite de vários cenários por meio de modelos do Excel.
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Scripts oficiais Certara R para controlar programaticamente o Simcyp Simulator e analisar saídas PBPK.
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — Fluxo de trabalho R de alto rendimento (`SimRFlow`) consultando propriedades ChEMBL/PubChem para execuções em lote do Simcyp PBPK.
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — Pacote de toxicocinética de alto rendimento (`httk`) para modelagem genérica de PBPK, coeficientes de partição e IVIVE.
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — Plataforma Shiny interativa (`PLETHEM`) integrando `httk` e `deSolve` para PBPK de alto rendimento, IVIVE e dosimetria reversa.
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — Implementa e compara métodos de coeficiente de partição de tecido ($K_p$) (Rodgers & Rowland, Berezhkovskiy, etc.) em `mrgsolve`.
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — Repositório de workshop que fornece modelos de código `mrgsolve` práticos e estudos de caso para PBPK e QSP de corpo inteiro.
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — Código complementar para modelagem `mrgsolve` PBPK/QSP, incluindo scripts de cálculo transparentes de Poulin & Theil $K_p$.
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Fluxos de trabalho de modelagem PBPK hierárquica bayesiana de código aberto usando Julia (Turing.jl), Stan/Torsten e R.
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — Modelo PBPK de corpo inteiro de código aberto (PBPKedu) escrito de forma transparente em `rxode2`.
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — Simulação Python e estrutura de relatórios construída em `libRoadRunner` para modelos SBML PBPK reproduzíveis.
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — Modelo SBML PBPK de corpo inteiro de glimepirida modelando explicitamente comprometimento renal, cirrose e genética do CYP2C9.
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — Modelo acoplado PBPK/PD SBML de dapagliflozina avaliando comprometimento hepatorrenal e excreção urinária de glicose.
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — Modelo PBPK oral Dual Python/R que captura o metabolismo hepático de primeira passagem e a sensibilidade de ligação às proteínas ($f_u$).
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — Fluxo de trabalho oficial do MathWorks conectando descritores Python/RDKit com MATLAB SimBiology para simulação de absorção oral.
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — Modelo PBPK de corpo inteiro MATLAB SimBiology/SBML para radiofármacos direcionados ao PSMA.
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — Ferramenta de modelagem fisiológica/PBPK baseada em R acadêmica para simular DDIs metabólicos e de transportadores.
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — Análise de sensibilidade global com reconhecimento de correlação para modelos PK-Sim e MoBi, incluindo pontos finais escalares de PK e perfis completos de concentração-tempo.
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — Constrói modelos modulares de PBPK/PD de corpo inteiro em SBML combinando fisiologia compartilhada com componentes específicos de compostos.
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — Fluxo de trabalho de PBBM oral conectando avaliação de solubilidade, modelos de dissolução in vitro e simulação de PBPK, com um exemplo de vericiguat.

---

<a name="section-9"></a>

## 9. Medicamentos biológicos, TMDD, ADC, CAR-T, imunogenicidade e QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Modelos PBPK de corpo inteiro biológicos/mAb inovadores com reciclagem de FcRn e vasos linfáticos em Julia e R.
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — Modelo PBPK de corpo inteiro para o conjugado anticorpo-droga (ADC) BAY-794620 que captura a disposição macromolecular.
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — Modelagem mecanística de critérios de ligação, PK, identificabilidade e controle ideal para engajadores de células T biespecíficos (TCEs).
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — Modelo PBPK multiescala para terapia de câncer BiTE codificada por mRNA, capturando tráfego, tradução e PK de anticorpos.
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — Estrutura SimBiology PBPK para entrega de nanopartículas lipídicas (LNP) e terapêutica de anticorpos codificados por mRNA.
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — Plataforma de descoberta de circRNA de amostras pequenas apresentando o primeiro modelo mecanístico de circRNA PK de 6 compartimentos (RNACTM).
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — Simulador PDE acoplado 3D espaçotemporal modelando exaustão CAR-T, escape de antígeno e hipóxia em tumores sólidos.
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — Pipeline ODE Pure-Python para cinética de morte do alvo efetor CAR-T, exaustão de células T e previsão de resposta.
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — Modelagem de plataforma baseada em agente de alto desempenho, tráfego CAR-T, infiltração e morte de organoides tumorais.
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — Ferramenta mecanística da FDA dos EUA que prevê a proliferação de células T ex vivo e a imunogenicidade do MHC-II/risco de ADA para produtos biológicos.
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — Coleção Julia de código aberto reconstruindo e validando modelos de cinética celular PK/PD, QSP e CAR-T publicados.
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — Caixa de ferramentas BMS MATLAB padronizando fluxos de trabalho SimBiology QSP, análise de sensibilidade global e calibração VPop.
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — Aplicativo GUI Genentech SimBiology que permite calibração reproduzível de modelo QSP, geração de população virtual e diagnóstico.
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — Estrutura de população virtual Pfizer QSP com amostragem Metropolis-Hastings e calibração longitudinal de eficácia oncológica.
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — Plataforma QSP de imuno-oncologia mecanística em multiescala que modela interações tumor-imunes e terapias de checkpoint.
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — Biblioteca de solucionadores ODE rígidos acelerados por GPU da NVIDIA BioNeMo para simulações QSP VPop ultrarrápidas e em grande escala.
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — Rede de reação simbólica DSL compilando modelos QSP mecanísticos em solucionadores ODE/SDE/jump de alto desempenho.
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — Estrutura Python baseada em regras para sinalização bioquímica modular e modelos QSP gerando redes de reação e EDOs.
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — Biologia de sistemas Python e ambiente QSP combinando definições de modelo Antimony com simulação libRoadRunner SBML.
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — Simulador de caminho complexo de código aberto que suporta simulação determinística/estocástica e estimativa de parâmetros para SBML QSP.
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — Compilador COSBI e Universidade de Trento traduzindo modelos científicos MATLAB para C otimizado para simulações QSP repetidas.

---

<a name="section-10"></a>

## 10. IA, ML, SciML e RL em farmacologia clínica e farmacometria

<a name="section-10-1"></a>

### 10.1 Agentes LLM, MCP, RAG e extração de conhecimento

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — Plataforma agente de código aberto que expõe funções farmacométricas R como APIs REST e um servidor MCP para LLMs.
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — Integra o Claude Code em fluxos de trabalho farmacométricos para análise e scripts de farmacocinética populacional orientados por IA.
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — Servidor MCP para RStudio IDE permitindo que agentes LLM executem scripts farmacométricos R e capturem gráficos de diagnóstico.
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — Biblioteca com curadoria de fluxos de controle NONMEM PopPK/PD co-desenvolvidos e depurados com LLMs como referência de codificação.
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — Conjunto de agentes LLM de código aberto (incluindo Talk2BioModels) para consultar e simular modelos de farmacologia de sistemas.
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — Servidor MCP conectando agentes LLM diretamente aos rótulos de medicamentos openFDA, FAERS, Orange Book e Purple Book.
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — Assistente RAG local indexando documentação técnica PK-Sim e MoBi e blocos de construção para solução de problemas de PBPK.
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — Servidor Python MCP padrão envolvendo algoritmos PK de vários compartimentos para registro de dose de agente de IA e consultas.
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Plugin Claude Code auxiliando farmacologistas clínicos na elaboração de protocolos de Fase 1 (FIH, SAD/MAD, DDI) e TCLEs.
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — Tempo de execução RAG agente LangGraph para DDI baseado em evidências, farmacogenômica (PGx), ADR e inteligência de rótulo da FDA.
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — Pipelines para extração de conhecimento, ajuste fino de LLM e benchmarking para previsão de interação medicamentosa (DDI).
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — Aplicativo RAG híbrido que analisa rótulos oficiais de medicamentos da FDA e faz referência cruzada de sinais FAERS para perguntas e respostas de segurança clínica.
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — Autonomous LangGraph + ChromaDB agentic RAG com referência cruzada de rótulos FDA, PubMed e diretrizes para consultas DDI.
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — Sistema LLM multiagente aprimorado por RAG da Genentech que consulta bases de conhecimento biomédico para raciocínio de propriedades moleculares.
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — Classificador de texto binário NLP/ML que rastreia automaticamente a literatura biomédica para estudos de parâmetros PK in vivo.
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — Analisa arquivos XML oficiais do pacote PMDA japonês para extrair parâmetros PK e traçar curvas de concentração estimadas.
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — Pipeline de mineração de texto assistido por LLM que padroniza dados PK de múltiplas fontes (> 1.000 medicamentos) com modelos de previsão de meia-vida.
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — API REST de farmacovigilância que fornece verificação de prescrição e análise de interação medicamentosa PK.
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — LLM biomédico multimodal e estrutura de agente com previsão ADMET integrada e ferramentas de análise DDI.
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — Agente de design de medicamentos em linguagem natural que integra ADMET-AI para triagem de depuração, absorção, metabolismo e toxicidade.
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — Normaliza nomes de medicamentos com RxNorm e extrai evidências de interação de rótulos de medicamentos da FDA, com [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/).
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — Projeto de ensino da Universidade de Bari que combina características da ontologia ChEBI e florestas aleatórias para classificar a gravidade da interação medicamentosa.

<a name="section-10-2"></a>

### 10.2 PINN, EDO neurais, UDE e SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Aplica ODEs neurais à previsão clínica de farmacocinética em regimes de dosagem inéditos, comparados com NLME e LSTM.
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — Base de código ODE neural para previsão longitudinal de concentração-tempo de PK com covariáveis ​​​​do paciente.
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — Estrutura Neural ODE interpretável com pesos pré-treinados para previsão de curva PK generalizada baseada em dados.
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — Pipeline PMx de população ponta a ponta combinando transformadores, ODEs neurais e efeitos aleatórios VAE com VPCs.
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — Modelos de compartimentos profundos combinando restrições de EDO compartimentais com redes neurais para aprendizagem covariável.
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — Workshop oficial do PAGE demonstrando DeepPumas (DeepNLME) incorporando ODEs neurais e UDEs em modelos PopPK/PD.
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — Repositório Fraunhofer SCAI comparando SciML com PopPK mecanístico e ML clássico para previsão de PK oncológica.
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — Redes Neurais Informadas por Modelo de Compartimento (PINNs/fPINNs) capturando difusão anômala e PK/PD variável no tempo.
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — Referência de rede neural informada por física compartimental aberta e reprodutível (CMT-PINN) em dados públicos de PK in vivo.
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — Acelera a calibração da população virtual QSP acoplando a inferência NLME com modelos substitutos de ML.

<a name="section-10-3"></a>

### 10.3 RL e aprendizado profundo para dosagem de precisão e TDM

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — RL profundo offline (`smdbcq`) treinado em dados do ensaio COMBINE-AF para otimizar a dosagem sequencial de varfarina.
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — Bandido multi-armado contextual (Linear-UCB) RL para dosagem individualizada de varfarina com características clínicas e genotípicas.
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — Scripts de aprendizado de máquina que preveem doses estáveis ​​de manutenção de varfarina usando covariáveis ​​farmacogenéticas e clínicas.
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — Integra PBPK populacional com aprendizado de reforço para otimizar a dosagem de benazepril em coortes com insuficiência renal.
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — Acopla um simulador 3D de PDE tumoral com Gymnasium/SB3 para RL profundo guiado pela física de dosagem de quimioterapia personalizada.
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — Rede neural recorrente (PK-RNN-V) aproveitando registros longitudinais de dosagem/laboratório de EHR para previsão de TDM de vancomicina.
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — RNN autorregressivo híbrido + cabeça PK mecanística de 2 compartimentos (PKRNN-2CM) para previsão interpretável de vancomicina.
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — Pipeline de ML com explicabilidade SHAP prevendo doses iniciais de vancomicina para atingir a AUC alvo (400–600 mg·h/L).
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — Pipeline LSTM de atenção/reconhecimento de tempo de ponta a ponta com aumento de dados sintéticos para previsão de vale de tacrolimus.
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — Pipeline modular de aprendizado profundo GRU e aplicativo Streamlit para previsão de tacrolimus e ajustes de dose.
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — A previsão recorrente da rede neural ativou trajetórias de tempo de tromboplastina parcial (aPTT) durante a terapia com heparina intravenosa.
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — Código complementar de papel comparando abordagens de aprendizado de máquina e um nomograma Pmetrics para estimar uma dose inicial de daptomicina.

<a name="section-10-4"></a>

### 10.4 Farmacometria automatizada, covariáveis por ML e dados sintéticos

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — Automatiza a seleção estrutural e covariável NONMEM/NLME PopPK/PD usando GA, RF, GBRT, processos gaussianos e PSO.
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — Estrutura CPT:PSP AutoML da Genentech que simplifica a modelagem e a interpretabilidade ponta a ponta para farmacologia clínica.
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — Aplica valores SHAP a modelos de ML para inferir formas funcionais matemáticas ideais de covariáveis ​​de pacientes na modelagem PK.
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — Usa seleção de recursos neurais Stochastic Gates diferenciáveis ​​para automatizar e acelerar a triagem de covariáveis ​​PopPK.
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — Protótipo de regressão simbólica neural para descoberta automatizada de estrutura de covariáveis ​​​​farmacométricas.
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — Compara ML com PMx/GWAS tradicional para imputação e seleção de covariáveis ​​​​SNP de alta dimensão em PopPK.
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — Avalia geradores sintéticos de dados de pacientes que preservam a privacidade (Avatar, VAE, CTGAN) para coortes de farmacologia clínica.

<a name="section-10-5"></a>

### 10.5 Predição de PK humana e ADME por ML/DL

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — Estrutura de aprendizagem profunda da Novartis prevendo perfis completos de concentração plasmática-tempo e PK compartimental do SMILES.
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — Pipeline de ML de dois estágios que combina descritores químicos e PK animal prevista para prever CL, Vdss, t1/2 e fu humanos.
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — Plataforma GNN baseada em Chemprop treinada em benchmarks TDC prevendo mais de 40 propriedades ADMET e PK em escala.
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — Estrutura multimodal de aprendizagem profunda com atenção cruzada de subestrutura prevendo PK oral humana (CL/F, Vz/F, t1/2, AUC, F).
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — Combina GNNs (Chemprop/D-MPNN) e ensemble ML com fluxos de trabalho PBPK para prever PK de pequenas moléculas humanas.
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — Árvores de decisão intensificadas por gradiente prevendo parâmetros de PK IV humana (CL, Vd, t1/2, MRT, fu) de 1.352 compostos.
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — Enriquece modelos de base molecular por meio de aprendizado multitarefa sequencial guiado por ADME PK.
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — Integra PBPK/TMDD mínimo com classificadores de ML baseados em árvore para avaliar a farmacologia alvo inicial do mAb e a viabilidade de PK/PD.
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — Estrutura de modelagem PBPK assistida por IA que prevê a entrega de tumores de nanopartículas e a farmacocinética dos tecidos.
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — Código de referência industrial e conjuntos de dados da Biogen para validação prospectiva de ML/DL em endpoints ADME in vitro.
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — Arquiteturas e pipelines escalonáveis ​​de ML de ciência aberta para previsão reproduzível de endpoints ADMET e DMPK.
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — GNN multitarefa treinado em ChEMBL prevendo inibição em 5 isoformas principais do CYP450 para triagem de responsabilidade DDI.
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Integra o conjunto de dados de PK humana IV do Lombardo com pipelines de modelagem QSP/PK para design generativo de medicamentos.
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — Cadernos de pesquisa da Universidade de Ciências Médicas Shahid Beheshti estimando a fração não ligada do plasma a partir de descritores moleculares e impressões digitais.

---

<a name="section-11"></a>

## 11. Dados abertos de PK clínica, bancos de testes e diretórios

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — Banco de dados farmacocinético aberto FAIR (PK-DB) com curadoria de curvas farmacocinéticas clínicas, genótipos e comprometimento de órgãos via API.
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — Perfis clínicos de concentração-tempo de PK digitalizados e curadoria e conjuntos de dados DDI da literatura para qualificação PBPK.
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — Benchmark padrão e conjuntos de dados PopPK/PD tutoriais (bolus/infusão de 1 e 2 compartimentos) para `nlmixr2`/`rxode2`.
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — Conjuntos de dados farmacocinéticos e farmacodinâmicos selecionados e prontos para uso para benchmarking e educação da M&S.
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — Conjuntos de dados de PK de dose única/múltipla reais e simulados estruturados para validar implementações de software NCA e PK.
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — Conjuntos de dados de benchmark ADME/PK padronizados e prontos para IA (CL, t1/2, Caco-2, PPB, CYP) com divisões de andaime e tabelas de classificação.
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — Conjunto de benchmark de propriedade ADMET e PK limpo e extraído por LLM, cobrindo absorção, PPB, BBB, CYP e liberação.
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — Diretório mantido pelo ISoP de programas universitários de farmacometria, periódicos, conferências, tutoriais e livros didáticos.
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — Lista da comunidade com curadoria de artigos, ferramentas e recursos de IA/ML para farmacometria, PBPK e QSP.

---

<a name="section-12"></a>

## 12. Livros abertos e oficinas multilíngues

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — Tutorial aberto oficial do PumasAI cobrindo preparação clínica de PK, NCA alinhado ao FDA/EMA e fluxos de trabalho de dados contínuos em Julia.
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — Livro didático coreano de código aberto que ensina avaliação prática de NCA e bioequivalência em R.
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — Código educacional que demonstra algoritmos de estimativa NLME (FO/FOCE/FOCE-I) conectando R e NONMEM.
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — Repositório complementar para Farmacocinética com R com scripts reproduzíveis e um aplicativo vancomicina TDM Shiny.
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — Repositório complementar para Farmacometria com NONMEM e R com fluxos de controle NONMEM verificados e código R.
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — Workshop de farmacometria para iniciantes PIPET cobrindo codificação NONMEM, preparação de conjunto de dados, covariáveis ​​e ligação PK-PD.
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — Livro aberto explicando ADME, depuração, distribuição, NCA e farmacocinética compartimental para desenvolvimento de medicamentos.
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — Compilação baseada na Web das diretrizes regulatórias e práticas de validação da farmacocinética populacional do MFDS da Coreia.
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Projetos Capstone demonstrando como transformar modelos mecanísticos QSP ODE em painéis R Shiny interativos.
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — Curso Jupyter Notebook interativo de nível universitário cobrindo PK compartimental, PBPK e otimização de dosagem.
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — Tutoriais R estruturados para farmácia clínica e análise de dados farmacométricos da Saarland University.
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — Aplicativo web educacional em francês para aprender e calcular conceitos fundamentais de farmacocinética.
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — Livro didático REA português que cobre matemática farmacêutica, diluição, bioequivalência e farmacocinética computacional.
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — Cursos da ENSAI com materiais franceses e exemplos trabalhados de modelagem PK/PD de efeitos mistos não lineares.
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Livro de exercícios de equações diferenciais em espanhol com um exercício de dosagem farmacocinética trabalhado em Julia.
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — Simulador de ensino interativo de compartimento único comparando dosagem oral e em bolus IV, doses repetidas e variabilidade interindividual.
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — Aplicativo educacional Shiny da Saarland University para simulações farmacocinéticas simples.
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — Workshop japonês `nlmixr2` e `rxode2` cobrindo seleção de compartimentos, covariáveis ​​e diagnóstico com dados simulados de PK de anticorpos monoclonais.
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — Simulador Shiny educacional bilíngue para PK linear de um compartimento.
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Simulador bilíngue de ensino de contraste por TC usando o modelo compartimental de corpo inteiro Bae para traçar curvas de realce vascular e de órgãos.
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — Simulador de pesquisa e ensino de língua russa com componente PK para absorção, eliminação e rastreamento de concentração.

---

## Aviso de responsabilidade

Este diretório é uma seleção pessoal e independente de repositórios públicos de código aberto no GitHub, para fins informativos e educacionais. As escolhas e opiniões são do autor e não representam seu empregador ou instituições às quais esteja vinculado. A inclusão de um repositório não implica endosso, validação ou recomendação de software, fornecedor ou método de dosagem clínica, nem constitui orientação médica ou regulatória. Cabe aos usuários verificar a licença, o status de validação e a conformidade regulatória antes de usar cada recurso.
