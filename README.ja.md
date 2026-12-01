# 臨床薬物動態とファーマコメトリクスのリソース集（ClinPharm・PMx）

[English](README.md) | [简体中文](README.zh-CN.md) | [Français](README.fr.md) | [Español](README.es.md) | [Português](README.pt.md) | [Italiano](README.it.md) | [Deutsch](README.de.md) | [Русский](README.ru.md) | **日本語** | [العربية](README.ar.md) | [فارسی](README.fa.md)

> 臨床薬物動態、ファーマコメトリクス、および両分野への AI 応用を扱う、**GitHub のオープンソースリポジトリ 370 件**の多言語ディレクトリです。ツール、研究コード、データセット、教材を掲載しています。

各プロジェクトの説明には機械翻訳を使用しています。

---

## 目次

- [1. ワークフロー、エディター、オーケストレーション](#section-1)
- [2. オープンソースの NLME・常微分方程式エンジン](#section-2)
- [3. データ準備、CDISC、品質管理](#section-3)
- [4. ノンコンパートメント解析、生物学的同等性、IVIVC、溶出](#section-4)
- [5. モデル診断、可視化、レポート自動化](#section-5)
- [6. 規制対応の臨床薬理、C-QTc、用量探索、曝露反応解析、FIH](#section-6)
- [7. モデルに基づく精密投与（MIPD）、TDM、抗菌薬の PTA、TCI](#section-7)
  - [7.1 汎用 MIPD エンジンと検証](#section-7-1)
  - [7.2 抗菌薬の PK/PD、PTA/CFR、TDM](#section-7-2)
  - [7.3 免疫抑制薬、治療域の狭い薬剤、院内計算ツール](#section-7-3)
  - [7.4 麻酔の TCI、オピオイド過量投与への対応、グルコース・インスリンの PK/PD](#section-7-4)
  - [7.5 多コンパートメント追跡と動的キャリブレーション](#section-7-5)
- [8. PBPK、IVIVE、薬物相互作用、特殊集団](#section-8)
- [9. バイオ医薬品、TMDD、ADC、CAR-T、免疫原性、QSP](#section-9)
- [10. 臨床薬理・ファーマコメトリクスにおける AI、ML、SciML、RL](#section-10)
  - [10.1 LLM エージェント、MCP、RAG、知識抽出](#section-10-1)
  - [10.2 PINN、ニューラル常微分方程式、UDE、SciML](#section-10-2)
  - [10.3 精密投与と TDM に向けた強化学習・深層学習](#section-10-3)
  - [10.4 ファーマコメトリクス自動化、ML による共変量解析、合成データ](#section-10-4)
  - [10.5 ML/DL によるヒト PK・ADME 予測](#section-10-5)
- [11. オープンな臨床 PK データ、ベンチマーク、リソース集](#section-11)
- [12. 多言語の公開教材とワークショップ](#section-12)

---

<a name="section-1"></a>

## 1. ワークフロー、エディター、オーケストレーション

- [UUPharmacometrics/PsN](https://github.com/UUPharmacometrics/PsN) `(Perl)` — NONMEM ワークフロー (ブートストラップ、SCM、VPC、SIR) を自動化するコア CLI ツールキット。
- [metrumresearchgroup/bbi](https://github.com/metrumresearchgroup/bbi) `(Go)` — NONMEM 実行 (ローカル、Slurm、SGE) 用のクロスプラットフォーム、スケジューラに依存しない CLI 実行エンジン。
- [metrumresearchgroup/bbr](https://github.com/metrumresearchgroup/bbr) `(R)` — NONMEM 実行管理、モデル祖先追跡、および再現可能な実行ログ用の R パッケージ。
- [metrumresearchgroup/bbr.bayes](https://github.com/metrumresearchgroup/bbr.bayes) `(R)` — `bbr` を拡張して、Stan と NONMEM を使用してベイズ薬理モデルを管理、実行、要約します。
- [metrumresearchgroup/nmrec](https://github.com/metrumresearchgroup/nmrec) `(R)` — NONMEM 制御ストリームをプログラムで読み取り、編集するための低レベルの R パーサーおよびシリアライザー。
- [metrumresearchgroup/mrgvalidate](https://github.com/metrumresearchgroup/mrgvalidate) `(R)` — R パッケージの規制ソフトウェア検証文書 (計画、トレーサビリティ マトリックス、テストの概要) を自動化します。
- [metrumresearchgroup/pkgr](https://github.com/metrumresearchgroup/pkgr) `(Go)` — 再現可能な分離された R パッケージ環境をインストールおよび管理するための CLI 依存関係マネージャー。
- [NMautoverse/NMsim](https://github.com/NMautoverse/NMsim) `(R)` — 手動で編集することなく、既存の推定制御ストリームから直接 NONMEM シミュレーションを実行するシームレスな R インターフェイス。
- [nlmixr2/babelmixr2](https://github.com/nlmixr2/babelmixr2) `(R)` — `nlmixr2`/`rxode2` モデルを NONMEM、Monolix、PKNCA、および PopED に変換するクロスエンジン ブリッジ。
- [nlmixr2/nonmem2rx](https://github.com/nlmixr2/nonmem2rx) `(R/C)` — NONMEM 制御ストリームを解析して変換し、`rxode2` または `nlmixr2` モデルに出力します。
- [nlmixr2/monolix2rx](https://github.com/nlmixr2/monolix2rx) `(R/C)` — Monolix `.mlxtran` モデルと結果をインポートし、`rxode2`/`nlmixr2` オブジェクトに変換します。
- [UUPharmacometrics/assemblerr](https://github.com/UUPharmacometrics/assemblerr) `(R)` — R ビルディング ブロックからプログラムで薬理モデルを構築し、NONMEM 制御ストリームにコンパイルします。
- [certara/R-Certara](https://github.com/certara/R-Certara) `(R)` — Certara のオープンソース薬理分析 R パッケージと Shiny アプリを統合するメタパッケージとインストーラー。
- [certara/R-RsNLME-Examples](https://github.com/certara/R-RsNLME-Examples) `(R)` — Phoenix NLME 推定エンジンを実行するためのスクリプト可能な Tidyverse スタイルの R インターフェイス。
- [MarcLavielle/Rsmlx](https://github.com/MarcLavielle/Rsmlx) `(R)` — Monolix モデルの構築、統計的共変量検索、R からの収束評価を自動化します。
- [tsahota/NMproject](https://github.com/tsahota/NMproject) `(R)` — RStudio を、パイプされたワークフローを備えた統合されたスクリプトベースの NONMEM モデル開発環境に変えます。
- [dpastoor/nonmemutils](https://github.com/dpastoor/nonmemutils) `(Go)` — NONMEM `.lst` 出力ファイルを解析し、実行送信を管理するための Fast Go CLI ユーティリティ。
- [Robterheine/nmgui2](https://github.com/Robterheine/nmgui2) `(Python/PyQt6)` — NONMEM + PsN ワークフローを参照、比較、実行するためのクロスプラットフォーム PyQt6 デスクトップ GUI (Pirana の代替)。
- [a2-ai/slurmtools](https://github.com/a2-ai/slurmtools) `(R)` — Slurm HPC ジョブを R から直接送信、監視、管理するための R ユーティリティ。
- [billdenney/Pharmacometrics-Docker](https://github.com/billdenney/Pharmacometrics-Docker) `(Docker)` — 再現可能なマルチバージョン NONMEM および PsN デプロイメント用のコミュニティ Dockerfile。
- [kinginsun/nonmem](https://github.com/kinginsun/nonmem) `(Docker/Shell)` — NONMEM、PsN、および MPICH 並列実行用のクロスプラットフォーム Docker セットアップおよびラッパー スクリプト。
- [FelicienLL/runnonmem](https://github.com/FelicienLL/runnonmem) `(R)` — R スクリプトから直接 NONMEM を呼び出すための軽量の R ラッパー。
- [s0521/nonmem_cn](https://github.com/s0521/nonmem_cn) `(TS | Chinese)` — 構文強調表示、スニペット、バイリンガル CN/EN ツールチップを備えた NONMEM 制御ファイル用の VS Code 拡張機能。
- [vrognas/vrognas-nmtran](https://github.com/vrognas/vrognas-nmtran) `(TS)` — NMTRAN/NONMEM の言語インテリジェンス、診断、ホバー ドキュメントを提供する VS Code 拡張機能。
- [UUPharmacometrics/vim-nonmem](https://github.com/UUPharmacometrics/vim-nonmem) `(Vim)` — NONMEM 制御ストリームを編集するための専用の Vim/Neovim 構文強調表示プラグイン。
- [nmusers/nm-mode](https://github.com/nmusers/nm-mode) `(Emacs Lisp)` — NONMEM の構文強調表示と編集サポートを提供するミニマリスト Emacs メジャー モード。
- [TingjieGuo/MINGA](https://github.com/TingjieGuo/MINGA) `(Hugo/Shell | Chinese)` — NONMEM、PsN、Pirana、および R PMx ツール用の中国語のインストール ガイドとシェル スクリプト。
- [Slow-Walker66/PPK-workbench-assistance-demo](https://github.com/Slow-Walker66/PPK-workbench-assistance-demo) `(TS | CN/EN)` — モデル系統、診断、レポート機能を備えた、NONMEM+PsN 用のローカル ファーストの PopPK ワークベンチ (Pirana の代替)。
- [nskoch/nmtree](https://github.com/nskoch/nmtree) `(R/Shiny | French)` — 制御ストリームの作成、実行管理、診断プロット、VPC、およびレポート用のフランス語の NONMEM ワークベンチ。
- [Clinical-Pharmacy-Saarland-University/nmrunner](https://github.com/Clinical-Pharmacy-Saarland-University/nmrunner) `(R | Germany)` — Windows および Linux 上で NONMEM を起動し、実行結果を取得するための Saarland University R パッケージ。

---

<a name="section-2"></a>

## 2. オープンソースの NLME・常微分方程式エンジン

- [nlmixr2/nlmixr2](https://github.com/nlmixr2/nlmixr2) `(R/C++)` — 集団 PK/PD NLME モデリング用のオープンソース R フレームワーク (FOCE-I、SAEM、nlme)。
- [nlmixr2/rxode2](https://github.com/nlmixr2/rxode2) `(R/C/C++)` — 高速 C でコンパイルされた ODE ソルバーおよび NONMEM スタイルのイベント テーブルを備えた臨床試験シミュレーター。
- [nlmixr2/nlmixr2lib](https://github.com/nlmixr2/nlmixr2lib) `(R)` — `nlmixr2` および `rxode2` の公開済み臨床 PopPK/PD および生物製剤/TMDD モデルの厳選されたライブラリ。
- [nlmixr2/nlmixr2extra](https://github.com/nlmixr2/nlmixr2extra) `(R)` — ブートストラップ、段階的な共変量選択、および事前条件付き近似を `nlmixr2` に追加します。
- [nlmixr2/lotri](https://github.com/nlmixr2/lotri) `(R/C)` — `nlmixr2` と `rxode2` で下三角ブロック共分散行列 (IIV/IOV) を指定するための簡潔な DSL。
- [metrumresearchgroup/mrgsolve](https://github.com/metrumresearchgroup/mrgsolve) `(R/C++)` — PopPK/PBPK/QSP 用の NONMEM にインスピレーションを受けた構文を備えた、R での高速 C++ コンパイル階層 ODE シミュレーター。
- [mrgsolve/depot](https://github.com/mrgsolve/depot) `(R/C++)` — TMDD および PBPK モデルを含む、すぐに実行できる `mrgsolve` ODE テンプレートの公式コンパニオン リポジトリ。
- [kylebaron/mrgsim.parallel](https://github.com/kylebaron/mrgsim.parallel) `(R)` — `parallel` または `future` を使用したチャンク並列実行により、大規模な `mrgsolve` シミュレーションを高速化します。
- [metrumresearchgroup/mrgsim.ds](https://github.com/metrumresearchgroup/mrgsim.ds) `(R)` — `mrgsolve` シミュレーション出力を Apache Arrow データセットに保存して、大規模なメモリ オーバーヘッドを削減します。
- [InsightRX/PKPDsim](https://github.com/InsightRX/PKPDsim) `(R/C++)` — 臨床精度の投与に合わせて調整されたコンパイルされた C++ ODE および分析用 PK/PD シミュレーター。
- [john-harrold/ubiquity](https://github.com/john-harrold/ubiquity) `(R)` — シミュレーション、見積もり、Word/PPT レポート、および Shiny アプリを生成するエンドツーエンドの R モデリング フレームワーク。
- [pharmpy/pharmpy](https://github.com/pharmpy/pharmpy) `(Python)` — NONMEM と `nlmixr2` にわたる Python ファーマコメトリクス ライブラリと自動モデル開発 (AMD) ツール。
- [pharmpy/pharmr](https://github.com/pharmpy/pharmr) `(R)` — 自動モデル開発と制御ストリーム操作のための Pharmpy の公式 R ラッパー。
- [metrumresearchgroup/Torsten](https://github.com/metrumresearchgroup/Torsten) `(C++/Stan)` — ベイジアン PopPK/PD 用の薬理コンパートメント/ODE ソルバーと NMTRAN イベントを提供する Stan 拡張ライブラリ。
- [iame-researchCenter/saemix](https://github.com/iame-researchCenter/saemix) `(R)` — NLME 集団 PK/PD モデリング用の SAEM アルゴリズムのオープンソース R 実装。
- [MarcLavielle/mlxR](https://github.com/MarcLavielle/mlxR) `(R)` — Monolix/Simulx と接続する縦断的な PopPK/PD シミュレーションおよび視覚化パッケージ。
- [LAPKB/Pmetrics](https://github.com/LAPKB/Pmetrics) `(R/Rust)` — Rust を利用したノンパラメトリックおよびパラメトリック PopPK/PD モデリングおよびベイジアン ドージング エンジン。
- [LAPKB/pharmsol](https://github.com/LAPKB/pharmsol) `(Rust)` — PK/PD 分析/ODE/SDE シミュレーション、NCA、モデル DSL 用の高性能 Rust ライブラリ。
- [LAPKB/PMcore](https://github.com/LAPKB/PMcore) `(Rust)` — ノンパラメトリック PopPK 推定アルゴリズム (NPAG、NPOD、NPSA) を実装するコア Rust 計算エンジン。
- [FeRx-NLME/ferx-core](https://github.com/FeRx-NLME/ferx-core) `(Rust)` — FOCE/FOCEI、SAEM、重要度サンプリング、および `.ferx` DSL をサポートするオープンソース Rust NLME エンジン。
- [DavAug/chi](https://github.com/DavAug/chi) `(Python)` — 機械的 ODE PK/PD、QSP、および階層ベイジアン MIPD 推論のためのネイティブ Python フレームワーク。
- [MSDLLCpapers/cpk](https://github.com/MSDLLCpapers/cpk) `(Python)` — AICc モデル選択と外れ値検出による 1 および 2 コンパートメント IV/血管外 PK の非線形回帰。
- [gumgo91/PKPy](https://github.com/gumgo91/PKPy) `(Python)` — パラメータ初期化、1/2 コンパートメント モデル、NCA、GOF を備えた自動化された Python PopPK フレームワーク。
- [orlacchioresearch/pharmacokinetics-pkpd-toolkit](https://github.com/orlacchioresearch/pharmacokinetics-pkpd-toolkit) `(Python)` — NCA、1 コンパートメント IV/口腔フィッティング、および Emax モデリング用の軽量の NumPy 専用 PK/PD ツールキット。
- [Down-To-Programme/PK_Model](https://github.com/Down-To-Programme/PK_Model) `(Python)` — Pip でインストール可能なコンパートメント PK ライブラリ (`dtp-pkmodel`)、SciPy ODE 解析および比較プロット機能を備えています。
- [blakeaw/pysb-pkpd](https://github.com/blakeaw/pysb-pkpd) `(Python)` — 1、2、および 3 コンパートメント PK/PD モデルのドメイン マクロを使用して、PySB ルールベースのモデリングを拡張します。
- [shramish2057/NeoPKPD](https://github.com/shramish2057/NeoPKPD) `(Julia/Python)` — PK/PD シミュレーション、NLME、NCA、BE 用の多言語 (Julia コア + Python API/CLI) プラットフォーム。
- [manuhuth/NoLimits.jl](https://github.com/manuhuth/NoLimits.jl) `(Julia)` — 機械論的 ODE、マルコフ モデル、ニューラル ODE、および VPC を組み合わせたオープンソースの Julia NLME フレームワーク。
- [wahlquisty/FastPKSim.jl](https://github.com/wahlquisty/FastPKSim.jl) `(Julia)` — 点滴およびボーラス投与中のマルチコンパートメント PK 用の軽量で高速な Julia シミュレータ。
- [simkaryote/gPKPDSim](https://github.com/simkaryote/gPKPDSim) `(MATLAB)` — PK/PD シミュレーション、パラメーター スキャン、フィッティング、NCA 用のオープンソース MATLAB SimBiology GUI アプリ。
- [benjaminrich/linpk](https://github.com/benjaminrich/linpk) `(R)` — 線形コンパートメント PK プロファイルを分析的にシミュレートし、正確な $C_{\max}$、$T_{\max}$、AUC、および $t_{1/2}$ を計算します。
- [liucann/PKparmas1.0](https://github.com/liucann/PKparmas1.0) `(Python/Streamlit | Chinese)` — Excel データからインタラクティブなコンパートメント PK パラメーターをフィッティングするための軽量の中国語 Streamlit Web アプリ。
- [peytoncchen/PK-Visualization](https://github.com/peytoncchen/PK-Visualization) `(JS/Wasm)` — WebAssembly (Pyodide) を利用したブラウザベースのコンパートメント PK モデリングおよび視覚化アプリ。
- [SnowLeopard-io/ErgalicsStudio](https://github.com/SnowLeopard-io/ErgalicsStudio) `(TS/WebGPU | CN/EN)` — PK コンパートメント、DDI、および TDM シミュレーション プラグインが組み込まれたブラウザベースの WebGPU/Wasm 科学スタジオ。

---

<a name="section-3"></a>

## 3. データ準備、CDISC、品質管理

- [NMautoverse/NMdata](https://github.com/NMautoverse/NMdata) `(R)` — エンドツーエンドの NONMEM データセットの準備、構造 QC (`NMcheckData`)、除外追跡、出力のマージ。
- [NMautoverse/NMcalc](https://github.com/NMautoverse/NMcalc) `(R)` — 探索的およびシミュレーションの要約のための軽量の重要な薬理計算 (台形 AUC、CV%)。
- [metrumresearchgroup/mrgda](https://github.com/metrumresearchgroup/mrgda) `(R)` — 臨床試験ドメインをモデリングの準備ができた PMx データセットに統合するためのデータ アセンブリ ツールキット。
- [metrumresearchgroup/yspec](https://github.com/metrumresearchgroup/yspec) `(R)` — 自動検証、ラベル付け、`define.pdf` 生成のための YAML ベースの PMx データセット仕様マネージャー。
- [metrumresearchgroup/lastdose](https://github.com/metrumresearchgroup/lastdose) `(R/C++)` — 複雑な投与記録全体にわたって、最終投与後の時間 (TAD) と最新の投与量を迅速に計算します。
- [pharmaverse/admiral](https://github.com/pharmaverse/admiral) `(R)` — `ADPC`、`ADPP`、`ADPPK` を含む CDISC ADaM データセットを構築するためのモジュール式ファーマバース ツールボックス。
- [kestrel99/pmxTools](https://github.com/kestrel99/pmxTools) `(R)` — PMx データ操作、閉形式 PK 計算、および PsN 出力解析のための実用的な R ユーティリティ スイート。
- [Clinical-Pharmacy-Saarland-University/lstparsR](https://github.com/Clinical-Pharmacy-Saarland-University/lstparsR) `(R/Shiny | Germany)` — NONMEM リスト ファイルを解析して、OFV、条件番号、ETA 縮小を含む整然としたパラメーターおよび診断テーブルを作成します。

---

<a name="section-4"></a>

## 4. ノンコンパートメント解析、生物学的同等性、IVIVC、溶出

- [humanpred/pknca](https://github.com/humanpred/pknca) `(R)` — 単位変換、代入、CDISC サポートを備えた密および疎 NCA 用の包括的な R エンジン。
- [pharmaverse/aNCA](https://github.com/pharmaverse/aNCA) `(R/Shiny)` — 視覚的な $\lambda_z$ 選択と再現可能な R スクリプトのエクスポートを備えた臨床 NCA 用のインタラクティブなファーマバース Shiny アプリ。
- [asancpt/NonCompart](https://github.com/asancpt/NonCompart) `(R | Korea)` — Phoenix WinNonlin 式および CDISC SDTM 規約に準拠した工業用強度の R NCA パッケージ。
- [asancpt/ncar](https://github.com/asancpt/ncar) `(R | Korea)` — `NonCompart` 上に構築された規制スタイルの PDF および RTF NCA レポート ジェネレーター。
- [asancpt/pkrshiny](https://github.com/asancpt/pkrshiny) `(R/Shiny | KR/EN)` — ノンコンパートメント PK 分析を実行するためのコード不要のインタラクティブ Shiny Web インターフェイス。
- [asancpt/BE](https://github.com/asancpt/BE) `(R | Korea)` — SAS PROC GLM/MIXEDを複製するクロスオーバー設計にわたる生物学的同等性統計分析とサンプルサイズ推定。
- [asancpt/BE-apps](https://github.com/asancpt/BE-apps) `(R/Shiny | KR/EN)` — PK ノンコンパートメント分析と生物学的同等性統計を統合したインタラクティブな Shiny アプリケーション。
- [cran/bear](https://github.com/cran/bear) `(R)` — クロスオーバーおよびパラレルデザインの平均生物学的同等性 (ABE) および比較バイオアベイラビリティ統計分析。
- [Detlew/PowerTOST](https://github.com/Detlew/PowerTOST) `(R | DE/AT)` — 生物学的同等性検出力およびサンプルサイズ計算用の業界標準 R パッケージ (TOST、RSABE、ABEL)。
- [Helmut01/replicateBE](https://github.com/Helmut01/replicateBE) `(R)` — 可変性の高い薬剤の反復クロスオーバー設計のための、EMA に準拠した ABEL 生物学的同等性評価パッケージ。
- [juntotechnologies/bioeq](https://github.com/juntotechnologies/bioeq) `(Python)` — 薬物動態データ処理およびクロスオーバー/パラレル生物学的同等性統計のための Pure-Python パッケージ。
- [PharmCat/MetidaNCA.jl](https://github.com/PharmCat/MetidaNCA.jl) `(Julia)` — 医薬品開発や大規模治験シミュレーションの後処理に適した高性能 Julia NCA ライブラリ。
- [PharmCat/MetidaBioeq.jl](https://github.com/PharmCat/MetidaBioeq.jl) `(Julia)` — 混合効果と一般化線形モデルを使用した規制の生物学的同等性評価のための Julia パッケージ。
- [matthiaskoenig/pkpdutils](https://github.com/matthiaskoenig/pkpdutils) `(Python | Germany)` — ユニット認識 NCA、NONMEM/ADNCA I/O、カーブ フィッティング、BE、DDI をサポートする Pure-Python PK/PD 分析ライブラリ。
- [Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP](https://github.com/Open-Systems-Pharmacology/IVIVC-with-particle-dissolution-module-in-OSP) `(R/PK-Sim)` — 粒度分布と溶解速度論を in vivo 経口 PK に結び付ける機械的な PBPK ベースの IVIVC ワークフロー。
- [cran/Rivivc](https://github.com/cran/Rivivc) `(R)` — 数値デコンボリューションおよび不等時間グリッドを処理するコンボリューションを介して線形レベル A IVIVC を実行します。
- [vkaralis/ivivs-be](https://github.com/vkaralis/ivivs-be) `(Python)` — GI 溶解、コンパートメント PK ODE、およびモンテカルロ試行を組み合わせて BE を予測する Python IVIVS フレームワーク。
- [zhengguoxu/bootf2](https://github.com/zhengguoxu/bootf2) `(R)` — 類似性係数 ($f_2$) およびブートストラップ $f_2$ 90% CI を使用した、FDA/EMA に準拠した溶解プロファイルの比較。
- [piusdahinden/disprofas](https://github.com/piusdahinden/disprofas) `(R)` — $f_1$、$f_2$、ブートストラップ $f_2$、MCR、および $T^2$ テストを含むノンパラメトリック溶解プロファイル類似性テスト。
- [Shipbuilder/Bioequivalence](https://github.com/Shipbuilder/Bioequivalence) `(Scripts | Chinese)` — 生物学的同等性研究のための中国語の統計参照スクリプト。
- [cossorzano/scipion-pkpd](https://github.com/cossorzano/scipion-pkpd) `(Python | Spain)` — コンパートメントフィッティング、NCA、生物学的同等性検出力、溶解類似性、および IVIVC ワークフロー用のスペインの Scipion プラグイン。
- [Detlew/Power2Stage](https://github.com/Detlew/Power2Stage) `(R | DE/AT)` — 中間決定を伴う 2 段階の生物学的同等性設計の検出力とサンプルサイズの分布をシミュレーションします。
- [Helmut01/AdaptiveBE](https://github.com/Helmut01/AdaptiveBE) `(R | Austria)` — シミュレーションを使用して、適応型 2 段階生物学的同等性設計の動作特性を評価します。
- [saracarolinahenriques/f2PilotBE](https://github.com/saracarolinahenriques/f2PilotBE) `(R | Portugal)` — リスボン大学の研究パッケージは、パイロット生物学的同等性研究において Cmax、AUC、および濃度プロファイルの f₂ 類似性測定を実装しています。
- [PharmCat/ReplicateBE.jl](https://github.com/PharmCat/ReplicateBE.jl) `(Julia | Russia)` — 作業例と検証ディレクトリを使用して、複製設計の生物学的同等性の混合モデルに適合します。
- [PharmCat/SPSSPowerTOST](https://github.com/PharmCat/SPSSPowerTOST) `(SPSS/R | Russia)` — PowerTOST 検出力、サンプルサイズ、信頼区間からの CV 計算を公開する IBM SPSS 拡張機能。
- [Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox](https://github.com/Open-Systems-Pharmacology/OSPSuite.VBE-Toolbox) `(R/PK-Sim)` — PBPK モデルを使用した仮想生物学的同等性評価のための Open Systems Pharmacology R パッケージ。
- [Robterheine/ncaassistant](https://github.com/Robterheine/ncaassistant) `(R/Shiny | Netherlands)` — Radboudumc NCA、生物学的同等性試験、研究計画、再現可能な分析のエクスポート用の Shiny アプリケーション。

---

<a name="section-5"></a>

## 5. モデル診断、可視化、レポート自動化

- [UUPharmacometrics/xpose](https://github.com/UUPharmacometrics/xpose) `(R)` — NONMEM/NLME 適合度および VPC プロット用の最新の `ggplot2` ベースの診断フレームワーク。
- [UUPharmacometrics/xpose4](https://github.com/UUPharmacometrics/xpose4) `(R)` — 格子ベースの GOF 診断、VPC、共変量スクリーニング プロットを提供する古典的な NONMEM モデル構築支援ツール。
- [nlmixr2/xpose.nlmixr2](https://github.com/nlmixr2/xpose.nlmixr2) `(R)` — ブリッジ `nlmixr2` は、オブジェクトを GOF 診断用の標準 `xpose` データベース (`xpdb`) に適合させます。
- [nlmixr2/nlmixr2plot](https://github.com/nlmixr2/nlmixr2plot) `(R)` — `nlmixr2` に対するネイティブの `ggplot2` ベースの診断および視覚的予測チェック プロット ルーチン。
- [ggPMXdevelopment/ggPMX](https://github.com/ggPMXdevelopment/ggPMX) `(R)` — Monolix、NONMEM、および `nlmixr2` にわたる標準化された ISoP に合わせた GOF 診断プロットとレポート。
- [metrumresearchgroup/pmplots](https://github.com/metrumresearchgroup/pmplots) `(R)` — 薬理分析用の標準化された、出版準備ができた探索的および適合度診断プロット。
- [certara/tidyvpc](https://github.com/certara/tidyvpc) `(R)` — ビン化/ビンレス (AQR/LOESS) VPC、pcVPC、および BLQ 打ち切りをサポートする高速 `data.table` バックアップ VPC エンジン。
- [ronkeizer/vpc](https://github.com/ronkeizer/vpc) `(R)` — プラットフォーム全体で継続的、カテゴリ別、イベント発生までの時間の視覚的予測チェックを行うための柔軟な R パッケージ。
- [UUPharmacometrics/ncappc](https://github.com/UUPharmacometrics/ncappc) `(R)` — NCA 曝露メトリクスを介して PopPK/PD モデルを評価するシミュレーションベースの事後予測チェック (PPC)。
- [pharmetheus/PMXForest](https://github.com/pharmetheus/PMXForest) `(R)` — NONMEM `.cov`、PsN ブートストラップ、または SIR 出力から直接不確実性を備えた自動化された共変量フォレスト プロット。
- [metrumresearchgroup/pmforest](https://github.com/metrumresearchgroup/pmforest) `(R)` — カスタマイズ可能な共変量効果フォレスト プロットをモデル パラメーターと `mrgsolve` シミュレーションから直接生成します。
- [certara/coveffectsplot](https://github.com/certara/coveffectsplot) `(R/Shiny)` — PopPK/PD レポートで標準化された共変量効果フォレスト プロットを作成するための R パッケージと Shiny アプリ ([smouksassi/coveffectsplot](https://github.com/smouksassi/coveffectsplot) も参照)。
- [Novartis/xgxr](https://github.com/Novartis/xgxr) `(R)` — Novartis の探索的グラフィックス (`ggplot2`) ヘルパーにより、再現可能な PK/PD および露出応答プロットが可能になります。
- [metrumresearchgroup/pmtables](https://github.com/metrumresearchgroup/pmtables) `(R)` — 薬理レポート向けに調整された出版グレードおよび提出グレードの LaTeX 要約テーブル ジェネレーター。
- [certara/pmxpartabc](https://github.com/certara/pmxpartabc) `(R)` — NONMEM 実行ディレクトリと YAML 仕様を解析して、レポートに対応したクリーンなパラメータ推定テーブルを生成します。
- [NMautoverse/tracee](https://github.com/NMautoverse/tracee) `(R)` — 規制のトレーサビリティのために、ソース スクリプトのパスとタイムスタンプが埋め込まれたプロットとテーブルの保存を自動化します。
- [kylebaron/mrgsim.sa](https://github.com/kylebaron/mrgsim.sa) `(R)` — `mrgsolve` PK/PD および QSP モデル用のローカルおよびグラフィカルパラメーター感度分析拡張機能。
- [nlmixr2/nlmixr2rpt](https://github.com/nlmixr2/nlmixr2rpt) `(R)` — `nlmixr2` モデル フィット用の YAML ベースの自動 Microsoft Word および PowerPoint レポート ジェネレーター。
- [john-harrold/ruminate](https://github.com/john-harrold/ruminate) `(R/Shiny)` — データ ラングリング、PKNCA、`rxode2` シミュレーション、Word/PPT/Excel レポートを組み合わせたモジュール式 Shiny PMx ワークベンチ。
- [Genentech/gPKPDviz](https://github.com/Genentech/gPKPDviz) `(R/Shiny)` — リアルタイムの PopPK/PD シミュレーションと仮想人口探索のためのインタラクティブな `mrgsolve` 搭載 Shiny プラットフォーム。
- [Boehringer-Ingelheim/MVPapp](https://github.com/Boehringer-Ingelheim/MVPapp) `(R/Shiny | Germany)` — ライブ `mrgsolve` 編集、NCA、感度分析、NHANES 人口統計を備えたモデル視覚化プラットフォーム (Shiny)。
- [pipetcpt/2025-jscpt](https://github.com/pipetcpt/2025-jscpt) `(R/NONMEM | KR/JP)` — NONMEM IRT モデル出力から自動化された出版グレードの薬理インフォグラフィック ジェネレーター。
- [cran/npde](https://github.com/cran/npde) `(R | France)` — 正規化された予測分布誤差と非線形混合効果モデルの診断のための Inserm 主導ソフトウェアの CRAN ソース ミラー。

---

<a name="section-6"></a>

## 6. 規制対応の臨床薬理、C-QTc、用量探索、曝露反応解析、FIH

- [FDA/PKView](https://github.com/FDA/PKView) `(R/Shiny)` — 自動化された PK/安全性レビューのために CDISC SDTM/ADaM データを取り込む米国 FDA の対話型臨床薬理レビュー アプリ。
- [A2-ai/cqtkit](https://github.com/A2-ai/cqtkit) `(R)` — Garnett ホワイトペーパー Concentration-QTc (C-QTc) モデリング: 前処理、EDA、LME フィッティング、および診断を合理化します。
- [joannaparkinson/C-QTc-hands-on-tutorial](https://github.com/joannaparkinson/C-QTc-hands-on-tutorial) `(R)` — Garnett ホワイトペーパーの LME モデリングと ΔΔQTc 予測を実装した、再現可能な実践的な C-QTc 解析チュートリアル。
- [FDA/CiPA](https://github.com/FDA/CiPA) `(R)` — hERG 動態、ベイジアン ヒル MCMC、活動電位シミュレーション用の公式米国 FDA CiPA in silico 心臓安全スイート。
- [Novartis/OncoBayes2](https://github.com/Novartis/OncoBayes2) `(R/Stan)` — 単一/組み合わせフェーズ I エスカレーション用の EXNEX 借入および EWOC を使用したベイジアン ロジスティック回帰モデル (BLRM)。
- [openpharma/crmPack](https://github.com/openpharma/crmPack) `(R)` — CRM、BLRM、デュアルエンドポイント設計を含む、モデルベースの第 I 相用量漸増のためのオブジェクト指向フレームワーク。
- [brockk/escalation](https://github.com/brockk/escalation) `(R)` — モジュール式文法により、指定、連鎖停止ルール、BOIN、mTPI-2、CRM、および TITE-CRM 用量設定設計をシミュレートします。
- [openpharma/DoseFinding](https://github.com/openpharma/DoseFinding) `(R/C)` — 第 II 相試験における計画、最適設計、用量反応分析のための規制当局によって承認された MCP-Mod 方法論。
- [cran/BOIN](https://github.com/cran/BOIN) `(R)` — Project Optimus に基づく単剤および併用の第 I 相試験用のベイズ最適間隔 (BOIN) 設計。
- [yamagubed/boinet](https://github.com/yamagubed/boinet) `(R)` — モデル支援フェーズ I/II BOIN-ET は、有効性と毒性を共同で最適化し、最適な生物学的用量を特定します。
- [brockk/trialr](https://github.com/brockk/trialr) `(R/Stan)` — CRM、TITE-CRM、EffTox シームレスな第 I/II 相を含む、RStan のベイジアン臨床試験デザインのコレクション。
- [mikesweeting/bcrm](https://github.com/mikesweeting/bcrm) `(R)` — 1 パラメーターおよび 2 パラメーターのベイジアン継続的再評価法 (CRM) 設計と動作特性シミュレーション。
- [cran/dfcrm](https://github.com/cran/dfcrm) `(R)` — CRM および Time-to-Event CRM (TITE-CRM) によるフェーズ I 線量測定のための基本的な R パッケージ。
- [cran/clinDR](https://github.com/cran/clinDR) `(R)` — 第 II 相用量範囲分析用に調整されたベイジアンおよび最尤 Emax 用量反応モデリング ツール。
- [Genentech/BayesERtools](https://github.com/Genentech/BayesERtools) `(R/Stan)` — バイナリ/連続エンドポイントおよびデシジョン フォレスト プロット用の Stan を使用したベイジアン曝露応答モデリング ツールキット。
- [metrumresearchgroup/confounded-exposure-metrics](https://github.com/metrumresearchgroup/confounded-exposure-metrics) `(R/NONMEM)` — 腫瘍学 E-R および TTE 分析における曝露測定基準の交絡バイアスを実証する方法論的シミュレーション パイプライン。
- [clay-good/onkos](https://github.com/clay-good/onkos) `(Python)` — NONMEM、SBML、`rxode2`、および Pumas へのトランスパイルを備えた厳選された腫瘍学 TGI および E-R モデル ライブラリ。
- [orlacchioresearch/tumor-growth-inhibition-modeling](https://github.com/orlacchioresearch/tumor-growth-inhibition-modeling) `(Python)` — 前臨床異種移植腫瘍増殖曲線フィッティングおよび TGI% / %T/C 計算用の Python ツールキット。
- [campsisverse/campsis](https://github.com/campsisverse/campsis) `(R)` — `rxode2` と `mrgsolve` の両方のバックエンドをサポートする、エンジンに依存しない臨床試験シミュレーション (CTS) プラットフォーム。
- [andrewhooker/PopED](https://github.com/andrewhooker/PopED) `(R)` — フィッシャー情報マトリックス (FIM) を使用してサンプリングと投与を最適化する、NLME モデルの最適な実験計画。
- [iame-researchCenter/PFIM](https://github.com/iame-researchCenter/PFIM) `(R | France)` — 共変量、IOV、Fedorov-Wynn/PSO 最適化をサポートする母集団 FIM 最適設計パッケージ。
- [phuse-org/toxSummary](https://github.com/phuse-org/toxSummary) `(R/Shiny)` — PHUSE 反復投与の毒素曝露マージンと FIH 投与量の正当化のための異種間翻訳をまとめた光沢のあるアプリ。
- [pipetcpt/DallphinAtoM](https://github.com/pipetcpt/DallphinAtoM) `(R | KR/EN)` — 初期の FIH 予測のためのアロメトリック スケーリングおよび生理学的動物対ヒトの PK パラメーター予測ツール。
- [m-amanda/Analytical-Methods-Validation-with-R](https://github.com/m-amanda/Analytical-Methods-Validation-with-R) `(R/Shiny)` — 選択性、直線性、等分散性、LOD/LOQ をカバーする生物分析メソッド検証用のインタラクティブ Shiny アプリ。
- [giovannisolarino/Methods-Validation-App-Web](https://github.com/giovannisolarino/Methods-Validation-App-Web) `(Python)` — 複数日間にわたる LC-MS 検量線と検証メトリクスを評価するための、規制された生物分析ラボ向けの Python Web アプリ。

---

<a name="section-7"></a>

## 7. モデルに基づく精密投与（MIPD）、TDM、抗菌薬の PTA、TCI

<a name="section-7-1"></a>

### 7.1 汎用 MIPD エンジンと検証

- [sotalya/tucuxi-core](https://github.com/sotalya/tucuxi-core) `(C++ | CH/FR)` — CLI および REST サーバーを備えた病院で検証されたオープンソースのベイジアン TDM/MIPD コンピューティング エンジン。
- [sotalya/tucuxi-gui](https://github.com/sotalya/tucuxi-gui) `(C++/Qt | CH/FR)` — Tucuxi を介して薬物濃度を解釈し、個別の投与量適応を計算するための臨床デスクトップ GUI。
- [sotalya/tucuxi-drugs](https://github.com/sotalya/tucuxi-drugs) `(XML | CH/FR)` — Tucuxi が使用する治療指数の狭い薬剤の集団 PK 薬剤モデルのオープン XML リポジトリ。
- [sotalya/tucuxi-python](https://github.com/sotalya/tucuxi-python) `(Python/C++ | CH/FR)` — `tucuxi-core` の Python バインディングにより、スクリプト化された PK 予測とバッチ遡及 TDM 評価が可能になります。
- [levenc/posologyr](https://github.com/levenc/posologyr) `(R | France)` — MAP ベイジアン推定および目標 AUC/トラフ線量最適化のための `rxode2` ベースの MIPD パッケージ。
- [FelicienLL/mapbayr](https://github.com/FelicienLL/mapbayr) `(R | France)` — 臨床 TDM 用の`mrgsolve` PopPK モデルに基づいて構築された、軽量で高速な MAP ベイジアン推定エンジン。
- [FelicienLL/mapbayr-shiny](https://github.com/FelicienLL/mapbayr-shiny) `(R/Shiny | France)` — `mapbayr` を利用したベイジアン TDM 計算機を構築するための、すぐに展開できる R Shiny アプリケーション テンプレート。
- [InsightRX/PKPDmap](https://github.com/InsightRX/PKPDmap) `(R)` — `PKPDsim` モデル上で直接動作するモジュール式 MAP ベイジアン パラメーター推定エンジン。
- [InsightRX/PKPDposterior](https://github.com/InsightRX/PKPDposterior) `(R/Stan)` — 個別の投与量予測における事後不確実性を定量化する Stan/Torsten によるフルベイジアン MCMC 推論。
- [InsightRX/clinPK](https://github.com/InsightRX/clinPK) `(R)` — 腎機能、体重記述子、および基本的な PK 計算のための標準化された臨床薬理学方程式。
- [InsightRX/mipdeval](https://github.com/InsightRX/mipdeval) `(R)` — ベイジアン予測に基づいて、過去の TDM データセットに対する母集団 PK/PD モデルの予測精度とバイアスを評価します。
- [InsightRX/mipdtrial](https://github.com/InsightRX/mipdtrial) `(R)` — アダプティブ MIPD 試験プロトコルに基づいて、臨床 PK/PD エンドポイントと目標達成指標をシミュレートします。
- [Martin-Umpierrez/exeval](https://github.com/Martin-Umpierrez/exeval) `(R)` — 地元の病院の TDM コホートで公開されている PopPK/PD モデルをベンチマークするための再現可能な外部評価フレームワーク。
- [levenc/posologyr-pharmaceutics](https://github.com/levenc/posologyr-pharmaceutics) `(R | France)` — CC0 コンパニオン コードと、モデルベースの線量個別化に関する `posologyr` の公開評価用の資料。

<a name="section-7-2"></a>

### 7.2 抗菌薬の PK/PD、PTA/CFR、TDM

- [liangRXdev/vanco-auc-calc](https://github.com/liangRXdev/vanco-auc-calc) `(JS/PWA | ZH-TW/EN)` — Sawchuk-Zaske によるバンコマイシン AUC 投与用のオフライン ブラウザ PWA、2 コンパートメント ベイジアン MAP、および臨床アラート。
- [asancpt/shiny-vtdm](https://github.com/asancpt/shiny-vtdm) `(R/Shiny | KR/EN)` — 2 コンパートメント PopPK ベイジアン投与モデルを実装した韓国のバンコマイシン TDM Shiny アプリ。
- [pipetcpt/tdm-vancomycin](https://github.com/pipetcpt/tdm-vancomycin) `(R/Shiny | KR/EN)` — バンコマイシン PopPK 投与シミュレーションと TDM 自動化のためのオープンソース Shiny アプリ。
- [kpessa/vanco-auc](https://github.com/kpessa/vanco-auc) `(Excel/VBA)` — バンコマイシンの経験的投与およびペアレベル台形 AUC24/MIC 用の病院導入の Excel/VBA ツールキット。
- [njrhodes/bds-app](https://github.com/njrhodes/bds-app) `(R/Shiny/Stan)` — メロペネムおよびピペラシリン-タゾバクタム MIPD モジュールを特徴とする Shiny ベースのベイジアン ドージング シミュレーター モノリポジトリ。
- [cptbern/ShinyFlucloxacillin](https://github.com/cptbern/ShinyFlucloxacillin) `(R/Shiny | Switzerland)` — パーソナライズされたフルクロキサシリン投与のためのインタラクティブな臨床 TDM/MIPD Shiny Web アプリ (ベルン大学)。
- [piranfar/caz-avi-evidence-composite-pkpd](https://github.com/piranfar/caz-avi-evidence-composite-pkpd) `(R/Python)` — セフタジジム-アビバクタムの共同 PTA と CFR を評価する再現可能なモンテカルロ PK/PD シミュレーション ワークフロー。
- [shemtsai/Aminoglycoside-Calculator](https://github.com/shemtsai/Aminoglycoside-Calculator) `(HTML/JS)` — ID 薬剤師による軽量のブラウザベースの非台形アミノグリコシド薬物動態投与計算ツール。
- [joshcase/code-blue-gentamicin](https://github.com/joshcase/code-blue-gentamicin) `(Python/Web)` — 臨床薬物動態学的投与ルールと安全性チェックを示す教育用ゲンタマイシン投与計算機。
- [727397883/Rifampicin-PopPK-Repository](https://github.com/727397883/Rifampicin-PopPK-Repository) `(R/Shiny | China)` — オープンソースのリファンピシン PopPK モデル リポジトリとインタラクティブな `mrgsolve` 光沢のある投与シミュレータ。
- [HassDhia/antibiosim](https://github.com/HassDhia/antibiosim) `(Python)` — 抗生物質の PK/PD 目標達成と細菌の動態をモデル化する、体育館互換のシミュレーション環境。
- [RodrigoPLCosta/PKPD_simulator](https://github.com/RodrigoPLCosta/PKPD_simulator) `(TypeScript/PWA | Portuguese)` — 濃度と時間のプロットと、AUC/MIC や MIC 以上の時間などの PK/PD 指数を備えた教育用病院抗菌シミュレーター。
- [ezekfelipe/vancooptim-simulacao](https://github.com/ezekfelipe/vancooptim-simulacao) `(R | Portuguese)` — 仮想患者を使用したベイジアン バンコマイシン AUC 推定を評価するためのモンテカルロ研究コードと Goti モデルのリファレンス実装。

<a name="section-7-3"></a>

### 7.3 免疫抑制薬、治療域の狭い薬剤、院内計算ツール

- [FelicienLL/BUSULFANAPP](https://github.com/FelicienLL/BUSULFANAPP) `(R/Shiny | France)` — `mapbayr` を利用した Shiny アプリケーションは、モデルに基づいて小児 HSCT 患者にブスルファンを正確に投与します。
- [wojjy001/infliximab-bayes](https://github.com/wojjy001/infliximab-bayes) `(R)` — IBDにおけるインフリキシマブ維持療法のためのベイジアン予測と適応型投与シミュレーション（[wojjy001/adaptive-infliximab](https://github.com/wojjy001/adaptive-infliximab)も参照）。
- [abusuraihsakhri/digoxin-therapeutic-level-estimator](https://github.com/abusuraihsakhri/digoxin-therapeutic-level-estimator) `(HTML/JS)` — 生理学的変数と投与履歴からジゴキシンの血漿濃度と治療範囲の状態を推定します。
- [pharmot/multipurpose-calculator](https://github.com/pharmot/multipurpose-calculator) `(HTML/JS)` — バンコマイシン AUC、アミノグリコシド、フェニトイン、ヘパリン、NICU TPN をカバーする包括的な病院薬局計算スイート。
- [jeremy-steinberg/Paediatric-Dosing](https://github.com/jeremy-steinberg/Paediatric-Dosing) `(JS/HTML5)` — NZF ガイドラインに基づいた、依存関係のないクライアント側の小児体重ベースの投与量計算ツール (mg および mL)。
- [stalex444/CRRT_simulator](https://github.com/stalex444/CRRT_simulator) `(HTML/JS)` — リアルタイムの濾過画分モニタリングと統合された薬剤投与量計算機能を備えたインタラクティブな ICU CRRT トレーニング シミュレーター。
- [Londopy/Clinical_IQ](https://github.com/Londopy/Clinical_IQ) `(TS/Python)` — 腎臓調整体重投与量と IV 注入速度の計算機能をバンドルしたフルスタックの臨床意思決定サポート Web アプリ。
- [cloveropen/pass](https://github.com/cloveropen/pass) `(Web | Chinese)` — 階層型アラートと DDI チェックを備えたオープンソースの臨床処方箋自動スクリーニング システム (PASS)。
- [yusuketakuma/pharma-free-tools](https://github.com/yusuketakuma/pharma-free-tools) `(HTML/JS | Japanese)` — 腎臓投与量計算ツールを含む、日本の薬剤師向けのブラウザベースの臨床薬局ツールを 24 個集めたコレクション。
- [koikelab/medication_eq_R](https://github.com/koikelab/medication_eq_R) `(R | JP/EN)` — 日本の精神医学基準を使用した向精神薬の等価用量の自動計算。
- [teezeit/medication-calculator](https://github.com/teezeit/medication-calculator) `(TS/React | Germany)` — 双指数関数的薬物動態計算と Plotly の複数レジメン曲線比較のためのクライアント側 SPA。
- [hussein-elnagmy/Drugcopeia](https://github.com/hussein-elnagmy/Drugcopeia) `(JS | Arabic/English)` — 小児用量と薬物相互作用ツールを備えたバイリンガルのエジプト医学リファレンス。
- [IchiSieben/farmacocks](https://github.com/IchiSieben/farmacocks) `(Python/Streamlit | Spanish UI)` — 腎機能推定値を比較し、選択した薬剤の腎用量調整を検討するための救命救急教育アプリ。

<a name="section-7-4"></a>

### 7.4 麻酔の TCI、オピオイド過量投与への対応、グルコース・インスリンの PK/PD

- [vitaldb/tivatci](https://github.com/vitaldb/tivatci) `(Python | Korea)` — TIVA/TCI PK/PD モデリング (Schnider、Marsh、Minto、Eleveld、Gepts) および LBM 式用のオープンソース Python ライブラリ。
- [luktinghin/simtiva](https://github.com/luktinghin/simtiva) `(JS/PWA)` — 二剤 PD 相互作用モデリングを使用して、プロポフォールとレミフェンタニルの TCI/TIVA をシミュレートするオフライン PWA。
- [BobAubouin/Python_Anesthesia_Simulator](https://github.com/BobAubouin/Python_Anesthesia_Simulator) `(Python)` — 閉ループ/RL 制御のベンチマークとして機能する多剤麻酔 PK/PD シミュレーター (BIS、MAP、心拍出量)。
- [ManuMerlo/AReS-Anesthesia-Response-Simulator](https://github.com/ManuMerlo/AReS-Anesthesia-Response-Simulator) `(Python/MATLAB)` — 4 つの薬剤、TCI ポンプ、手術ストレス、および流体力学をモデル化した包括的な TIVA 患者反応シミュレーター。
- [jarretrt/tci](https://github.com/jarretrt/tci) `(R)` — プロポフォールとレミフェンタニルの PK/PD に対する TCI 注入速度アルゴリズムと閉ループ ベイジアン更新を実装します。
- [fra-mar/tci_simulator](https://github.com/fra-mar/tci_simulator) `(Python)` — TCI ポンプ注入速度と血漿対効果部位曲線を計算する Python マルチコンパートメント PK シミュレーター。
- [seazuma/pkpd](https://github.com/seazuma/pkpd) `(JS/HTML | JP/EN)` — 変動帯域と BIS 予測を備えたオフラインのブラウザベースの 3 コンパートメント麻酔薬 PK/PD および TCI シミュレーター。
- [ysuzuki1978/rocuronium-pkpd-simulator](https://github.com/ysuzuki1978/rocuronium-pkpd-simulator) `(JS/PWA | JP/EN)` — 5 つの検証済み臨床モデルにわたって、ロクロニウム PK と神経筋遮断 (TOF) をシミュレートするオフライン PWA。
- [ysuzuki1978/remimazolam-tci-simulator](https://github.com/ysuzuki1978/remimazolam-tci-simulator) `(JS/HTML | JP/EN)` — CSV エクスポートを使用して、Masui (2022) PK モデルを実装したレミマゾラムの効果部位 TCI シミュレーター。
- [ysuzuki1978/propofol-tci-simulator](https://github.com/ysuzuki1978/propofol-tci-simulator) `(JS/HTML | JP/EN)` — Eleveld (2018) PK/PD フレームワークに基づいて構築されたインタラクティブなプロポフォール効果部位 TCI シミュレーター。
- [Clinical-Pharmacy-Saarland-University/pi_pumpsim](https://github.com/Clinical-Pharmacy-Saarland-University/pi_pumpsim) `(Python/Svelte | DE/EN)` — ポンプの視覚化を備えたインタラクティブな FastAPI + Svelte IV 注入薬物動態シミュレーション デモ (「Dr. Dosis」)。
- [FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose](https://github.com/FDA/Mechanistic-PK-PD-Model-to-Rescue-Opioid-Overdose) `(R)` — オピオイド誘発性呼吸抑制とナロキソンレスキューレジメンをシミュレートする米国 FDA の機構的 PK/PD モデル。
- [practicefusion/mmecalculator](https://github.com/practicefusion/mmecalculator) `(C#)` — C# ライブラリと API は、フリーテキストの処方箋サインを解析して、1 日あたりの最大モルヒネ ミリグラム当量 (MME) を計算します。
- [jxx123/simglucose](https://github.com/jxx123/simglucose) `(Python)` — FDA 承認の UVA/Padova 1 型糖尿病グルコース - インスリン PK/PD シミュレーターの Python 実装。
- [Perceptus/GlucoSym](https://github.com/Perceptus/GlucoSym) `(JS/Python)` — 閉ループ人工膵臓検査用にヒトのグルコース - インスリン代謝ダイナミクスとインスリン PK をシミュレートします。
- [1paulpo1/uva-padova-glucose-control-system](https://github.com/1paulpo1/uva-padova-glucose-control-system) `(C++/Python)` — CGM およびポンプ ログからのパーソナライズされた UVA/Padova グルコース インスリン PK/PD パラメーターの特定と予測。
- [vivianguilger-lab/PBL_Propofol_Beh](https://github.com/vivianguilger-lab/PBL_Propofol_Beh) `(Julia | Portuguese)` — プロポフォールとレミフェンタニル PK/PD を Windkessel 循環モデルに組み合わせて、麻酔導入中の血圧と BIS を視覚化する教育シミュレータ。
- [ysuzuki1978/remimazolam-eleveld-simulator](https://github.com/ysuzuki1978/remimazolam-eleveld-simulator) `(JS/PWA | Japan)` — 予測された BIS、MOAA/S、活性代謝物の効果を含む Eleveld モデルを実装したレミマゾラム TCI 研究シミュレーター。

<a name="section-7-5"></a>

### 7.5 多コンパートメント追跡と動的キャリブレーション

- [xingqimiao/Kira-HRT-Tracker](https://github.com/xingqimiao/Kira-HRT-Tracker) `(TS | CN/EN)` — 4 つの血中濃度校正推定器 (MAP、EKF、OU-Kalman) と MCP 統合を特徴とするプライバシー最優先の PK トラッカー。
- [LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test](https://github.com/LaoZhong-Mihari/HRT-Recorder-PKcomponent-Test) `(Swift | CN/EN)` — 3 コンパートメント、二相デポ動力学、およびマルチルート吸収モデルを実装するネイティブ Swift PK エンジン。
- [TransmtfTeam/Transmtf-HRT-Tracker](https://github.com/TransmtfTeam/Transmtf-HRT-Tracker) `(TS | CN/EN)` — フリップフロップカイネティクス、3 コンパートメントカスケード吸収、およびベイジアン/EKF キャリブレーションをサポートする Web PK トラッカー。
- [meowhuan/Oyama-s-HRT-Tracker](https://github.com/meowhuan/Oyama-s-HRT-Tracker) `(TS | Multi-lingual)` — リアルタイムの 3 コンパートメント濃度時間曲線と AUC 視覚化のための多言語ローカル Web シミュレーター。
- [Trans-Prism/Trans-Prism](https://github.com/Trans-Prism/Trans-Prism) `(Flutter/JS | Chinese)` — マルチコンパートメントの重ね合わせ PK 曲線シミュレーションと投与タイムラインを備えたクロスプラットフォームの Flutter オフライン ツールキット。
- [WHSAH/estrannaise.js](https://github.com/WHSAH/estrannaise.js) `(JS)` — 任意の投与計画下での 3 コンパートメント エストラジオール PK およびベイズ推論用のクライアント側ブラウザー シミュレーター。
- [danielegabrovec/kinetica](https://github.com/danielegabrovec/kinetica) `(TS/Electron | Italian)` — さまざまなホルモンおよびペプチドの投与スケジュールおよび製剤の下での濃度時間プロファイル用の Windows デスクトップ シミュレーター。
- [Minerva-creator/glucocorticoid-mismatch-estimation](https://github.com/Minerva-creator/glucocorticoid-mismatch-estimation) `(Python/Jupyter | Spanish)` — ウェアラブル信号と簡略化されたグルココルチコイド PK を組み合わせて、生理学的需要と薬物曝露の間の不一致を推定する探索用ノートブック。

---

<a name="section-8"></a>

## 8. PBPK、IVIVE、薬物相互作用、特殊集団

- [Open-Systems-Pharmacology/PK-Sim](https://github.com/Open-Systems-Pharmacology/PK-Sim) `(C#/.NET | Germany)` — 成人、小児、および特殊集団の生理機能を備えた主力のオープンソース全身 PBPK モデリング プラットフォーム。
- [Open-Systems-Pharmacology/MoBi](https://github.com/Open-Systems-Pharmacology/MoBi) `(C#/.NET | Germany)` — カスタム反応ネットワーク用の PK-Sim を補完するマルチスケール バイオシミュレーションおよび機構 QSP/PBPK ツール。
- [Open-Systems-Pharmacology/OSPSuite.Core](https://github.com/Open-Systems-Pharmacology/OSPSuite.Core) `(C#/.NET)` — OSP スイート全体で共有される基礎的なコア計算エンジン、データ構造、およびシミュレーション カーネル。
- [Open-Systems-Pharmacology/OSPSuite-R](https://github.com/Open-Systems-Pharmacology/OSPSuite-R) `(R/C++)` — ヘッドレス PK-Sim/MoBi バッチ シミュレーション、パラメーター スイープ、およびレポート用のプログラム的な R インターフェイス。
- [Open-Systems-Pharmacology/Matlab-Toolbox](https://github.com/Open-Systems-Pharmacology/Matlab-Toolbox) `(MATLAB)` — PK-Sim および MoBi モデルのバッチ シミュレーションとパラメーター識別のためのプログラム的な MATLAB インターフェイス。
- [Open-Systems-Pharmacology/OSPSuite.ReportingEngine](https://github.com/Open-Systems-Pharmacology/OSPSuite.ReportingEngine) `(R)` — OSP PBPK/QSP モデルの標準化された認定ワークフロー、診断、規制レポートを自動化します。
- [Open-Systems-Pharmacology/OSPSuite.ParameterIdentification](https://github.com/Open-Systems-Pharmacology/OSPSuite.ParameterIdentification) `(R)` — PK-Sim および MoBi モデルのプログラムによるパラメーター推定、最適化、不確実性分析。
- [Open-Systems-Pharmacology/TLF-Library](https://github.com/Open-Systems-Pharmacology/TLF-Library) `(R)` — 標準化されたテーブル、リスト、認定数値用のオブジェクト指向 R 視覚化フレームワーク (`tlf`)。
- [Open-Systems-Pharmacology/OSPSuite.RUtils](https://github.com/Open-Systems-Pharmacology/OSPSuite.RUtils) `(R)` — OSP R パッケージ全体で検証、型チェック、およびヘルパー ルーチンを提供する共有ユーティリティ パッケージ。
- [Open-Systems-Pharmacology/OSP-PBPK-Model-Library](https://github.com/Open-Systems-Pharmacology/OSP-PBPK-Model-Library) `(PK-Sim/R)` — 適格なオープンソース PBPK 物質モデルと評価レポートのピアレビュー済みライブラリ。
- [Open-Systems-Pharmacology/OSP-Qualification-Reports](https://github.com/Open-Systems-Pharmacology/OSP-Qualification-Reports) `(Markdown/R)` — プラットフォーム全体の PBPK 認定レポート (DDI、小児科、トランスポーター) を自動コンパイルする集中リポジトリ。
- [Open-Systems-Pharmacology/Qualification-DDI-CYP3A4](https://github.com/Open-Systems-Pharmacology/Qualification-DDI-CYP3A4) `(PK-Sim/R)` — CYP3A4 を介した薬物間相互作用を評価する規制グレードの PBPK 認定プランとデータセット。
- [Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny](https://github.com/Open-Systems-Pharmacology/Pediatric_Qualification_Package_CYP3A4_Ontogeny) `(PK-Sim)` — 乳児から青年までの小児スケーリングとCYP3A4酵素個体発生を検証する正式なOSP資格パッケージ。
- [Open-Systems-Pharmacology/Vancomycin-Model](https://github.com/Open-Systems-Pharmacology/Vancomycin-Model) `(PK-Sim/R)` — GFR媒介腎クリアランスに焦点を当てた全身PBPKモデルとバンコマイシンの評価レポート。
- [Open-Systems-Pharmacology/Voriconazole-Model](https://github.com/Open-Systems-Pharmacology/Voriconazole-Model) `(PK-Sim)` — 非線形代謝とCYP2C19/CYP3A4効果を捉えたボリコナゾールの検証済み全身PBPKモデル。
- [Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI](https://github.com/Open-Systems-Pharmacology/Voriconazole-Tacrolimus-DDGI) `(PK-Sim)` — ボリコナゾールとタクロリムスの臨床的に重要な薬物間相互作用の全身 PBPK モデリング。
- [Open-Systems-Pharmacology/Pregnancy-Models](https://github.com/Open-Systems-Pharmacology/Pregnancy-Models) `(PK-Sim/MoBi)` — 妊娠生理学と母体胎児胎盤移植を組み込んだ全身妊娠 PBPK フレームワーク。
- [Open-Systems-Pharmacology/Lactation-PBPK-model](https://github.com/Open-Systems-Pharmacology/Lactation-PBPK-model) `(MoBi/SQLite)` — 母乳への薬物移行と乳児の全身曝露をシミュレートするための授乳期 PBPK ビルディングブロック。
- [Clinical-Pharmacy-Saarland-University/PBPK-Models](https://github.com/Clinical-Pharmacy-Saarland-University/PBPK-Models) `(PK-Sim/R | Germany)` — ザールランド大学が管理するピアレビュー済みの PBPK および DDI/DDGI モデル リポジトリ。
- [Sanofi-Public/saemixPBPK](https://github.com/Sanofi-Public/saemixPBPK) `(R | France)` — SAEM NLME パラメータ推定を OSP Suite 全身 PBPK/QSP モデルと統合します。
- [esqLABS/esqlabsR](https://github.com/esqLABS/esqlabsR) `(R)` — Excel テンプレートを介してマルチシナリオ OSP Suite PBPK/QSP プロジェクトを管理する標準化された R ワークフロー パッケージ。
- [certara/Simcyp-R-Scripts](https://github.com/certara/Simcyp-R-Scripts) `(R)` — Simcyp シミュレーターをプログラムで制御し、PBPK 出力を解析するための公式 Certara R スクリプト。
- [mba16hk/Simcyp-R-Workflow](https://github.com/mba16hk/Simcyp-R-Workflow) `(R)` — Simcyp PBPK バッチ実行用の ChEMBL/PubChem プロパティをクエリする高スループット R ワークフロー (`SimRFlow`)。
- [USEPA/CompTox-ExpoCast-httk](https://github.com/USEPA/CompTox-ExpoCast-httk) `(R/C)` — 汎用 PBPK モデリング、分配係数、IVIVE 用のハイスループット トキシコキネティクス (`httk`) パッケージ。
- [ScitoVation/plethem](https://github.com/ScitoVation/plethem) `(R/Shiny)` — ハイスループットの PBPK、IVIVE、および逆線量測定用に `httk` と `deSolve` を統合したインタラクティブ Shiny プラットフォーム (`PLETHEM`)。
- [metrumresearchgroup/PBPK_PC](https://github.com/metrumresearchgroup/PBPK_PC) `(R/mrgsolve)` — `mrgsolve` では、組織分配係数 ($K_p$) 法 (Rodgers & Rowland、Berezhkovskiy など) を実装し、ベンチマークします。
- [metrumresearchgroup/pbpk-qsp-mrgsolve](https://github.com/metrumresearchgroup/pbpk-qsp-mrgsolve) `(R/mrgsolve)` — 全身 PBPK および QSP の実践的な `mrgsolve` コード テンプレートとケース スタディを提供するワークショップ リポジトリ。
- [metrumresearchgroup/cptpsp-tutorial-2019](https://github.com/metrumresearchgroup/cptpsp-tutorial-2019) `(R)` — 透明な Poulin & Theil $K_p$ 計算スクリプトを含む、`mrgsolve` PBPK/QSP モデリングのコンパニオン コード。
- [metrumresearchgroup/BayesPBPK-tutorial](https://github.com/metrumresearchgroup/BayesPBPK-tutorial) `(Julia/Stan/R)` — Julia (Turing.jl)、Stan/Torsten、R を使用したオープンソースのベイジアン階層 PBPK モデリング ワークフロー。
- [SystemsForecasting/ManchesterPBPK](https://github.com/SystemsForecasting/ManchesterPBPK) `(R)` — オープンソースのコードファースト全身 PBPK モデル (PBPKedu) は、`rxode2` で透過的に記述されています。
- [matthiaskoenig/sbmlsim](https://github.com/matthiaskoenig/sbmlsim) `(Python | Germany)` — 再現可能な SBML PBPK モデルのために `libRoadRunner` に基づいて構築された Python シミュレーションおよびレポート フレームワーク。
- [matthiaskoenig/glimepiride-model](https://github.com/matthiaskoenig/glimepiride-model) `(Python/SBML | Germany)` — 腎障害、肝硬変、CYP2C9 遺伝学を明示的にモデル化したグリメピリドの全身 SBML PBPK モデル。
- [matthiaskoenig/dapagliflozin-model](https://github.com/matthiaskoenig/dapagliflozin-model) `(Python/SBML | Germany)` — 肝腎機能障害と尿中ブドウ糖排泄を評価するダパグリフロジンの結合 PBPK/PD SBML モデル。
- [ahmedn12/oral-pbpk-model](https://github.com/ahmedn12/oral-pbpk-model) `(Python/R)` — 肝臓の初回通過代謝とタンパク質結合 ($f_u$) 感受性を捕捉するデュアル Python/R 経口 PBPK モデル。
- [mathworks/Chemistry-Cheminformatics-Pharmacokinetics](https://github.com/mathworks/Chemistry-Cheminformatics-Pharmacokinetics) `(MATLAB/Python)` — 経口吸収シミュレーション用に Python/RDKit 記述子と MATLAB SimBiology をブリッジする公式 MathWorks ワークフロー。
- [qurit/PSMA-PBPK-Model-Matlab](https://github.com/qurit/PSMA-PBPK-Model-Matlab) `(MATLAB)` — PSMA 標的放射性医薬品の MATLAB SimBiology/SBML 全身 PBPK モデル。
- [pipetcpt/DallphinDDI](https://github.com/pipetcpt/DallphinDDI) `(R | KR/EN)` — 代謝およびトランスポーター DDI をシミュレートするための学術的な R ベースの生理学的/PBPK モデリング ツール。
- [Clinical-Pharmacy-Saarland-University/ospgsa](https://github.com/Clinical-Pharmacy-Saarland-University/ospgsa) `(R | Germany)` — スカラー PK エンドポイントと完全な濃度時間プロファイルを含む、PK-Sim および MoBi モデルの相関を意識したグローバル感度分析。
- [matthiaskoenig/pkpdsim](https://github.com/matthiaskoenig/pkpdsim) `(Python/SBML | Germany)` — 共有生理学と化合物固有のコンポーネントを組み合わせることにより、モジュール式の全身 PBPK/PD モデルを SBML で構築します。
- [Open-Systems-Pharmacology/Oral-PBBM-Workflow](https://github.com/Open-Systems-Pharmacology/Oral-PBBM-Workflow) `(R/PK-Sim)` — 溶解度評価、in vitro 溶解モデル、PBPK シミュレーションを検証例とともに接続する経口 PBBM ワークフロー。

---

<a name="section-9"></a>

## 9. バイオ医薬品、TMDD、ADC、CAR-T、免疫原性、QSP

- [metrumresearchgroup/bioPBPK](https://github.com/metrumresearchgroup/bioPBPK) `(Julia/R)` — Julia と R における FcRn リサイクリングとリンパ管を備えたコードファースト生物製剤/mAb 全身 PBPK モデル。
- [Open-Systems-Pharmacology/BAY794620-Model](https://github.com/Open-Systems-Pharmacology/BAY794620-Model) `(PK-Sim)` — 高分子の性質を捕捉する抗体薬物複合体 (ADC) BAY-794620 の全身 PBPK モデル。
- [azelys/tce](https://github.com/azelys/tce) `(Julia/MATLAB)` — 二重特異性 T 細胞エンゲージャー (TCE) の結合基準、PK、識別可能性、および最適な制御の機構モデリング。
- [cosbi-research/PBPKmRNABiTE](https://github.com/cosbi-research/PBPKmRNABiTE) `(MATLAB | Italy)` — 輸送、翻訳、および抗体 PK を捕捉する、mRNA にコード化された BiTE がん治療のためのマルチスケール PBPK モデル。
- [cosbi-research/Campanile_et_al_PBPKmRNATherapeutics](https://github.com/cosbi-research/Campanile_et_al_PBPKmRNATherapeutics) `(MATLAB | Italy)` — 脂質ナノ粒子 (LNP) 送達および mRNA にコードされた抗体治療用の SimBiology PBPK フレームワーク。
- [RomanCohort/confluencia](https://github.com/RomanCohort/confluencia) `(Python | CN/EN)` — 初の 6 コンパートメント機構 circRNA PK モデル (RNACTM) を特徴とする、少量サンプルの circRNA 発見プラットフォーム。
- [maximvpolyakov/CAR-T-model](https://github.com/maximvpolyakov/CAR-T-model) `(C++/OpenMP)` — 固形腫瘍におけるCAR-T枯渇、抗原逃避、低酸素症をモデリングする時空間3D結合PDEシミュレーター。
- [BioTender-max/CARTCellEngine](https://github.com/BioTender-max/CARTCellEngine) `(Python)` — CAR-T エフェクター - ターゲットの死滅動態、T 細胞枯渇、反応予測のための Pure-Python ODE パイプライン。
- [compiler-research/CARTopiaX](https://github.com/compiler-research/CARTopiaX) `(C++)` — CAR-T の輸送、浸潤、腫瘍オルガノイドの死滅をモデリングする高性能エージェントベースのプラットフォーム。
- [FDA/TCPro](https://github.com/FDA/TCPro) `(MATLAB)` — 生物製剤の生体外 T 細胞増殖および MHC-II 免疫原性/ADA リスクを予測する米国 FDA の機構ツール。
- [singhharsh1708/QSPAtlas.jl](https://github.com/singhharsh1708/QSPAtlas.jl) `(Julia)` — 公開された PK/PD、QSP、CAR-T 細胞動態モデルを再構築および検証するオープンソースの Julia コレクション。
- [BMSQSP/QSPToolbox](https://github.com/BMSQSP/QSPToolbox) `(MATLAB)` — SimBiology QSP ワークフロー、グローバル感度解析、および VPop キャリブレーションを標準化する BMS MATLAB ツールボックス。
- [feigelman/gQSPsim-release](https://github.com/feigelman/gQSPsim-release) `(MATLAB)` — Genentech SimBiology GUI アプリにより、再現可能な QSP モデルのキャリブレーション、仮想集団の生成、および診断が可能になります。
- [pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP](https://github.com/pfizer-opensource/integrated-qsp-vpop-onco-efficacy-CPT-PSP) `(MATLAB)` — ファイザー QSP 仮想母集団フレームワークとメトロポリス・ヘイスティングス サンプリングおよび長期的な腫瘍学有効性キャリブレーション。
- [popellab/QSPIO-TNBC](https://github.com/popellab/QSPIO-TNBC) `(MATLAB)` — 腫瘍と免疫の相互作用とチェックポイント療法をモデル化する機構的なマルチスケール免疫腫瘍学 QSP プラットフォーム。
- [NVIDIA-BioNeMo/nvQSP](https://github.com/NVIDIA-BioNeMo/nvQSP) `(C++/CUDA/Python)` — 超高速、大規模な QSP VPop シミュレーションのための、NVIDIA BioNeMo の GPU アクセラレートされたスティッフ ODE ソルバー ライブラリ。
- [SciML/Catalyst.jl](https://github.com/SciML/Catalyst.jl) `(Julia)` — 機械的 QSP モデルを高性能 ODE/SDE/ジャンプ ソルバーにコンパイルするシンボリック リアクション ネットワーク DSL。
- [pysb/pysb](https://github.com/pysb/pysb) `(Python)` — 反応ネットワークと ODE を生成するモジュラー生化学シグナル伝達および QSP モデルのためのルールベースの Python フレームワーク。
- [sys-bio/tellurium](https://github.com/sys-bio/tellurium) `(Python)` — アンチモン モデル定義と libRoadRunner SBML シミュレーションを組み合わせた Python システム バイオロジーと QSP 環境。
- [copasi/COPASI](https://github.com/copasi/COPASI) `(C++)` — SBML QSP の決定論的/確率論的シミュレーションとパラメータ推定をサポートするオープンソースの Complex Pathway Simulator。
- [cosbi-research/QSPcc](https://github.com/cosbi-research/QSPcc) `(Java/C | Italy)` — COSBI とトレント大学のコンパイラーは、MATLAB 科学モデルを QSP シミュレーションを繰り返すために最適化された C に変換します。

---

<a name="section-10"></a>

## 10. 臨床薬理・ファーマコメトリクスにおける AI、ML、SciML、RL

<a name="section-10-1"></a>

### 10.1 LLM エージェント、MCP、RAG、知識抽出

- [PeterBloomingdale/pmxagent](https://github.com/PeterBloomingdale/pmxagent) `(R/Python/Docker)` — R ファーマコメトリクス機能を REST API および LLM 用の MCP サーバーとして公開するオープンソースのエージェント プラットフォーム。
- [MomentumMetrix/PK_Claude](https://github.com/MomentumMetrix/PK_Claude) `(R/Claude Code)` — AI を活用した集団 PK 分析とスクリプト作成のために、Claude Code を薬効ワークフローに統合します。
- [MomentumMetrix/RstudioMCP](https://github.com/MomentumMetrix/RstudioMCP) `(TS/R)` — RStudio IDE 用の MCP サーバー。LLM エージェントが R 薬効スクリプトを実行し、診断プロットをキャプチャできるようにします。
- [pharmacometricsai/nonmem-library](https://github.com/pharmacometricsai/nonmem-library) `(NONMEM/MD)` — コーディング ベンチマークとして LLM と共同開発およびデバッグされた、NONMEM PopPK/PD 制御ストリームの厳選されたライブラリ。
- [VirtualPatientEngine/AIAgents4Pharma](https://github.com/VirtualPatientEngine/AIAgents4Pharma) `(Python)` — システム薬理学モデルのクエリとシミュレーションを行うためのオープンソース LLM エージェント スイート (Talk2BioModels を含む)。
- [openpharma-org/fda-mcp](https://github.com/openpharma-org/fda-mcp) `(TS)` — LLM エージェントを openFDA 医薬品ラベル、FAERS、オレンジブック、パープルブックに直接接続する MCP サーバー。
- [Slow-Walker66/PK-Sim-Mobi-RAG-Tool](https://github.com/Slow-Walker66/PK-Sim-Mobi-RAG-Tool) `(Python | CN/EN)` — ローカル RAG アシスタントは、PK-Sim および MoBi の技術文書のインデックス作成と、PBPK トラブルシューティングのための構成要素を作成します。
- [lfcypo/hrt-pk-mcp](https://github.com/lfcypo/hrt-pk-mcp) `(Python/MCP | Chinese)` — AI エージェントの線量ログとクエリ用のマルチコンパートメント PK アルゴリズムをラップする標準 Python MCP サーバー。
- [kimmingul/clinical-pharmacology-study-protocol-development](https://github.com/kimmingul/clinical-pharmacology-study-protocol-development) `(Claude Plugin | KR/EN)` — Claude Code プラグインは、臨床薬理学者がフェーズ 1 プロトコル (FIH、SAD/MAD、DDI) および ICF を作成するのを支援します。
- [QSong-github/DrugClaw](https://github.com/QSong-github/DrugClaw) `(Python)` — 証拠に基づいた DDI、薬理ゲノミクス (PGx)、ADR、および FDA ラベル インテリジェンスのための LangGraph エージェント RAG ランタイム。
- [gadevito/LLMDDI](https://github.com/gadevito/LLMDDI) `(Python)` — 知識の抽出、LLM の微調整、薬物間相互作用 (DDI) 予測のベンチマークのためのパイプライン。
- [reddy-nithin/TruPharma-Clinical-Intelligence](https://github.com/reddy-nithin/TruPharma-Clinical-Intelligence) `(Python)` — ハイブリッド RAG アプリは、FDA の公式医薬品ラベルを解析し、臨床安全性 Q&A のための FAERS シグナルを相互参照します。
- [nikhilreddy00/pharma-agent](https://github.com/nikhilreddy00/pharma-agent) `(Python)` — Autonomous LangGraph + ChromaDB エージェント RAG は、FDA ラベル、PubMed、DDI クエリのガイドラインを相互参照します。
- [Genentech/CLADD](https://github.com/Genentech/CLADD) `(Python)` — Genentech の RAG で強化されたマルチエージェント LLM システムは、分子特性推論のために生物医学知識ベースをクエリします。
- [PKPDAI/PKDocClassifier](https://github.com/PKPDAI/PKDocClassifier) `(Python)` — NLP/ML バイナリ テキスト分類器は、in vivo PK パラメータ研究のための生物医学文献を自動的にスクリーニングします。
- [dueyama/pmda-pk-curve-viewer](https://github.com/dueyama/pmda-pk-curve-viewer) `(TS/Next.js | JP/EN)` — 公式の日本の PMDA 添付文書 XML ファイルを解析して、PK パラメーターを抽出し、推定濃度曲線をプロットします。
- [pablosierrafernandez/FarmacoDB](https://github.com/pablosierrafernandez/FarmacoDB) `(Python | Spanish)` — LLM 支援のテキスト マイニング パイプラインは、半減期予測モデルを使用してマルチソース PK データ (>1,000 の薬物) を標準化します。
- [valentinnavalos/pharmawatch-api](https://github.com/valentinnavalos/pharmawatch-api) `(API | Spanish)` — 処方箋のチェックと PK 薬物間相互作用分析を提供するファーマコビジランス REST API。
- [PharMolix/OpenBioMed](https://github.com/PharMolix/OpenBioMed) `(Python | CN/EN)` — 組み込みの ADMET 予測ツールと DDI 分析ツールを備えたマルチモーダル生物医学 LLM およびエージェント フレームワーク。
- [datamllab/CAi_copilot](https://github.com/datamllab/CAi_copilot) `(Python | CN/EN)` — クリアランス、吸収、代謝、毒性スクリーニングのために ADMET-AI を統合した自然言語ドラッグデザインエージェント。
- [bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck](https://github.com/bazpardazesh-org/Rakhshai-Drug-Interaction-LabelCheck) `(Python/FastAPI | Persian guide)` — RxNorm を使用して医薬品名を正規化し、FDA 医薬品ラベルから相互作用の証拠を [Persian guide from the developers](https://rakhshai.com/news/%D9%85%D8%B9%D8%B1%D9%81%DB%8C-%DA%A9%D8%AA%D8%A7%D8%A8%D8%AE%D8%A7%D9%86%D9%87-%D9%85%D9%86%D8%A8%D8%B9-%D8%A8%D8%A7%D8%B2-rakhshai-drug-interaction-labelcheck/) で抽出します。
- [vincenzomy03/Drug-Interactions-Predictor](https://github.com/vincenzomy03/Drug-Interactions-Predictor) `(Python | Italian)` — バーリ大学の教育プロジェクトでは、ChEBI オントロジー機能とランダム フォレストを組み合わせて薬物間相互作用の重症度を分類しています。

<a name="section-10-2"></a>

### 10.2 PINN、ニューラル常微分方程式、UDE、SciML

- [jameslu01/Neural_PK](https://github.com/jameslu01/Neural_PK) `(Python/PyTorch)` — Neural ODE を、NLME および LSTM に対してベンチマークされた、目に見えない投与計画にわたる臨床 PK 予測に適用します。
- [TommyGiak/pharmacoNODE](https://github.com/TommyGiak/pharmacoNODE) `(Python/PyTorch)` — 患者の共変量を使用した長期的な PK 濃度-時間予測のためのニューラル ODE コードベース。
- [emotionor/UniPKModel](https://github.com/emotionor/UniPKModel) `(Python/PyTorch)` — 一般化可能なデータ駆動型 PK 曲線予測のための事前トレーニングされた重みを備えた解釈可能な Neural ODE フレームワーク。
- [FraunhoferChalmersCentre/neuralODEpopulation](https://github.com/FraunhoferChalmersCentre/neuralODEpopulation) `(Python)` — トランスフォーマー、ニューラル ODE、VAE ランダム効果と VPC を組み合わせたエンドツーエンドのポピュレーション PMx パイプライン。
- [Janssena/DeepCompartmentModels.jl](https://github.com/Janssena/DeepCompartmentModels.jl) `(Julia)` — 共変量学習のためにコンパートメント ODE 制約とニューラル ネットワークを組み合わせたディープ コンパートメント モデル。
- [PumasAI-Labs/DeepPumas_workshop_2026_PAGE](https://github.com/PumasAI-Labs/DeepPumas_workshop_2026_PAGE) `(Julia)` — PopPK/PD モデルにニューラル ODE および UDE を埋め込む DeepPumas (DeepNLME) をデモンストレーションする公式 PAGE ワークショップ。
- [SCAI-BIO/MMPK-SciML](https://github.com/SCAI-BIO/MMPK-SciML) `(Python/Julia)` — フラウンホーファー SCAI リポジトリは、腫瘍学 PK 予測のために機械論的な PopPK および古典的な ML に対して SciML をベンチマークしています。
- [NazAhmadi/CMINNs](https://github.com/NazAhmadi/CMINNs) `(Python/JAX)` — 異常拡散と時間変化する PK/PD を捕捉するコンパートメント モデル情報型ニューラル ネットワーク (PINN/fPINN)。
- [yapici/open-pk-pinn](https://github.com/yapici/open-pk-pinn) `(Python/PyTorch)` — 公開されている in vivo PK データに対する、オープンで再現可能なコンパートメント Physics-Informed Neural Network (CMT-PINN) ベンチマーク。
- [novainsilico/vpop-calibration](https://github.com/novainsilico/vpop-calibration) `(Python)` — NLME 推論を ML サロゲート モデルと組み合わせることで、QSP 仮想母集団のキャリブレーションを高速化します。

<a name="section-10-3"></a>

### 10.3 精密投与と TDM に向けた強化学習・深層学習

- [hamilton-health-sciences/warfarin](https://github.com/hamilton-health-sciences/warfarin) `(Python/PyTorch)` — COMBINE-AF 試験データに基づいてトレーニングされたオフラインディープ RL (`smdbcq`) は、ワルファリンの連続投与を最適化します。
- [rudra2112/Warfarin-Dosage-Prediction](https://github.com/rudra2112/Warfarin-Dosage-Prediction) `(Python)` — 臨床および遺伝子型の特徴を備えた個別のワルファリン投与のためのコンテキスト マルチアーム バンディット (Linear-UCB) RL。
- [karneslab/warfarin-machinelearning](https://github.com/karneslab/warfarin-machinelearning) `(R)` — 薬理遺伝学および臨床共変量を使用して、安定したワルファリン維持用量を予測する機械学習スクリプト。
- [lucis-e/PopPBPK-RL_Bnzpril](https://github.com/lucis-e/PopPBPK-RL_Bnzpril) `(Python/R)` — 腎障害コホートにおけるベナゼプリル投与を最適化するために、母集団 PBPK を強化学習と統合します。
- [FatemehRabie/chemotherapy](https://github.com/FatemehRabie/chemotherapy) `(Python)` — 3D 腫瘍 PDE シミュレーターとジム/SB3 を組み合わせて、個別化された化学療法投与の物理学ガイドによる深い RL を実現します。
- [ZhiGroup/PK-RNN](https://github.com/ZhiGroup/PK-RNN) `(Python)` — バンコマイシンの TDM 予測に長期的な EHR 投与/検査記録を利用するリカレント ニューラル ネットワーク (PK-RNN-V)。
- [BingyuMao/vanco_2cm](https://github.com/BingyuMao/vanco_2cm) `(Python)` — 解釈可能なバンコマイシン予測のためのハイブリッド自己回帰 RNN + 機械的 2 コンパートメント PK ヘッド (PKRNN-2CM)。
- [Yunwoolee17/Vancomycin_prediction_AI](https://github.com/Yunwoolee17/Vancomycin_prediction_AI) `(Python | Korea)` — 目標 AUC (400 ～ 600 mg·h/L) を達成するための初期バンコマイシン用量を予測する SHAP 説明可能性を備えた ML パイプライン。
- [y-babdalla/tacrolimus_predictions](https://github.com/y-babdalla/tacrolimus_predictions) `(Python/PyTorch)` — タクロリムスのトラフ予測のための合成データ拡張を備えたエンドツーエンドの注意/時間認識 LSTM パイプライン。
- [huiyum/tac_dose_adjustments](https://github.com/huiyum/tac_dose_adjustments) `(Python/Streamlit)` — タクロリムスのトラフ予測と用量調整のためのモジュラー GRU 深層学習パイプラインと Streamlit アプリ。
- [sebboie/aptt-prediction](https://github.com/sebboie/aptt-prediction) `(Python)` — リカレント ニューラル ネットワーク予測により、IV ヘパリン療法中に部分トロンボプラスチン時間 (aPTT) の軌跡が活性化されました。
- [jbwoillard/daptomycine_first_dose](https://github.com/jbwoillard/daptomycine_first_dose) `(R | France)` — ダプトマイシンの初期投与量を推定するための、機械学習アプローチと Pmetrics ノモグラムを比較したペーパーコンパニオンコード。

<a name="section-10-4"></a>

### 10.4 ファーマコメトリクス自動化、ML による共変量解析、合成データ

- [certara/pyDarwin](https://github.com/certara/pyDarwin) `(Python)` — GA、RF、GBRT、ガウス過程、PSO を使用して、NONMEM/NLME PopPK/PD の構造および共変量の選択を自動化します。
- [gengbo-genentech/Pharm-AutoML](https://github.com/gengbo-genentech/Pharm-AutoML) `(Python)` — Genentech の CPT:PSP AutoML フレームワークは、臨床薬理学のエンドツーエンドのモデリングと解釈を合理化します。
- [Janssena/pkSHAP](https://github.com/Janssena/pkSHAP) `(Python/Julia)` — SHAP 値を ML モデルに適用して、PK モデリングにおける患者の共変量の最適な数学的関数形式を推論します。
- [AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-](https://github.com/AstraZeneca/Stochastic-gates-for-covariate-selection-in-population-pharmacokinetics-modelling-) `(Python)` — 微分可能な確率的ゲートのニューラル特徴選択を使用して、PopPK 共変量スクリーニングを自動化および高速化します。
- [wahlquisty/learning-pharmacometric-covariate-structures](https://github.com/wahlquisty/learning-pharmacometric-covariate-structures) `(Julia)` — 自動薬理学的共変量構造発見のためのニューラルシンボリック回帰プロトタイプ。
- [iasiimwe/unite4tb_ml](https://github.com/iasiimwe/unite4tb_ml) `(R/Python)` — PopPK における高次元 SNP 共変量の代入と選択について、従来の PMx/GWAS に対して ML をベンチマークします。
- [jbwoillard/synthetic_data_pharmacogenetics](https://github.com/jbwoillard/synthetic_data_pharmacogenetics) `(R/Python)` — 臨床薬理学コホート向けのプライバシーを保護する合成患者データ ジェネレーター (アバター、VAE、CTGAN) を評価します。

<a name="section-10-5"></a>

### 10.5 ML/DL によるヒト PK・ADME 予測

- [Novartis/DeepCt](https://github.com/Novartis/DeepCt) `(Python)` — SMILES から完全な血漿濃度-時間プロファイルとコンパートメント PK を予測するノバルティスの深層学習フレームワーク。
- [srijitseal/PKSmart](https://github.com/srijitseal/PKSmart) `(Python)` — 化学記述子と予測動物 PK を組み合わせて、ヒト CL、Vdss、t1/2、および fu を予測する 2 段階の ML パイプライン。
- [swansonk14/admet_ai](https://github.com/swansonk14/admet_ai) `(Python)` — TDC ベンチマークでトレーニングされた高速 Chemprop ベースの GNN プラットフォームは、40 以上の ADMET および PK 特性を大規模に予測します。
- [xli7654321/MMPK](https://github.com/xli7654321/MMPK) `(Python)` — ヒトの口腔 PK (CL/F、Vz/F、t1/2、AUC、F) を予測するサブ構造クロスアテンションを備えたマルチモーダル深層学習フレームワーク。
- [xtalpi-xic/pk-model](https://github.com/xtalpi-xic/pk-model) `(Python)` — GNN (Chemprop/D-MPNN) とアンサンブル ML を PBPK ワークフローと組み合わせて、ヒト小分子 PK を予測します。
- [dreadlesss/pharmacokinetic_prediction](https://github.com/dreadlesss/pharmacokinetic_prediction) `(Python)` — 1,352 の化合物からヒト IV PK パラメーター (CL、Vd、t1/2、MRT、fu) を予測する勾配ブースト決定木。
- [eugenebang/ADME-DL](https://github.com/eugenebang/ADME-DL) `(Python)` — 逐次的な ADME PK ガイドによるマルチタスク学習を通じて分子基礎モデルを強化します。
- [Sanofi-Public/DMPK-US-ML-mTPA](https://github.com/Sanofi-Public/DMPK-US-ML-mTPA) `(Python)` — 最小限の PBPK/TMDD をツリーベースの ML 分類子と統合して、初期の mAb ターゲット薬理および PK/PD の実現可能性を評価します。
- [UFPBPK/Nano-AI-PBPK-G1](https://github.com/UFPBPK/Nano-AI-PBPK-G1) `(Python/R)` — ナノ粒子腫瘍送達と組織薬物動態を予測する AI 支援 PBPK モデリング フレームワーク。
- [molecularinformatics/Computational-ADME](https://github.com/molecularinformatics/Computational-ADME) `(Python)` — in vitro ADME エンドポイントでの ML/DL の前向き検証のための Biogen の産業ベンチマーク コードとデータセット。
- [OpenADMET/openadmet-models](https://github.com/OpenADMET/openadmet-models) `(Python)` — 再現可能な ADMET および DMPK エンドポイント予測のための、スケーラブルなオープンサイエンス ML アーキテクチャとパイプライン。
- [abinittio/CYP450-Metabolism-Predictor](https://github.com/abinittio/CYP450-Metabolism-Predictor) `(Python)` — ChEMBL でトレーニングされたマルチタスク GNN は、DDI 責任スクリーニングのために 5 つの主要な CYP450 アイソフォームにわたる阻害を予測します。
- [CDDLeiden/PK-in-generative-drug-design](https://github.com/CDDLeiden/PK-in-generative-drug-design) `(Python)` — Lombardo ヒト IV PK データセットを、生成医薬品設計用の QSP/PK モデリング パイプラインと統合します。
- [ArashMa-oss/Fraction-Unbound-ML](https://github.com/ArashMa-oss/Fraction-Unbound-ML) `(Python/Jupyter | Iran)` — 分子記述子と指紋から血漿非結合画分を推定するシャヒド・ベヘシュティ医科大学の研究ノート。

---

<a name="section-11"></a>

## 11. オープンな臨床 PK データ、ベンチマーク、リソース集

- [matthiaskoenig/pkdb](https://github.com/matthiaskoenig/pkdb) `(Python/Django | Germany)` — API を介して臨床 PK 曲線、遺伝子型、臓器障害を収集する FAIR オープン薬物動態データベース (PK-DB)。
- [Open-Systems-Pharmacology/Database-for-observed-data](https://github.com/Open-Systems-Pharmacology/Database-for-observed-data) `(Excel/CSV)` — PBPK 認定のための文献から厳選された、デジタル化された臨床 PK 濃度-時間プロファイルと DDI データセット。
- [nlmixr2/nlmixr2data](https://github.com/nlmixr2/nlmixr2data) `(R)` — `nlmixr2`/`rxode2` の標準ベンチマークおよびチュートリアル PopPK/PD データセット (1 および 2 コンパートメントのボーラス/注入)。
- [dpastoor/PKPDdatasets](https://github.com/dpastoor/PKPDdatasets) `(R)` — M&S のベンチマークと教育のために、すぐに使用できる厳選された薬物動態および薬力学のデータセット。
- [billdenney/PKdata](https://github.com/billdenney/PKdata) `(R)` — NCA および PK ソフトウェア実装を検証するために構造化された、実際およびシミュレートされた 1 回/複数回用量の PK データセット。
- [mims-harvard/TDC](https://github.com/mims-harvard/TDC) `(Python)` — スキャフォールド分割とリーダーボードを備えた標準化された AI 対応 ADME/PK ベンチマーク データセット (CL、t1/2、Caco-2、PPB、CYP)。
- [mindrank-ai/PharmaBench](https://github.com/mindrank-ai/PharmaBench) `(Python/Data)` — 吸収、PPB、BBB、CYP、クリアランスをカバーする、クリーン化され LLM でマイニングされた ADMET および PK プロパティのベンチマーク スイート。
- [isop-phmx/awesome-pharmacometrics](https://github.com/isop-phmx/awesome-pharmacometrics) `(Markdown)` — ISoP が管理する薬理大学のプログラム、ジャーナル、会議、チュートリアル、教科書のディレクトリ。
- [AIML-SIG/awesome-ai-ml-pharmacometrics](https://github.com/AIML-SIG/awesome-ai-ml-pharmacometrics) `(Markdown)` — 薬理分析、PBPK、QSP に関する AI/ML 論文、ツール、リソースの厳選されたコミュニティ リスト。

---

<a name="section-12"></a>

## 12. 多言語の公開教材とワークショップ

- [PumasAI-Labs/PumasIntroTutorial-ContinuousData](https://github.com/PumasAI-Labs/PumasIntroTutorial-ContinuousData) `(Julia/Quarto)` — PumasAI の公式オープン チュートリアル。臨床 PK 準備、FDA/EMA と連携した NCA、Julia での連続データ ワークフローをカバーしています。
- [asancpt/book-ncar](https://github.com/asancpt/book-ncar) `(Bookdown | Korean)` — R で実践的な NCA と生物学的同等性評価を教えるオープンソースの韓国語教科書。
- [asancpt/nmw-nonmem](https://github.com/asancpt/nmw-nonmem) `(R/NONMEM | KR/EN)` — R と NONMEM の橋渡しとなる NLME 推定アルゴリズム (FO/FOCE/FOCE-I) を実証する教育用コード。
- [AMC-CPT/PKwR](https://github.com/AMC-CPT/PKwR) `(R/Shiny | KR/EN)` — 再現可能なスクリプトとバンコマイシン TDM Shiny アプリを備えた R を使用した薬物動態のコンパニオン リポジトリ。
- [AMC-CPT/PMx](https://github.com/AMC-CPT/PMx) `(R/NONMEM | KR/EN)` — 検証済みの NONMEM 制御ストリームと R コードを備えた、NONMEM および R を使用したファーマコメトリクスのコンパニオン リポジトリ。
- [pipetcpt/basic](https://github.com/pipetcpt/basic) `(Bookdown/NONMEM | Korean)` — PIPET の初心者薬理計量ワークショップでは、NONMEM コーディング、データセットの準備、共変量、PK-PD リンケージをカバーします。
- [pipetcpt/pharmapk](https://github.com/pipetcpt/pharmapk) `(Bookdown | Korean)` — 医薬品開発のための ADME、クリアランス、流通、NCA、コンパートメント PK について説明した開いた教科書。
- [pipetcpt/book-poppk](https://github.com/pipetcpt/book-poppk) `(Bookdown | Korean)` — 韓国の MFDS 人口薬物動態規制ガイドラインと検証実践を Web ベースで編集。
- [pipetcpt/capstone-qsp](https://github.com/pipetcpt/capstone-qsp) `(R/Shiny | KR/EN)` — Capstone プロジェクトは、機械的な QSP ODE モデルをインタラクティブな R Shiny ダッシュボードに変換する方法を示しています。
- [matthiaskoenig/course-pharmacokinetic-modelling](https://github.com/matthiaskoenig/course-pharmacokinetic-modelling) `(Python/Jupyter | DE/EN)` — コンパートメント PK、PBPK、および投与の最適化をカバーする大学レベルのインタラクティブな Jupyter Notebook コース。
- [Clinical-Pharmacy-Saarland-University/RTutorial](https://github.com/Clinical-Pharmacy-Saarland-University/RTutorial) `(R Markdown | DE/EN)` — ザールランド大学による臨床薬学および薬効データ分析のための構造化された R チュートリアル。
- [Kalo0m/pharmacocinetique](https://github.com/Kalo0m/pharmacocinetique) `(TS | French)` — 基本的な薬物動態の概念を学習および計算するためのフランス語の教育 Web アプリです。
- [douglasufs/matematica-aplicada-ciencias-farmaceuticas](https://github.com/douglasufs/matematica-aplicada-ciencias-farmaceuticas) `(OER | Portuguese)` — 薬学の数学、希釈、生物学的同等性、および計算薬物動態をカバーするポルトガルの OER 教科書。
- [Maitre-Vivi1/Pharmaco](https://github.com/Maitre-Vivi1/Pharmaco) `(R/MLXTRAN | French)` — フランスの教材と非線形混合効果 PK/PD モデリングの実例を使用した ENSAI コースワーク。
- [asalber/ecuaciones-diferenciales-practicas-julia](https://github.com/asalber/ecuaciones-diferenciales-practicas-julia) `(Julia/Quarto | Spanish)` — Julia での薬物動態学的投与演習を含むスペイン語の微分方程式ワークブック。
- [Geovana28/farmacocinetica](https://github.com/Geovana28/farmacocinetica) `(JS | Portuguese)` — 経口ボーラス投与と IV ボーラス投与、反復投与、個人差を比較するインタラクティブな 1 コンパートメント教育シミュレーター。
- [Clinical-Pharmacy-Saarland-University/PKSimulator](https://github.com/Clinical-Pharmacy-Saarland-University/PKSimulator) `(R/Shiny | Germany)` — ザールランド大学の教育用シンプルな薬物動態シミュレーション用の光沢のあるアプリケーション。
- [yoshihirokuroki/pop-pk-modeling-simulation-hands-on](https://github.com/yoshihirokuroki/pop-pk-modeling-simulation-hands-on) `(R/Quarto | Japanese)` — 日本語の`nlmixr2`および`rxode2`ワークショップでは、コンパートメント選択、共変量、およびシミュレートされたモノクローナル抗体PKデータによる診断を扱います。
- [ichihara0416-design/PKsim-Shiny_J](https://github.com/ichihara0416-design/PKsim-Shiny_J) `(R/Shiny | Japanese/English)` — リニア 1 コンパートメント PK 用のバイリンガル教育用 Shiny シミュレーター。
- [ichikawalab/ct-contrast-simulator](https://github.com/ichikawalab/ct-contrast-simulator) `(JS | Japanese/English)` — Bae 全身コンパートメント モデルを使用して血管および臓器の強調曲線をプロットするバイリンガル CT コントラスト教育シミュレータ。
- [SimuOstasis/im-human-public](https://github.com/SimuOstasis/im-human-public) `(Python | Russian)` — 吸収、排出、濃度追跡のための PK コンポーネントを備えたロシア語の研究および教育シミュレーター。

---

## 免責事項

本ディレクトリは、情報提供と教育を目的として、公開 GitHub リポジトリを個人が独自に選定したものです。選定内容や見解は著者個人のものであり、勤務先や所属組織の見解を代表するものではありません。リポジトリの掲載は、ソフトウェア、提供元、または臨床での投与方法の承認、検証、推奨を意味せず、医療上または規制上の助言にも当たりません。利用前に各リポジトリのライセンス、検証状況、規制への適合性を確認してください。
