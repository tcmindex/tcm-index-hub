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

> A multilingual, open-science index of four domain-specific review-paper corpora for computational Traditional Chinese Medicine — built for global dissemination, machine agents and DOI minting.

## Multilingual Portals & Category Index

Unified website routing: `https://www.tcmindex.top/www/{lang}/{function}/{target}.html`. Supported locales: `en`, `zh-CN`, `zh-TW`, `ja`, `fr`, `es`.

### 6-Language Portal Matrix

Each row is one locale; every cell is a direct link to that locale's functional entry.

| Language | Home | Themes | Papers | Search | Developers / API | Pricing |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

### Four Core Domain Categories

Domain links in this README default to the `en` locale (`/www/en/...`); switch locale via the matrix above.

| Domain | English repo slug | API `domain_id` | Theme portal | Review-paper list |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/en/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/en/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/en/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/en/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/en/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/en/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/en/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/en/papers/herb/index.html) |

## Deep Category Portals (Fine-Grained Category Direct Links)

All links below are built for this README's locale `{lang}`: `en`. Every category URL comes from the website's published sitemap whitelist (`website/public/sitemap_core.xml`), and the selected slugs are the highest-frequency real categories in `theme_label_stats` — no invented slugs. Search shortcuts use the real `search/index.html?q=...` parameter.

### Four Corpus Review Lists

