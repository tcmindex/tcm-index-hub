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

> 面向计算中医药的四库专题综述语料总索引 —— 多语言、开放科学、面向全球传播、智能体调用与 DOI 申领而构建。

## 多语言入口与分类直达（Multilingual Portals & Category Index）

官网统一伪静态路由：`https://www.tcmindex.top/www/{lang}/{function}/{target}.html`；支持语种 `en`、`zh-CN`、`zh-TW`、`ja`、`fr`、`es`。

### 6 语种 × 核心入口矩阵

每行对应一个语种，每个单元格均为该语种功能入口的直达链接。

| 语言 | 首页 | 中医专题 | 学术综述 | 全局检索 | 开发者 API | 定价 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

### 四大核心领域分类直达

本 README 的领域链接默认指向 `zh-CN` 语种（`/www/zh-CN/...`），可在上方矩阵切换语种。

| 领域 | 英文仓库 Slug | API `domain_id` | 专题页 | 学术综述列表 |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/zh-CN/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/zh-CN/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/zh-CN/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/zh-CN/papers/herb/index.html) |

## 细分分类页直达（Deep Category Portals）

以下链接均按本 README 的 `zh-CN` 语种动态拼接；分类 URL 全部取自官网已发布的 sitemap 白名单（`website/public/sitemap_core.xml`），所选 slug 为 `theme_label_stats` 中实体量最高的真实高频分类，无任何编造 slug；检索直达使用真实的 `search/index.html?q=...` 参数。

### 四库学术综述列表

| 语料库 | 综述列表 |
| :--- | :--- |
| Formula | [Reviews](https://www.tcmindex.top/www/zh-CN/papers/formula/index.html) |
| Disease | [Reviews](https://www.tcmindex.top/www/zh-CN/papers/disease/index.html) |
| Syndrome | [Reviews](https://www.tcmindex.top/www/zh-CN/papers/syndrome/index.html) |
| Herb | [Reviews](https://www.tcmindex.top/www/zh-CN/papers/herb/index.html) |

### 高频细分主题聚合页

分类页遵循真实路由 `/www/{lang}/themes/{domain}/{slug}.html`；`Entities` 为该分类下的索引实体量。

| 领域 | 分类 Slug（真实） | 实体量 | 分类页 |
| :--- | :--- | ---: | :--- |
| `formula` | `F1__清热剂` | 11,236 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F1__%E6%B8%85%E7%83%AD%E5%89%82.html) |
| `formula` | `F1__温里剂` | 9,558 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F1__%E6%B8%A9%E9%87%8C%E5%89%82.html) |
| `formula` | `F1__补益剂` | 9,018 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F1__%E8%A1%A5%E7%9B%8A%E5%89%82.html) |
| `formula` | `F1__清热解毒剂` | 4,322 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F1__%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92%E5%89%82.html) |
| `formula` | `F1__解表剂` | 2,986 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F1__%E8%A7%A3%E8%A1%A8%E5%89%82.html) |
| `formula` | `F5__清热主导型` | 35,815 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F5__%E6%B8%85%E7%83%AD%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F5__补益主导型` | 17,864 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F5__%E8%A1%A5%E7%9B%8A%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F4__归肝经` | 48,962 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/formula/F4__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `disease` | `Dis1__皮肤科` | 2,142 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis1__%E7%9A%AE%E8%82%A4%E7%A7%91.html) |
| `disease` | `Dis1__中医内科` | 1,824 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__消化内科` | 1,531 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis1__%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__急诊科` | 1,829 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis1__%E6%80%A5%E8%AF%8A%E7%A7%91.html) |
| `disease` | `Dis1__中医外科` | 1,681 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%A4%96%E7%A7%91.html) |
| `disease` | `Dis2__ICD_R_类` | 1,633 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis2__ICD_R_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_L_类` | 1,602 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis2__ICD_L_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_K_类` | 1,156 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/disease/Dis2__ICD_K_%E7%B1%BB.html) |
| `syndrome` | `Syn1__脾系病证` | 31,836 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn1__%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肝系病证` | 28,266 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn1__%E8%82%9D%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__心系病证` | 22,433 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn1__%E5%BF%83%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肺系病证` | 19,106 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn1__%E8%82%BA%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肾系病证` | 17,295 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn1__%E8%82%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__大肠系病证` | 7,319 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn2__%E5%A4%A7%E8%82%A0%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__经络系病证` | 6,841 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/Syn2__%E7%BB%8F%E7%BB%9C%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `label__累及脾` | 31,836 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/syndrome/label__%E7%B4%AF%E5%8F%8A%E8%84%BE.html) |
| `herb` | `Herb1__归肝经` | 12,286 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb1__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `herb` | `Herb1__归肺经` | 9,230 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb1__%E5%BD%92%E8%82%BA%E7%BB%8F.html) |
| `herb` | `Herb1__归胃经` | 9,129 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb1__%E5%BD%92%E8%83%83%E7%BB%8F.html) |
| `herb` | `Herb1__归脾经` | 8,384 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb1__%E5%BD%92%E8%84%BE%E7%BB%8F.html) |
| `herb` | `Herb3__影响CYP_A` | 22,444 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_A.html) |
| `herb` | `Herb3__影响CYP_C` | 21,924 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_C.html) |
| `herb` | `Herb3__影响P-gp` | 21,920 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/Herb3__%E5%BD%B1%E5%93%8DP-gp.html) |
| `herb` | `label__归肝经__平` | 4,034 | [Category page](https://www.tcmindex.top/www/zh-CN/themes/herb/label__%E5%BD%92%E8%82%9D%E7%BB%8F__%E5%B9%B3.html) |

### 全局检索高频直达

| 检索词 | 直达链接 |
| :--- | :--- |
| `清热解毒` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html?q=%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92) |
| `归肝经` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html?q=%E5%BD%92%E8%82%9D%E7%BB%8F) |
| `CYP450` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html?q=CYP450) |
| `脾系病证` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html?q=%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81) |
| `消化内科` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html?q=%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91) |
| `解表剂` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html?q=%E8%A7%A3%E8%A1%A8%E5%89%82) |

