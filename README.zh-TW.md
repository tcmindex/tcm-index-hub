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

> 面向計算中醫藥的四庫專題綜述語料總索引 —— 多語言、開放科學，為全球傳播、智慧體調用與 DOI 申領而建置。

## 多語言入口與分類直達（Multilingual Portals & Category Index）

官網統一偽靜態路由：`https://www.tcmindex.top/www/{lang}/{function}/{target}.html`；支援語系 `en`、`zh-CN`、`zh-TW`、`ja`、`fr`、`es`。

### 6 語系 × 核心入口矩陣

每列對應一個語系，每個儲存格皆為該語系功能入口的直達連結。

| 語系 | 首頁 | 中醫專題 | 學術綜述 | 全域檢索 | 開發者 API | 定價 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

### 四大核心領域分類直達

本 README 的領域連結預設指向 `zh-TW` 語系（`/www/zh-TW/...`），可於上方矩陣切換語系。

| 領域 | 英文儲存庫 Slug | API `domain_id` | 專題頁 | 學術綜述列表 |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/zh-TW/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/zh-TW/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/zh-TW/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/zh-TW/papers/herb/index.html) |

## 規模總覽

下表為對 `Paper_Workspaces_4Domains` 的全量磁碟掃描結果（2026-12-25，UTC+8），非估算、非外推。