| Corpus | Review list |
| :--- | :--- |
| Formula | [Reviews](https://www.tcmindex.top/www/en/papers/formula/index.html) |
| Disease | [Reviews](https://www.tcmindex.top/www/en/papers/disease/index.html) |
| Syndrome | [Reviews](https://www.tcmindex.top/www/en/papers/syndrome/index.html) |
| Herb | [Reviews](https://www.tcmindex.top/www/en/papers/herb/index.html) |

### High-Frequency Theme Category Pages

Category pages follow the real route `/www/{lang}/themes/{domain}/{slug}.html`; `Entities` is the indexed entity count behind each category.

| Domain | Category slug (real) | Entities | Category page |
| :--- | :--- | ---: | :--- |
| `formula` | `F1__清热剂` | 11,236 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F1__%E6%B8%85%E7%83%AD%E5%89%82.html) |
| `formula` | `F1__温里剂` | 9,558 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F1__%E6%B8%A9%E9%87%8C%E5%89%82.html) |
| `formula` | `F1__补益剂` | 9,018 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F1__%E8%A1%A5%E7%9B%8A%E5%89%82.html) |
| `formula` | `F1__清热解毒剂` | 4,322 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F1__%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92%E5%89%82.html) |
| `formula` | `F1__解表剂` | 2,986 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F1__%E8%A7%A3%E8%A1%A8%E5%89%82.html) |
| `formula` | `F5__清热主导型` | 35,815 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F5__%E6%B8%85%E7%83%AD%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F5__补益主导型` | 17,864 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F5__%E8%A1%A5%E7%9B%8A%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F4__归肝经` | 48,962 | [Category page](https://www.tcmindex.top/www/en/themes/formula/F4__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `disease` | `Dis1__皮肤科` | 2,142 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis1__%E7%9A%AE%E8%82%A4%E7%A7%91.html) |
| `disease` | `Dis1__中医内科` | 1,824 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__消化内科` | 1,531 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis1__%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__急诊科` | 1,829 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis1__%E6%80%A5%E8%AF%8A%E7%A7%91.html) |
| `disease` | `Dis1__中医外科` | 1,681 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%A4%96%E7%A7%91.html) |
| `disease` | `Dis2__ICD_R_类` | 1,633 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis2__ICD_R_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_L_类` | 1,602 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis2__ICD_L_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_K_类` | 1,156 | [Category page](https://www.tcmindex.top/www/en/themes/disease/Dis2__ICD_K_%E7%B1%BB.html) |
| `syndrome` | `Syn1__脾系病证` | 31,836 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn1__%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肝系病证` | 28,266 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn1__%E8%82%9D%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__心系病证` | 22,433 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn1__%E5%BF%83%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肺系病证` | 19,106 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn1__%E8%82%BA%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肾系病证` | 17,295 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn1__%E8%82%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__大肠系病证` | 7,319 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn2__%E5%A4%A7%E8%82%A0%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__经络系病证` | 6,841 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/Syn2__%E7%BB%8F%E7%BB%9C%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `label__累及脾` | 31,836 | [Category page](https://www.tcmindex.top/www/en/themes/syndrome/label__%E7%B4%AF%E5%8F%8A%E8%84%BE.html) |
| `herb` | `Herb1__归肝经` | 12,286 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb1__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `herb` | `Herb1__归肺经` | 9,230 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb1__%E5%BD%92%E8%82%BA%E7%BB%8F.html) |
| `herb` | `Herb1__归胃经` | 9,129 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb1__%E5%BD%92%E8%83%83%E7%BB%8F.html) |
| `herb` | `Herb1__归脾经` | 8,384 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb1__%E5%BD%92%E8%84%BE%E7%BB%8F.html) |
| `herb` | `Herb3__影响CYP_A` | 22,444 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_A.html) |
| `herb` | `Herb3__影响CYP_C` | 21,924 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_C.html) |
| `herb` | `Herb3__影响P-gp` | 21,920 | [Category page](https://www.tcmindex.top/www/en/themes/herb/Herb3__%E5%BD%B1%E5%93%8DP-gp.html) |
| `herb` | `label__归肝经__平` | 4,034 | [Category page](https://www.tcmindex.top/www/en/themes/herb/label__%E5%BD%92%E8%82%9D%E7%BB%8F__%E5%B9%B3.html) |

### Global Search Shortcuts

| Query | Direct link |
| :--- | :--- |
| `清热解毒` | [Search](https://www.tcmindex.top/www/en/search/index.html?q=%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92) |
| `归肝经` | [Search](https://www.tcmindex.top/www/en/search/index.html?q=%E5%BD%92%E8%82%9D%E7%BB%8F) |
| `CYP450` | [Search](https://www.tcmindex.top/www/en/search/index.html?q=CYP450) |
| `脾系病证` | [Search](https://www.tcmindex.top/www/en/search/index.html?q=%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81) |
| `消化内科` | [Search](https://www.tcmindex.top/www/en/search/index.html?q=%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91) |
| `解表剂` | [Search](https://www.tcmindex.top/www/en/search/index.html?q=%E8%A7%A3%E8%A1%A8%E5%89%82) |

## At a Glance

Counts below are a full on-disk scan of `Paper_Workspaces_4Domains` (2026-12-25, UTC+8); no estimates, no extrapolations.

| Domain | Workspace directory | English repo slug | Topics | Cumulative N | Files | Size (GB) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| formulas | `01_Formula_Workspaces` | [`tcm-index-formulas`](https://www.tcmindex.top/www/en/papers/formula/index.html) | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `02_Disease_Workspaces` | [`tcm-index-diseases`](https://www.tcmindex.top/www/en/papers/disease/index.html) | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `03_Syndrome_Workspaces` | [`tcm-index-syndromes`](https://www.tcmindex.top/www/en/papers/syndrome/index.html) | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `04_Herb_Workspaces` | [`tcm-index-herbs`](https://www.tcmindex.top/www/en/papers/herb/index.html) | 7,888 | 428,604 | 70,957 | 1.281 |
| **TOTAL** | — | [`tcm-index-hub`](https://github.com/tcm-index/tcm-index-hub) | **30,324** | **1,416,649** | **272,942** | **5.293** |

Each topic is one stratified cluster with its own sample size N. Cumulative N sums the N of every topic in the index (clusters may overlap by design, so this is an analytic sample count, not a count of unique entities).

## Repository Map

The `domain_id` column matches the live REST API contract (`1=formula, 2=herb, 3=syndrome, 4=disease`).

| English repo slug | Domain | API domain_id | Scope |
| :--- | :--- | :---: | :--- |
| [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | formulas | `1` | Computational formula science & dosage metrology reviews |
| [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | diseases | `4` | Integrative disease-specific pattern-therapeutics reviews |
| [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | syndromes | `3` | Syndrome evolution networks & quantitative pattern differentiation |
| [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | herbs | `2` | Systems pharmacology & CYP450/DDI safety-alert reviews |

## Anatomy of a Topic

Every complete topic folder ships the following nine assets (30,301 of 30,324 topics are complete; 23 partially generated folders are listed in `hub_stats.json`).

| File | Content |
| :--- | :--- |
| `00_cluster_stats_report.json` | Anonymised aggregate statistics JSON (frequencies, percentages, Top-N rankings) |
| `01_cluster_stats_tables.md` | Markdown three-line tables (三线表), publication-ready |
| `03_review_paper_zh.md` | Simplified-Chinese review body |
| `04_review_paper_en.md` | English review body |
| `05_review_paper_zhtw.md` | Traditional-Chinese review body |
| `06_review_paper_zh.tex` | LaTeX source (Simplified Chinese) |
| `07_review_paper_en.tex` | LaTeX source (English) |
| `08_seo_metadata_6lang.json` | SEO / discovery metadata in 6 locales |
| `README.md` | Per-topic README with citation block and navigation |

## Multilingual Coverage

Review bodies: 简体中文 / English / 繁體中文. SEO metadata and hub READMEs: `zh-CN`, `zh-TW`, `en`, `ja`, `fr`, `es`. Hugging Face / ModelScope frontmatter declares `language: [en, zh, ja, fr, es]` (Simplified and Traditional Chinese share the `zh` code at platform level).

## Data Anonymisation & Compliance

- **Aggregate-only.** Every JSON/Markdown/LaTeX asset contains de-identified, aggregate frequency statistics and AI-synthesised narrative text. No patient-level records, no identifiable personal data, no protected clinical source text.
- **No protected originals.** No full-text reproduction of copyrighted articles, monographs, pharmacopoeias or proprietary databases. Terms and entities are normalised to structured codes and labels.
- **No clinical advice.** CYP450/DDI alerts and pregnancy-warning percentages are bibliometric signals for research and indexing, not clinical decision support, prescribing guidance or a substitute for professional judgement.
- **Open licence.** Released under CC BY 4.0. Attribution to TRANSCEND DATA LLC and a link to `https://www.tcmindex.top` are required; please cite the DOI once minted.
- **Operator.** TRANSCEND DATA LLC (Wyoming, USA). Website: https://www.tcmindex.top

## How to Cite

A machine-readable `CITATION.cff` (CFF 1.2.0) is provided at the repository root. **Primary citations** are the two minted permanent DOIs below (Hugging Face and Kaggle); the Zenodo concept DOI is an optional reserve and is still `PENDING`.

**Hugging Face (primary citation)**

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

**Kaggle (primary citation)**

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

`CITATION.cff` lists both DOIs under `identifiers` and powers GitHub's *Cite this repository* button. Zenodo fields remain optional: once a concept DOI is minted, fill `zenodo_hub_doi` in `doi_registry.json` and run `python inject_doi.py`.

Zenodo is now automatically archived through the GitHub Release hook; the latest dynamic DOI can be resolved at [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235).

## DOI Status

The two **minted primary DOIs** are listed first and are the canonical citations. The five Zenodo entries are **optional reserves** (`PENDING`): they render no badge and do not block release. When Zenodo syncs, fill `doi_registry.json` and run `python inject_doi.py` to update every README, `CITATION.cff`, `.zenodo.json` and the website import file.

Zenodo archiving is **active** via the GitHub Release hook; the latest dynamic DOI resolves at [latestdoi](https://zenodo.org/badge/latestdoi/1511380235).

| Asset | Platform | DOI | Status | Resolve |
| :--- | :--- | :--- | :--- | :--- |
| **Hub · Hugging Face Dataset** | Hugging Face | `10.57967/hf/12804` | **Active / Minted** | [https://doi.org/10.57967/hf/12804](https://doi.org/10.57967/hf/12804) |
| **Hub · Kaggle Dataset** | Kaggle | `10.34740/KAGGLE/DSV/25032714` | **Active / Minted** | [https://doi.org/10.34740/KAGGLE/DSV/25032714](https://doi.org/10.34740/KAGGLE/DSV/25032714) |
| Hub · Zenodo Concept DOI (GitHub-linked) | Zenodo | `10.5281/zenodo.PENDING_HUB_DOI` (concept reserve) | **Active (GitHub-linked)** | [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) |
| tcm-index-formulas (optional) | Zenodo | `10.5281/zenodo.PENDING_FORMULA_DOI` | Optional / PENDING | — |
| tcm-index-diseases (optional) | Zenodo | `10.5281/zenodo.PENDING_DISEASE_DOI` | Optional / PENDING | — |
| tcm-index-syndromes (optional) | Zenodo | `10.5281/zenodo.PENDING_SYNDROME_DOI` | Optional / PENDING | — |
| tcm-index-herbs (optional) | Zenodo | `10.5281/zenodo.PENDING_HERB_DOI` | Optional / PENDING | — |

## For AI Agents

This repository is agent-readable by design. Start with `SKILL.md`, then load the task-specific skills under `skills/`.

Live REST API (Cloudflare Workers gateway contract, same as `website/src/services/tcmApi.ts`):

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc\|n_asc\|title`, `lang`, `page`, `page_size`) | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [Search](https://www.tcmindex.top/www/en/search/index.html) |

Full REST API & MCP reference: [Developers / API docs](https://www.tcmindex.top/www/en/developers/index.html).

MCP tool surface (JSON-RPC 2.0, private/enterprise deployment): `/mcp/tools/clinical_cot_reasoning` (four-examination CoT chain and syndrome-transmission topology) plus the CYP450/DDI checker sandbox. Public read access is via the REST endpoints above; MCP Server deployment is part of the enterprise entitlement.

## DOI Backfill Workflow

1. Mint DOIs on Zenodo (hub concept DOI + 4 sub-corpora) or Figshare.
2. Edit `doi_registry.json` — replace the five `10.5281/zenodo.PENDING_*_DOI` values.
3. `python inject_doi.py --check` to validate the registry, then `python inject_doi.py` (or `--dry-run` first).
4. Import `doi_export_for_website.json` into the `www.tcmindex.top` D1 paper-index table.
5. Commit, tag a release and let Zenodo's GitHub hook mint the version DOI.

## License & Contact

Licensed under **CC BY 4.0**. Operated by **TRANSCEND DATA LLC (Wyoming, USA)** · https://www.tcmindex.top · Dataset titles, platform-specific slugs and tags live in `repo_naming_manifest.json`.

---

Generated from an on-disk scan of `Paper_Workspaces_4Domains`. Statistics are reproducible via `hub_stats.json`.