## 规模总览

下表为对 `Paper_Workspaces_4Domains` 的全量磁盘扫描结果（2026-12-25，UTC+8），非估算、非外推。

| 数据域 | 工作区目录 | 英文仓库名 | 专题数 | 累计样本量 N | 文件数 | 体量 (GB) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| formulas | `01_Formula_Workspaces` | [`tcm-index-formulas`](https://www.tcmindex.top/www/zh-CN/papers/formula/index.html) | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `02_Disease_Workspaces` | [`tcm-index-diseases`](https://www.tcmindex.top/www/zh-CN/papers/disease/index.html) | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `03_Syndrome_Workspaces` | [`tcm-index-syndromes`](https://www.tcmindex.top/www/zh-CN/papers/syndrome/index.html) | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `04_Herb_Workspaces` | [`tcm-index-herbs`](https://www.tcmindex.top/www/zh-CN/papers/herb/index.html) | 7,888 | 428,604 | 70,957 | 1.281 |
| **合计** | — | [`tcm-index-hub`](https://github.com/tcm-index/tcm-index-hub) | **30,324** | **1,416,649** | **272,942** | **5.293** |

每个专题为一个分层聚类，各有独立样本量 N；累计 N 为索引内全部专题 N 之和（聚类按设计可重叠，属分析样本计数，非去重实体数）。

## 四库导航

`domain_id` 与线上 REST API 契约一致（`1=方剂, 2=药材, 3=证候, 4=疾病`）。

| 英文仓库名 | 数据域 | API domain_id | 研究方向 |
| :--- | :--- | :---: | :--- |
| [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | formulas | `1` | 计算方剂学与剂量计量学综述 |
| [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | diseases | `4` | 中西医结合专病证治规律综述 |
| [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | syndromes | `3` | 中医证候演化网络与辨治计量综述 |
| [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | herbs | `2` | 中药系统药理学与 CYP450/DDI 安全预警综述 |

## 单篇专题资产清单

每个完整专题目录包含以下 9 类资产（30,324 个专题中 30,301 个完整；23 个部分生成目录见 `hub_stats.json`）。

| 文件 | 内容 |
| :--- | :--- |
| `00_cluster_stats_report.json` | 脱敏聚合统计 JSON（频次、占比、Top-N 排序） |
| `01_cluster_stats_tables.md` | Markdown 三线表，可直接用于排版 |
| `03_review_paper_zh.md` | 简体中文综述正文 |
| `04_review_paper_en.md` | 英文综述正文 |
| `05_review_paper_zhtw.md` | 繁體中文综述正文 |
| `06_review_paper_zh.tex` | LaTeX 源码（简体中文） |
| `07_review_paper_en.tex` | LaTeX 源码（英文） |
| `08_seo_metadata_6lang.json` | 6 语种 SEO / 发现层元数据 |
| `README.md` | 单篇专题 README（含引用块与导航） |

## 多语言覆盖

综述正文：简体中文 / English / 繁體中文；SEO 元数据与总仓库 README：`zh-CN`、`zh-TW`、`en`、`ja`、`fr`、`es`。Hugging Face / ModelScope frontmatter 声明 `language: [en, zh, ja, fr, es]`（平台层简繁共用 `zh` 语言码）。

## 数据脱敏与合规声明

- **仅聚合统计。** 所有 JSON / Markdown / LaTeX 资产均为脱敏聚合频次统计与 AI 合成的叙述性文本，不含患者个体记录、可识别个人信息及受保护的临床原文。
- **不复现受保护原文。** 不整体复制受版权保护的论文、专著、药典或商业数据库全文；术语与实体已规范化为结构化编码与标签。
- **非临床建议。** CYP450/DDI 预警与妊娠禁忌占比是文献计量信号，仅用于研究与索引，不构成临床决策支持、处方指导，亦不能替代专业判断。
- **开放许可。** 采用 CC BY 4.0 发布，使用时须署名 TRANSCEND DATA LLC 并链接 `https://www.tcmindex.top`；DOI 铸造后请引用 DOI。
- **运营主体。** TRANSCEND DATA LLC（美国怀俄明州）；官网 https://www.tcmindex.top

## 引用方式

仓库根目录提供机器可读的 `CITATION.cff`（CFF 1.2.0）。**主引用**为下列两个已铸造的永久 DOI（Hugging Face 与 Kaggle）；Zenodo Concept DOI 为可选预留，状态仍为 `PENDING`。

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

`CITATION.cff` 在 `identifiers` 中列出这两个 DOI，并接入 GitHub「Cite this repository」按钮。Zenodo 字段保持可选：出号后在 `doi_registry.json` 填入 `zenodo_hub_doi` 并运行 `python inject_doi.py` 即可。

Zenodo 现已通过 GitHub Release 联动自动归档，最新动态 DOI 可通过 [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) 解析获取。

## DOI 状态

两个**已铸造的主引用 DOI** 置顶，为正式引用标识；其余 5 项 Zenodo 条目为**可选预留**（`PENDING`），不渲染徽章、不阻塞发布。Zenodo 出号后填写 `doi_registry.json` 并运行 `python inject_doi.py`，即可批量更新全部 README、`CITATION.cff`、`.zenodo.json` 与官网导入文件。

Zenodo 已通过 GitHub Release 联动**自动归档**；最新动态 DOI 可由 [latestdoi](https://zenodo.org/badge/latestdoi/1511380235) 解析。

| 资产 | 平台 | DOI | 状态 | 解析地址 |
| :--- | :--- | :--- | :--- | :--- |
| **Hub · Hugging Face Dataset** | Hugging Face | `10.57967/hf/12804` | **Active / Minted** | [https://doi.org/10.57967/hf/12804](https://doi.org/10.57967/hf/12804) |
| **Hub · Kaggle Dataset** | Kaggle | `10.34740/KAGGLE/DSV/25032714` | **Active / Minted** | [https://doi.org/10.34740/KAGGLE/DSV/25032714](https://doi.org/10.34740/KAGGLE/DSV/25032714) |
| Hub · Zenodo Concept DOI (GitHub-linked) | Zenodo | `10.5281/zenodo.PENDING_HUB_DOI` (concept reserve) | **Active (GitHub-linked)** | [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) |
| tcm-index-formulas (optional) | Zenodo | `10.5281/zenodo.PENDING_FORMULA_DOI` | Optional / PENDING | — |
| tcm-index-diseases (optional) | Zenodo | `10.5281/zenodo.PENDING_DISEASE_DOI` | Optional / PENDING | — |
| tcm-index-syndromes (optional) | Zenodo | `10.5281/zenodo.PENDING_SYNDROME_DOI` | Optional / PENDING | — |
| tcm-index-herbs (optional) | Zenodo | `10.5281/zenodo.PENDING_HERB_DOI` | Optional / PENDING | — |

## AI 智能体接入

本仓库按「智能体可读」设计：先读 `SKILL.md`，再按需加载 `skills/` 下的分领域 Skill。

线上 REST API（Cloudflare Workers 网关契约，与 `website/src/services/tcmApi.ts` 一致）：

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc\|n_asc\|title`, `lang`, `page`, `page_size`) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) |

完整 REST API 与 MCP 文档：[开发者 / API 文档](https://www.tcmindex.top/www/zh-CN/developers/index.html)。

MCP 工具面（JSON-RPC 2.0，私有化/企业部署）：`/mcp/tools/clinical_cot_reasoning`（四诊 CoT 推理链与证候传变拓扑）及 CYP450/DDI 审方沙箱。公开只读访问走上述 REST 端点，MCP Server 部署属企业授权范围。

## DOI 回填流程

1. 在 Zenodo（总库 Concept DOI + 4 个分库）或 Figshare 铸造 DOI。
2. 编辑 `doi_registry.json`，替换 5 个 `10.5281/zenodo.PENDING_*_DOI` 值。
3. `python inject_doi.py --check` 校验注册表，再执行 `python inject_doi.py`（可先 `--dry-run`）。
4. 将 `doi_export_for_website.json` 导入 `www.tcmindex.top` 的 D1 论文索引表。
5. 提交并打 Release 标签，由 Zenodo GitHub 钩子铸造版本 DOI。

## 许可与联系

采用 **CC BY 4.0** 许可。运营主体 **TRANSCEND DATA LLC（美国怀俄明州）** · https://www.tcmindex.top · 各平台 Dataset Title、英文 slug 与 Tags 见 `repo_naming_manifest.json`。

---

统计来自 `Paper_Workspaces_4Domains` 磁盘全量扫描，可通过 `hub_stats.json` 复现。