| 資料域 | 工作區目錄 | 英文儲存庫名 | 專題數 | 累計樣本量 N | 檔案數 | 體量 (GB) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| formulas | `01_Formula_Workspaces` | [`tcm-index-formulas`](https://www.tcmindex.top/www/zh-TW/papers/formula/index.html) | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `02_Disease_Workspaces` | [`tcm-index-diseases`](https://www.tcmindex.top/www/zh-TW/papers/disease/index.html) | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `03_Syndrome_Workspaces` | [`tcm-index-syndromes`](https://www.tcmindex.top/www/zh-TW/papers/syndrome/index.html) | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `04_Herb_Workspaces` | [`tcm-index-herbs`](https://www.tcmindex.top/www/zh-TW/papers/herb/index.html) | 7,888 | 428,604 | 70,957 | 1.281 |
| **合計** | — | [`tcm-index-hub`](https://github.com/tcm-index/tcm-index-hub) | **30,324** | **1,416,649** | **272,942** | **5.293** |

每個專題為一個分層聚類，各有獨立樣本量 N；累計 N 為索引內全部專題 N 之和（聚類依設計可重疊，屬分析樣本計數，非去重實體數）。

## 四庫導覽

`domain_id` 與線上 REST API 契約一致（`1=方劑, 2=藥材, 3=證候, 4=疾病`）。

| 英文儲存庫名 | 資料域 | API domain_id | 研究方向 |
| :--- | :--- | :---: | :--- |
| [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | formulas | `1` | 計算方劑學與劑量計量學綜述 |
| [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | diseases | `4` | 中西醫結合專病證治規律綜述 |
| [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | syndromes | `3` | 中醫證候演化網絡與辨治計量綜述 |
| [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | herbs | `2` | 中藥系統藥理學與 CYP450/DDI 安全預警綜述 |

## 單篇專題資產清單

每個完整專題目錄包含以下 9 類資產（30,324 個專題中 30,301 個完整；23 個部分產出目錄見 `hub_stats.json`）。

| 檔案 | 內容 |
| :--- | :--- |
| `00_cluster_stats_report.json` | 去識別化聚合統計 JSON（頻次、占比、Top-N 排序） |
| `01_cluster_stats_tables.md` | Markdown 三線表，可直接用於排版 |
| `03_review_paper_zh.md` | 簡體中文綜述正文 |
| `04_review_paper_en.md` | 英文綜述正文 |
| `05_review_paper_zhtw.md` | 繁體中文綜述正文 |
| `06_review_paper_zh.tex` | LaTeX 原始碼（簡體中文） |
| `07_review_paper_en.tex` | LaTeX 原始碼（英文） |
| `08_seo_metadata_6lang.json` | 6 語系 SEO / 探索層詮釋資料 |
| `README.md` | 單篇專題 README（含引用區與導覽） |

## 多語言覆蓋

綜述正文：簡體中文 / English / 繁體中文；SEO 詮釋資料與總庫 README：`zh-CN`、`zh-TW`、`en`、`ja`、`fr`、`es`。Hugging Face / ModelScope frontmatter 宣告 `language: [en, zh, ja, fr, es]`（平台層簡繁共用 `zh` 語言碼）。

## 資料去識別化與合規聲明

- **僅聚合統計。** 所有 JSON / Markdown / LaTeX 資產皆為去識別化聚合頻次統計與 AI 合成之敘述文字，不含病人個別紀錄、可識別個人資訊及受保護之臨床原文。
- **不重現受保護原文。** 不整體複製受著作權保護之論文、專著、藥典或商業資料庫全文；術語與實體已正規化為結構化編碼與標籤。
- **非臨床建議。** CYP450/DDI 預警與妊娠禁忌占比為文獻計量訊號，僅供研究與索引，不構成臨床決策支援、處方指引，亦不能取代專業判斷。
- **開放授權。** 採 CC BY 4.0 發布，使用時須署名 TRANSCEND DATA LLC 並連結 `https://www.tcmindex.top`；DOI 核發後請引用 DOI。
- **營運主體。** TRANSCEND DATA LLC（美國懷俄明州）；官網 https://www.tcmindex.top

## 引用方式

儲存庫根目錄提供機器可讀之 `CITATION.cff`（CFF 1.2.0）。Zenodo DOI 核發前請使用以下 BibTeX 範本；`doi` 欄位為佔位符，`inject_doi.py` 會自動回填：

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

`CITATION.cff` 同時串接 GitHub「Cite this repository」按鈕與 Zenodo 的 GitHub Release 掛鉤。

## DOI 狀態

總庫 Concept DOI 與 4 個分庫 DOI 待核發。填寫 `doi_registry.json` 後執行 `python inject_doi.py`，即可批次更新全部 README、`CITATION.cff`、`.zenodo.json` 並產出官網匯入檔。

| 資產 | DOI（佔位） | 解析位址 |
| :--- | :--- | :--- |
| Hub · Concept DOI | `10.5281/zenodo.PENDING_HUB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HUB_DOI |
| tcm-index-formulas | `10.5281/zenodo.PENDING_FORMULA_DOI` | https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI |
| tcm-index-diseases | `10.5281/zenodo.PENDING_DISEASE_DOI` | https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI |
| tcm-index-syndromes | `10.5281/zenodo.PENDING_SYNDROME_DOI` | https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI |
| tcm-index-herbs | `10.5281/zenodo.PENDING_HERB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HERB_DOI |

## AI 智慧體接入

本儲存庫依「智慧體可讀」設計：先讀 `SKILL.md`，再依需求載入 `skills/` 下的分領域 Skill。

線上 REST API（Cloudflare Workers 閘道契約，與 `website/src/services/tcmApi.ts` 一致）：

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc|n_asc|title`, `lang`, `page`, `page_size`) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [API docs](https://www.tcmindex.top/www/zh-TW/developers/index.html) |

完整 REST API 與 MCP 文件：[開發者 / API 文件](https://www.tcmindex.top/www/zh-TW/developers/index.html)。

MCP 工具面（JSON-RPC 2.0，私有化／企業部署）：`/mcp/tools/clinical_cot_reasoning`（四診 CoT 推理鏈與證候傳變拓撲）及 CYP450/DDI 審方沙箱。公開唯讀存取走上述 REST 端點，MCP Server 部署屬企業授權範圍。

## DOI 回填流程

1. 於 Zenodo（總庫 Concept DOI + 4 個分庫）或 Figshare 核發 DOI。
2. 編輯 `doi_registry.json`，替換 5 個 `10.5281/zenodo.PENDING_*_DOI` 值。
3. `python inject_doi.py --check` 校驗登錄表，再執行 `python inject_doi.py`（可先 `--dry-run`）。
4. 將 `doi_export_for_website.json` 匯入 `www.tcmindex.top` 的 D1 論文索引表。
5. 提交並打 Release 標籤，由 Zenodo GitHub 掛鉤核發版本 DOI。

## 授權與聯繫

採 **CC BY 4.0** 授權。營運主體 **TRANSCEND DATA LLC（美國懷俄明州）** · https://www.tcmindex.top · 各平台 Dataset Title、英文 slug 與 Tags 見 `repo_naming_manifest.json`。

---

統計來自 `Paper_Workspaces_4Domains` 磁碟全量掃描，可透過 `hub_stats.json` 重現。
