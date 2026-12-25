---
license: cc-by-4.0
language: [en, zh, ja, fr, es]
tags: [traditional-chinese-medicine, computational-tcm, knowledge-graph, bibliometrics, mcp]
pretty_name: TCM Index Hub
---

[English](README.md) | [简体中文](README.zh-CN.md) | [繁體中文](README.zh-TW.md) | [日本語](README.ja.md) | [Français](README.fr.md) | [Español](README.es.md)

# TCM Index Hub · 中医药产业主题索引与结构化数据平台

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-blue.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Website: tcmindex.top](https://img.shields.io/badge/Website-tcmindex.top-2ea44f.svg)](https://www.tcmindex.top)
<!-- DOI_BADGE:HF -->
[![Hugging Face DOI](https://img.shields.io/badge/DOI%20(HF)-10.57967%2Fhf%2F12804-FFD21E.svg)](https://doi.org/10.57967/hf/12804)
<!-- DOI_BADGE:KAGGLE -->
[![Kaggle DOI](https://img.shields.io/badge/DOI%20(Kaggle)-10.34740%2FKAGGLE%2FDSV%2F25032714-20BEFF.svg)](https://doi.org/10.34740/KAGGLE/DSV/25032714)
<!-- DOI_BADGE:ZENODO_DYNAMIC -->
[![DOI](https://zenodo.org/badge/github/1511380235.svg)](https://zenodo.org/badge/latestdoi/1511380235)
<!-- DOI_BADGE:HUB -->
<!-- Zenodo concept DOI - PENDING (optional) -->
<!-- DOI_BADGE:FORMULA -->
<!-- Zenodo formulas DOI - PENDING (optional) -->
<!-- DOI_BADGE:DISEASE -->
<!-- Zenodo diseases DOI - PENDING (optional) -->
<!-- DOI_BADGE:SYNDROME -->
<!-- Zenodo syndromes DOI - PENDING (optional) -->
<!-- DOI_BADGE:HERB -->
<!-- Zenodo herbs DOI - PENDING (optional) -->

> 計算中医学のための4ドメイン別レビュー論文コーパスの多言語・オープンサイエンス総索引 —— 世界的な発信、AIエージェント連携、DOI取得に対応。

## 多言語ポータル・カテゴリ索引（Multilingual Portals & Category Index）

統一ルーティング：`https://www.tcmindex.top/www/{lang}/{function}/{target}.html`。対応ロケール：`en`、`zh-CN`、`zh-TW`、`ja`、`fr`、`es`。

### 6言語 × 主要ポータル行列

各行が1ロケール、各セルがそのロケールの機能入口への直接リンクです。

| 言語 | ホーム | 中醫專題 | 学術レビュー | 全体検索 | 開発者 API | 料金 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

### 4大ドメイン分類への直接リンク

本 README のドメインリンクは既定で `ja`（`/www/ja/...`）を指します。上の行列でロケールを切り替えてください。

| ドメイン | 英語リポジトリ Slug | API `domain_id` | テーマポータル | レビュー一覧 |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/ja/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/ja/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/ja/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/ja/papers/herb/index.html) |

## 詳細カテゴリポータル（Deep Category Portals）

以下のリンクは本 README のロケール `ja` に合わせて動的に生成しています。カテゴリ URL はすべてサイト公開済みの sitemap ホワイトリスト（`website/public/sitemap_core.xml`）由来で、選択した slug は `theme_label_stats` の実体数が最多の実在する高頻度カテゴリです（架空 slug はありません）。検索ショートカットは実在の `search/index.html?q=...` パラメータを使用します。

### 4コーパス・レビュー一覧

| コーパス | レビュー一覧 |
| :--- | :--- |
| Formula | [Reviews](https://www.tcmindex.top/www/ja/papers/formula/index.html) |
| Disease | [Reviews](https://www.tcmindex.top/www/ja/papers/disease/index.html) |
| Syndrome | [Reviews](https://www.tcmindex.top/www/ja/papers/syndrome/index.html) |
| Herb | [Reviews](https://www.tcmindex.top/www/ja/papers/herb/index.html) |

### 高頻度テーマカテゴリページ

カテゴリページは実在のルート `/www/{lang}/themes/{domain}/{slug}.html` に従います。`Entities` は各カテゴリの索引実体数です。

| ドメイン | カテゴリ Slug（実在） | 実体数 | カテゴリページ |
| :--- | :--- | ---: | :--- |
| `formula` | `F1__清热剂` | 11,236 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F1__%E6%B8%85%E7%83%AD%E5%89%82.html) |
| `formula` | `F1__温里剂` | 9,558 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F1__%E6%B8%A9%E9%87%8C%E5%89%82.html) |
| `formula` | `F1__补益剂` | 9,018 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F1__%E8%A1%A5%E7%9B%8A%E5%89%82.html) |
| `formula` | `F1__清热解毒剂` | 4,322 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F1__%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92%E5%89%82.html) |
| `formula` | `F1__解表剂` | 2,986 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F1__%E8%A7%A3%E8%A1%A8%E5%89%82.html) |
| `formula` | `F5__清热主导型` | 35,815 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F5__%E6%B8%85%E7%83%AD%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F5__补益主导型` | 17,864 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F5__%E8%A1%A5%E7%9B%8A%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F4__归肝经` | 48,962 | [Category page](https://www.tcmindex.top/www/ja/themes/formula/F4__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `disease` | `Dis1__皮肤科` | 2,142 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis1__%E7%9A%AE%E8%82%A4%E7%A7%91.html) |
| `disease` | `Dis1__中医内科` | 1,824 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__消化内科` | 1,531 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis1__%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__急诊科` | 1,829 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis1__%E6%80%A5%E8%AF%8A%E7%A7%91.html) |
| `disease` | `Dis1__中医外科` | 1,681 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%A4%96%E7%A7%91.html) |
| `disease` | `Dis2__ICD_R_类` | 1,633 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis2__ICD_R_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_L_类` | 1,602 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis2__ICD_L_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_K_类` | 1,156 | [Category page](https://www.tcmindex.top/www/ja/themes/disease/Dis2__ICD_K_%E7%B1%BB.html) |
| `syndrome` | `Syn1__脾系病证` | 31,836 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn1__%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肝系病证` | 28,266 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn1__%E8%82%9D%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__心系病证` | 22,433 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn1__%E5%BF%83%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肺系病证` | 19,106 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn1__%E8%82%BA%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肾系病证` | 17,295 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn1__%E8%82%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__大肠系病证` | 7,319 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn2__%E5%A4%A7%E8%82%A0%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__经络系病证` | 6,841 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/Syn2__%E7%BB%8F%E7%BB%9C%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `label__累及脾` | 31,836 | [Category page](https://www.tcmindex.top/www/ja/themes/syndrome/label__%E7%B4%AF%E5%8F%8A%E8%84%BE.html) |
| `herb` | `Herb1__归肝经` | 12,286 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb1__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `herb` | `Herb1__归肺经` | 9,230 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb1__%E5%BD%92%E8%82%BA%E7%BB%8F.html) |
| `herb` | `Herb1__归胃经` | 9,129 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb1__%E5%BD%92%E8%83%83%E7%BB%8F.html) |
| `herb` | `Herb1__归脾经` | 8,384 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb1__%E5%BD%92%E8%84%BE%E7%BB%8F.html) |
| `herb` | `Herb3__影响CYP_A` | 22,444 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_A.html) |
| `herb` | `Herb3__影响CYP_C` | 21,924 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_C.html) |
| `herb` | `Herb3__影响P-gp` | 21,920 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/Herb3__%E5%BD%B1%E5%93%8DP-gp.html) |
| `herb` | `label__归肝经__平` | 4,034 | [Category page](https://www.tcmindex.top/www/ja/themes/herb/label__%E5%BD%92%E8%82%9D%E7%BB%8F__%E5%B9%B3.html) |

### 全体検索ショートカット

| 検索語 | 直リンク |
| :--- | :--- |
| `清热解毒` | [Search](https://www.tcmindex.top/www/ja/search/index.html?q=%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92) |
| `归肝经` | [Search](https://www.tcmindex.top/www/ja/search/index.html?q=%E5%BD%92%E8%82%9D%E7%BB%8F) |
| `CYP450` | [Search](https://www.tcmindex.top/www/ja/search/index.html?q=CYP450) |
| `脾系病证` | [Search](https://www.tcmindex.top/www/ja/search/index.html?q=%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81) |
| `消化内科` | [Search](https://www.tcmindex.top/www/ja/search/index.html?q=%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91) |
| `解表剂` | [Search](https://www.tcmindex.top/www/ja/search/index.html?q=%E8%A7%A3%E8%A1%A8%E5%89%82) |

## 規模の概要

下表は `Paper_Workspaces_4Domains` のディスク全量スキャン結果（2026-12-25、UTC+8）であり、推計・外挿ではありません。

| ドメイン | ワークスペース | 英語リポジトリ名 | トピック数 | 累計サンプル数 N | ファイル数 | 容量 (GB) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| formulas | `01_Formula_Workspaces` | [`tcm-index-formulas`](https://www.tcmindex.top/www/ja/papers/formula/index.html) | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `02_Disease_Workspaces` | [`tcm-index-diseases`](https://www.tcmindex.top/www/ja/papers/disease/index.html) | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `03_Syndrome_Workspaces` | [`tcm-index-syndromes`](https://www.tcmindex.top/www/ja/papers/syndrome/index.html) | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `04_Herb_Workspaces` | [`tcm-index-herbs`](https://www.tcmindex.top/www/ja/papers/herb/index.html) | 7,888 | 428,604 | 70,957 | 1.281 |
| **合計** | — | [`tcm-index-hub`](https://github.com/tcm-index/tcm-index-hub) | **30,324** | **1,416,649** | **272,942** | **5.293** |

各トピックは階層化クラスターで固有のサンプル数 N を持ちます。累計 N は索引内全トピックの N 合計です（クラスターは設計上重複し得るため、重複排除後の実体数ではなく分析サンプル数です）。

## 4リポジトリ案内

`domain_id` は本番 REST API 契約と一致します（`1=方剤, 2=薬材, 3=証候, 4=疾病`）。

| 英語リポジトリ名 | ドメイン | API domain_id | 研究領域 |
| :--- | :--- | :---: | :--- |
| [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | formulas | `1` | 計算方剤学・用量計量学レビュー |
| [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | diseases | `4` | 中西医学統合・疾患別証治規律レビュー |
| [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | syndromes | `3` | 証候進化ネットワークと弁治計量レビュー |
| [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | herbs | `2` | 中薬システム薬理学と CYP450/DDI 安全警告レビュー |

## 1トピックの構成

完全なトピックディレクトリには以下の9種のアセットが含まれます（30,324件中30,301件が完全。部分生成23件は `hub_stats.json` に記載）。

| ファイル | 内容 |
| :--- | :--- |
| `00_cluster_stats_report.json` | 匿名化済み集計統計 JSON（頻度、割合、Top-N） |
| `01_cluster_stats_tables.md` | 出版用 Markdown 三線表 |
| `03_review_paper_zh.md` | 簡体字中国語レビュー本文 |
| `04_review_paper_en.md` | 英語レビュー本文 |
| `05_review_paper_zhtw.md` | 繁体字中国語レビュー本文 |
| `06_review_paper_zh.tex` | LaTeX ソース（簡体字中国語） |
| `07_review_paper_en.tex` | LaTeX ソース（英語） |
| `08_seo_metadata_6lang.json` | 6言語の SEO / 発見可能性メタデータ |
| `README.md` | トピック別 README（引用欄・ナビ付き） |

## 多言語対応

レビュー本文：簡体字中国語 / English / 繁体字中国語。SEO メタデータと Hub README：`zh-CN`、`zh-TW`、`en`、`ja`、`fr`、`es`。Hugging Face / ModelScope の frontmatter は `language: [en, zh, ja, fr, es]` を宣言（プラットフォーム上は簡体・繁体とも `zh`）。

## データ匿名化とコンプライアンス

- **集計値のみ。** すべての JSON / Markdown / LaTeX アセットは匿名化された集計頻度統計と AI 生成の叙述テキストです。患者個別記録、識別可能な個人情報、保護された臨床原文は含みません。
- **保護原文の複製なし。** 著作権で保護された論文・専門書・薬典・商用データベースの全文転載は行わず、用語・実体は構造化コードとラベルに正規化しています。
- **臨床助言ではありません。** CYP450/DDI 警告および妊娠禁忌割合は文献計量シグナルであり、研究・索引付けのためのもので、臨床判断支援・処方指針・専門的判断の代替にはなりません。
- **オープンライセンス。** CC BY 4.0 で公開。TRANSCEND DATA LLC のクレジットと `https://www.tcmindex.top` へのリンクが必要です。DOI 発行後は DOI を引用してください。
- **運営主体。** TRANSCEND DATA LLC（米国ワイオミング州）／ https://www.tcmindex.top

## 引用方法

リポジトリ直下に機械可読な `CITATION.cff`（CFF 1.2.0）を用意しています。**主引用**は下記の発行済み永続 DOI（Hugging Face と Kaggle）です。Zenodo Concept DOI は任意の予約欄で、依然 `PENDING` です。

**Hugging Face（主引用）**

```bibtex
@misc{transcend_data_llc_2026_tcm_index_hub_hf,
  title     = {TCM Index Hub: A Multilingual Open-Science Corpus of Computational
               Traditional Chinese Medicine Reviews},
  author    = {TRANSCEND DATA LLC},
  year      = {2026},
  doi       = {10.57967/hf/12804},
  url       = {https://doi.org/10.57967/hf/12804},
  publisher = {Hugging Face},
  note      = {Dataset revision af92edc; CC BY 4.0; 30,324 topics across four domain corpora}
}
```

**Kaggle（主引用）**

```bibtex
@misc{transcend_data_llc_2026,
  title     = {Tcm-Index-Hub},
  url       = {https://www.kaggle.com/dsv/25032714},
  DOI       = {10.34740/KAGGLE/DSV/25032714},
  publisher = {Kaggle},
  author    = {TRANSCEND DATA LLC},
  year      = {2026}
}
```

`CITATION.cff` は `identifiers` に両 DOI を記載し、GitHub の「Cite this repository」にも連動します。Zenodo 欄は任意：発行後に `doi_registry.json` の `zenodo_hub_doi` を記入して `python inject_doi.py` を実行してください。

Zenodo は GitHub Release 連動により自動アーカイブされています。最新の動的 DOI は [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) から取得できます。

## DOI ステータス

**発行済みの主 DOI 2 件**を先頭に掲載し、正式な引用標識とします。残り 5 件の Zenodo 項目は**任意の予約**（`PENDING`）で、徽章を描画せず公開をブロックしません。Zenodo 発行後に `doi_registry.json` へ記入し `python inject_doi.py` を実行すると、全 README、`CITATION.cff`、`.zenodo.json`、サイト向けインポートファイルが更新されます。

Zenodo は GitHub Release 連動で**自動アーカイブ済み**です。最新の動的 DOI は [latestdoi](https://zenodo.org/badge/latestdoi/1511380235) で解決できます。

| アセット | プラットフォーム | DOI | ステータス | 解決先 |
| :--- | :--- | :--- | :--- | :--- |
| **Hub · Hugging Face Dataset** | Hugging Face | `10.57967/hf/12804` | **Active / Minted** | [https://doi.org/10.57967/hf/12804](https://doi.org/10.57967/hf/12804) |
| **Hub · Kaggle Dataset** | Kaggle | `10.34740/KAGGLE/DSV/25032714` | **Active / Minted** | [https://doi.org/10.34740/KAGGLE/DSV/25032714](https://doi.org/10.34740/KAGGLE/DSV/25032714) |
| Hub · Zenodo Concept DOI (GitHub-linked) | Zenodo | `10.5281/zenodo.PENDING_HUB_DOI` (concept reserve) | **Active (GitHub-linked)** | [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) |
| tcm-index-formulas (optional) | Zenodo | `10.5281/zenodo.PENDING_FORMULA_DOI` | Optional / PENDING | — |
| tcm-index-diseases (optional) | Zenodo | `10.5281/zenodo.PENDING_DISEASE_DOI` | Optional / PENDING | — |
| tcm-index-syndromes (optional) | Zenodo | `10.5281/zenodo.PENDING_SYNDROME_DOI` | Optional / PENDING | — |
| tcm-index-herbs (optional) | Zenodo | `10.5281/zenodo.PENDING_HERB_DOI` | Optional / PENDING | — |

## AI エージェント向け

本リポジトリはエージェント可読性を前提に設計されています。まず `SKILL.md`、次に `skills/` の個別 Skill を読み込んでください。

本番 REST API（Cloudflare Workers ゲートウェイ契約、`website/src/services/tcmApi.ts` と同一）：

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc\|n_asc\|title`, `lang`, `page`, `page_size`) | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [Search](https://www.tcmindex.top/www/ja/search/index.html) |

REST API / MCP 完全リファレンス：[開発者 / API ドキュメント](https://www.tcmindex.top/www/ja/developers/index.html)。

MCP ツール面（JSON-RPC 2.0、プライベート／エンタープライズ配備）：`/mcp/tools/clinical_cot_reasoning`（四診 CoT 推論連鎖と証候伝変トポロジー）および CYP450/DDI チェッカーサンドボックス。公開読み取りは上記 REST、MCP Server 配備はエンタープライズ権限に含まれます。

## DOI 反映手順

1. Zenodo（Hub Concept DOI + 4分庫）または Figshare で DOI を発行する。
2. `doi_registry.json` の5つの `10.5281/zenodo.PENDING_*_DOI` を実 DOI に置き換える。
3. `python inject_doi.py --check` で検証し、`python inject_doi.py`（または先に `--dry-run`）を実行。
4. `doi_export_for_website.json` を `www.tcmindex.top` の D1 論文索引テーブルに取り込む。
5. コミットして Release タグを打ち、Zenodo の GitHub フックでバージョン DOI を発行する。

## ライセンス・連絡先

ライセンス **CC BY 4.0**。運営 **TRANSCEND DATA LLC（米国ワイオミング州）** · https://www.tcmindex.top · 各プラットフォームの Dataset Title・英語 slug・Tags は `repo_naming_manifest.json` を参照。

---

統計は `Paper_Workspaces_4Domains` のディスク全量スキャンに基づき、`hub_stats.json` で再現可能です。
