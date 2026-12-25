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

A machine-readable `CITATION.cff` (CFF 1.2.0) is provided at the repository root. Until the Zenodo DOI is minted, use the following BibTeX template — the `doi` field is a placeholder that `inject_doi.py` replaces automatically:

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

`CITATION.cff` is also wired into GitHub's *Cite this repository* button and Zenodo's GitHub release hook.

## DOI Status

Concept DOI and the four sub-corpus DOIs are pending. Fill `doi_registry.json`, then run `python inject_doi.py` to update every README, `CITATION.cff`, `.zenodo.json` and generate the website import file.

| Asset | DOI (placeholder) | Resolve |
| :--- | :--- | :--- |
| Hub · Concept DOI | `10.5281/zenodo.PENDING_HUB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HUB_DOI |
| tcm-index-formulas | `10.5281/zenodo.PENDING_FORMULA_DOI` | https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI |
| tcm-index-diseases | `10.5281/zenodo.PENDING_DISEASE_DOI` | https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI |
| tcm-index-syndromes | `10.5281/zenodo.PENDING_SYNDROME_DOI` | https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI |
| tcm-index-herbs | `10.5281/zenodo.PENDING_HERB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HERB_DOI |

## For AI Agents

This repository is agent-readable by design. Start with `SKILL.md`, then load the task-specific skills under `skills/`.

Live REST API (Cloudflare Workers gateway contract, same as `website/src/services/tcmApi.ts`):

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc|n_asc|title`, `lang`, `page`, `page_size`) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Themes](https://www.tcmindex.top/www/en/themes/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [API docs](https://www.tcmindex.top/www/en/developers/index.html) |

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
