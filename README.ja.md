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
<!-- DOI_BADGE:HUB -->
[![Concept DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_HUB_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_HUB_DOI)
<!-- DOI_BADGE:FORMULA -->
[![Formulas DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_FORMULA_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI)
<!-- DOI_BADGE:DISEASE -->
[![Diseases DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_DISEASE_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI)
<!-- DOI_BADGE:SYNDROME -->
[![Syndromes DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_SYNDROME_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI)
<!-- DOI_BADGE:HERB -->
[![Herbs DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.PENDING_HERB_DOI.svg)](https://doi.org/10.5281/zenodo.PENDING_HERB_DOI)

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

リポジトリ直下に機械可読な `CITATION.cff`（CFF 1.2.0）を用意しています。Zenodo DOI 発行前は以下の BibTeX テンプレートを使用してください。`doi` 欄のプレースホルダは `inject_doi.py` が自動置換します：

```bibtex
@misc{tcm_index_hub_2026,
  title        = {TCM Index Hub: A Multilingual Open-Science Corpus of Computational
                  Traditional Chinese Medicine Reviews},
  author       = {{TRANSCEND DATA LLC}},
  year         = {2026},
  howpublished = {\url{https://www.tcmindex.top}},
  doi          = {PENDING_DOI},
  url          = {\url{https://doi.org/10.5281/zenodo.PENDING_HUB_DOI}},
  note         = {Version 1.0.0; CC BY 4.0; 30,324 topics across four domain corpora}
}
```

`CITATION.cff` は GitHub の「Cite this repository」および Zenodo の GitHub Release フックにも連動します。

## DOI ステータス

Hub の Concept DOI と4分庫 DOI は未発行です。`doi_registry.json` に記入後 `python inject_doi.py` を実行すると、全 README、`CITATION.cff`、`.zenodo.json` が更新され、サイト向けインポートファイルが生成されます。

| アセット | DOI（プレースホルダ） | 解決先 |
| :--- | :--- | :--- |
| Hub · Concept DOI | `10.5281/zenodo.PENDING_HUB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HUB_DOI |
| tcm-index-formulas | `10.5281/zenodo.PENDING_FORMULA_DOI` | https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI |
| tcm-index-diseases | `10.5281/zenodo.PENDING_DISEASE_DOI` | https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI |
| tcm-index-syndromes | `10.5281/zenodo.PENDING_SYNDROME_DOI` | https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI |
| tcm-index-herbs | `10.5281/zenodo.PENDING_HERB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HERB_DOI |

## AI エージェント向け

本リポジトリはエージェント可読性を前提に設計されています。まず `SKILL.md`、次に `skills/` の個別 Skill を読み込んでください。

本番 REST API（Cloudflare Workers ゲートウェイ契約、`website/src/services/tcmApi.ts` と同一）：

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc|n_asc|title`, `lang`, `page`, `page_size`) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/ja/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [API docs](https://www.tcmindex.top/www/ja/developers/index.html) |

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
