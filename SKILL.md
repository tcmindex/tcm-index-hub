---
name: tcm-index-hub
description: >-
  Query the TCM Index Hub — a 30,324-topic, four-domain corpus of computational
  Traditional Chinese Medicine review papers — through its master index, REST API
  and MCP tool surface. Use when an agent needs formula / herb / syndrome / disease
  reviews, Markdown three-line statistical tables, 6-language SEO metadata,
  citation/DOI records, or CYP450 / drug-drug-interaction (DDI) safety alerts.
  Works with Cursor, Claude Code, Gemini CLI, OpenAI Codex and any MCP-capable client.
license: CC-BY-4.0
version: 1.0.0
---

# TCM Index Hub · Agent Skill

> Operator: **TRANSCEND DATA LLC (Wyoming, USA)** · Website: https://www.tcmindex.top · License: CC BY 4.0

## 1. What this repository is

`tcm-index-hub` is the **master index and distribution descriptor** for four open-science
review-paper corpora. It does **not** duplicate the 5.293 GB of paper bodies; it tells an
agent exactly where and how to find them.

| Domain | English repo slug | API `domain_id` | Topics | Cumulative N | Files | Size (GB) |
| :--- | :--- | ---: | ---: | ---: | ---: | ---: |
| formulas | `tcm-index-formulas` | 1 | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `tcm-index-diseases` | 4 | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `tcm-index-syndromes` | 3 | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `tcm-index-herbs` | 2 | 7,888 | 428,604 | 70,957 | 1.281 |
| **TOTAL** | `tcm-index-hub` | — | **30,324** | **1,416,649** | **272,942** | **5.293** |

Counts come from a full on-disk scan of `Paper_Workspaces_4Domains` (see `hub_stats.json`).
`domain_id` follows the live API contract in `website/src/services/tcmApi.ts` /
`website/adapters.py`: `1=formula, 2=herb, 3=syndrome, 4=disease`.
Note the workspace folder order differs from the numeric domain order
(`PAPER_DOMAIN_DIRS = {1: 01_Formula, 2: 04_Herb, 3: 03_Syndrome, 4: 02_Disease}`).

## 2. When to load this skill

- Answering research questions about TCM formulas, herbs, syndromes or diseases with **quantitative backing**.
- Locating a specific review paper, its statistical tables or its LaTeX/PDF assets.
- Building a literature-review, bibliometrics or knowledge-graph pipeline over the four corpora.
- Checking CYP450 enzyme impact and western-drug interaction (DDI) risk signals for an herb cluster.
- Producing multilingual (zh-CN / zh-TW / en / ja / fr / es) titles, abstracts or SEO metadata.
- Generating correct citations, CFF entries or DOI records for a downstream publication.

For a narrow task, load the matching sub-skill instead of the whole hub:

| Sub-skill | Load when |
| :--- | :--- |
| [`skills/tcm-index-retrieval/SKILL.md`](skills/tcm-index-retrieval/SKILL.md) | Search / list / resolve papers and entities via REST |
| [`skills/tcm-statistics-tables/SKILL.md`](skills/tcm-statistics-tables/SKILL.md) | Need aggregate stats JSON or Markdown three-line tables |
| [`skills/tcm-cyp450-ddi/SKILL.md`](skills/tcm-cyp450-ddi/SKILL.md) | CYP450 / P-gp / DDI / pregnancy-warning alerts |
| [`skills/tcm-multilingual-seo/SKILL.md`](skills/tcm-multilingual-seo/SKILL.md) | 6-locale SEO metadata, titles, abstracts, citations |

## 3. Master index files (read these first, offline, no network needed)

| File | Purpose |
| :--- | :--- |
| `hub_stats.json` | Reproducible scan results: per-domain topics, N, files, bytes, completeness, 23 partial folders |
| `repo_naming_manifest.json` | Canonical English slugs + per-platform Dataset Titles / Tags for GitHub, Hugging Face, ModelScope, Kaggle, Zenodo |
| `doi_registry.json` | 7 DOI slots: `huggingface_doi` / `kaggle_doi` (minted primary) + `zenodo_hub_doi` (alias of `hub_doi`) and 4 sub-corpus reserves (optional / PENDING) |
| `doi_export_for_website.json` | Website- and D1-ready export: `hf_doi`, `kaggle_doi`, `resolve_urls`, `citation_bibtex`, `jsonld`, `zenodo_badge_url` / `zenodo_latestdoi_url`, `rows` |
| `CITATION.cff` / `.zenodo.json` | Machine-readable citation and Zenodo deposition metadata |
| `README*.md` (7 files, 6 languages) | Human-facing hub documentation; `README.md` is the English default |
| `skills/tcm-index-tools.json` | Flat tool manifest mapping MCP tool names → REST endpoints → response fields |

**Routing rule:** resolve a human/Chinese query to an English slug via
`repo_naming_manifest.json` → get `domain_id` → call the API → fall back to the
local workspace path (`Paper_Workspaces_4Domains/<workspace>/<folder>/`) when offline.

### 3.1 Unified website routing & multilingual portals

All public website pages follow the pseudo-static route
`https://www.tcmindex.top/www/{lang}/{function}/{target}.html` with
`{lang}` in `en | zh-CN | zh-TW | ja | fr | es`. Functional entries:
`home/index.html`, `themes/index.html`, `papers/index.html`,
`search/index.html`, `developers/index.html`, `pricing/index.html`;
domain review lists: `papers/{formula|disease|syndrome|herb}/index.html`.

| Language | Home | Themes | Papers | Search | Developers / API | Pricing |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

| Domain | English repo slug | API `domain_id` | Theme portal | Review-paper list (`en`) |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/en/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/en/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/en/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/en/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/en/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/en/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/en/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/en/papers/herb/index.html) |

Agent routing rule: resolve a locale first, then pick the functional entry; for REST/MCP details use the [Developers / API docs](https://www.tcmindex.top/www/en/developers/index.html).


### 3.2 Canonical citation identifiers (minted)

Two permanent DOIs are already minted and are the **primary citations**. Use them in
any generated citation, JSON-LD `identifier`, or response that credits the hub:

| Platform | DOI | Resolve | Landing / revision |
| :--- | :--- | :--- | :--- |
| Hugging Face | `10.57967/hf/12804` | [https://doi.org/10.57967/hf/12804](https://doi.org/10.57967/hf/12804) | [Dataset](https://huggingface.co/datasets/tcmindex/tcm-index-hub) · revision `af92edc` |
| Kaggle | `10.34740/KAGGLE/DSV/25032714` | [https://doi.org/10.34740/KAGGLE/DSV/25032714](https://doi.org/10.34740/KAGGLE/DSV/25032714) | [Dataset](https://www.kaggle.com/dsv/25032714) |

`doi_registry.json` holds `huggingface_doi`, `kaggle_doi`, `zenodo_hub_doi` (alias of
`hub_doi`) and the four sub-corpus keys. `doi_export_for_website.json` exposes
`hf_doi`, `kaggle_doi`, `resolve_urls`, `citation_bibtex` and a schema.org `jsonld`
block for the website / D1 backfill; the two canonical BibTeX entries live in its
`citation_bibtex` object. Zenodo archiving is **GitHub-Release-linked and active**:
the official dynamic badge `https://zenodo.org/badge/github/1511380235.svg` resolves
through [latestdoi](https://zenodo.org/badge/latestdoi/1511380235) (GitHub repo ID
`1511380235`), which always returns the newest minted version DOI — no waiting
required. `zenodo_badge_url`, `zenodo_latestdoi_url` and `zenodo_github_repo_id` are
recorded in `doi_registry.json` and `doi_export_for_website.json`. The
`zenodo_hub_doi` / `hub_doi` concept reserve and the four sub-corpus keys stay
`PENDING` until synced; never emit those as minted DOIs. The Hugging Face and
Kaggle DOIs remain the authoritative primary citations.

## 4. REST API (public, read-only)

Base URL in production: `https://www.tcmindex.top` (or `VITE_API_BASE_URL`).
Local development gateway: `http://127.0.0.1:8787` / vite proxy `http://127.0.0.1:3000`.
Contract: `website/src/services/tcmApi.ts`; implementation reference: `website/local_api_server.py`.

| Endpoint | Key parameters | Returns | Docs / Live |
| :--- | :--- | :--- | :--- |
| `GET /api/v1/health` | — | `{ok: true}` | [API docs](https://www.tcmindex.top/www/en/developers/index.html) |
| `GET /api/v1/papers/overview` | — | Aggregate counts per domain | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/papers` | `domain`, `q`, `dim`, `only_full=1`, `sort=n_desc\|n_asc\|title`, `lang`, `page`, `page_size` (≤100) | `{total, items: PaperListItem[], dim}` | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | `lang` | `{stats, seo, locale_seo, tables_markdown, body_markdown, tex_urls, pdf_urls, files, ...}` | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | — | LaTeX / PDF asset URLs | [Papers](https://www.tcmindex.top/www/en/papers/index.html) |
| `GET /api/v1/search` | `q`, `domain`, `lang`, `page`, `page_size` | `{q, mode, total, items: SearchHit[]}` | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` | `lang` | `{entity, adapted, raw, fallback, requested_lang}` | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/resolve/{code_or_alias}` | — | `{input, code, domain, type, name}` | [Search](https://www.tcmindex.top/www/en/search/index.html) |
| `GET /api/v1/catalog/{domain}` | `page`, `page_size`, `prefix`, `lang` | Catalog page | [Themes](https://www.tcmindex.top/www/en/themes/index.html) |
| `GET /api/v1/themes/overview` | — | Theme taxonomy, `entity_grand_total`, `paper_total` | [Themes](https://www.tcmindex.top/www/en/themes/index.html) |
| `GET /api/v1/themes/{domain}/{category_slug}` | — | Category detail | [Themes](https://www.tcmindex.top/www/en/themes/index.html) |
| `GET /api/v1/entitlements` | — | Access-tier matrix | [API docs](https://www.tcmindex.top/www/en/developers/index.html) |

Full REST API & MCP reference: [Developers / API docs](https://www.tcmindex.top/www/en/developers/index.html).

`domain` accepts `formula|1|方剂`, `herb|2|药材`, `syndrome|3|证候|症状`, `disease|4|疾病`.
`lang` accepts `zh-CN`, `zh-TW`, `en`, `ja`, `fr`, `es` with fallback chain
`["zh-CN","zh-TW","en","ja","fr","es"]`.
`PaperListItem` fields: `cluster_id, domain, type, folder, title_zh, title_en,
sample_size_N, entity_count, dim, dim_label, has_stats, has_full_paper, has_tables,
has_seo, seo`.

### Minimal examples

```bash
# List the 20 largest formula reviews
curl -s "https://www.tcmindex.top/api/v1/papers?domain=formula&sort=n_desc&page_size=20"

# Full paper detail (stats + three-line tables + body + TeX/PDF URLs)
curl -s "https://www.tcmindex.top/api/v1/papers/herb/Herb1_0001_%E5%BD%92%E5%A4%A7%E8%82%A0%E7%BB%8F__%E5%AF%92_N1476?lang=en"

# Cross-domain entity search
curl -s "https://www.tcmindex.top/api/v1/search?q=%E9%BB%84%E8%BF%9E&lang=zh-CN"
```

```python
import requests
base = "https://www.tcmindex.top/api/v1"
d = requests.get(f"{base}/papers/formula/F1_0001_清热解毒剂__清法_热毒壅盛_N344",
                 params={"lang": "en"}).json()
print(d["stats"]["sample_size_N"], d["tables_markdown"][:400])
```

## 5. MCP interface

MCP Server (JSON-RPC 2.0) is the **enterprise/private deployment** surface; public
read access uses the REST endpoints above. Tool names and schemas are declared in
`skills/tcm-index-tools.json`.

| Tool | Purpose | Backing endpoint |
| :--- | :--- | :--- |
| `tcm_index_list_papers` | List/filter the 30,324 review papers | `/api/v1/papers` |
| `tcm_index_get_paper` | Full stats + tables + body for one cluster | `/api/v1/papers/{domain}/{folder}` |
| `tcm_index_search_entities` | Cross-domain entity/alias search | `/api/v1/search`, `/api/v1/resolve/{code}` |
| `tcm_index_get_statistics` | Aggregate stats JSON and three-line tables | `/api/v1/papers/{domain}/{folder}` (`stats`, `tables_markdown`) |
| `tcm_index_check_cyp450_ddi` | CYP450 / P-gp / DDI / pregnancy alerts | `cyp450_impact_stats`, `top_ddi_drug_classes`, `pregnancy_warning_pct`, `ddi_warning_pct` |
| `tcm_index_get_seo_metadata` | 6-locale SEO titles/descriptions/keywords | `/api/v1/papers/{domain}/{folder}` (`seo`, `locale_seo`) |
| `tcm_index_clinical_cot` | Four-examination CoT chain + syndrome-transmission topology | `/mcp/tools/clinical_cot_reasoning` |

Example JSON-RPC call:

```json
{"jsonrpc":"2.0","id":1,"method":"tools/call",
 "params":{"name":"tcm_index_check_cyp450_ddi",
           "arguments":{"domain":"herb","folder":"Herb1_0001_归大肠经__寒_N1476","lang":"en"}}}
```

## 6. Recipe: retrieve a review on any of the four domains

1. Normalise the request to `domain` + optional keyword `q` + optional dimension prefix `dim` (e.g. `F1`, `Herb3`).
2. `GET /api/v1/papers?domain=<d>&q=<q>&only_full=1&sort=n_desc&page_size=20`.
3. Pick `folder` from `items[]` (they are the exact workspace directory names).
4. `GET /api/v1/papers/<domain>/<folder>?lang=<lang>` to obtain `stats`, `tables_markdown`,
   `body_markdown`, `tex_urls`, `pdf_urls`, `seo`.
5. Offline fallback: read `Paper_Workspaces_4Domains/<workspace>/<folder>/` — the 9 assets
   are `00_cluster_stats_report.json`, `01_cluster_stats_tables.md`,
   `03_review_paper_zh.md`, `04_review_paper_en.md`, `05_review_paper_zhtw.md`,
   `06_review_paper_zh.tex`, `07_review_paper_en.tex`, `08_seo_metadata_6lang.json`, `README.md`.
6. Always report `sample_size_N` alongside any percentage, and cite the minted Hugging Face or Kaggle DOI.

## 7. Statistical field quick-reference (per domain)

| Domain | Keys in `00_cluster_stats_report.json` |
| :--- | :--- |
| formula | `herb_count_stats`, `total_grams_stats`, `pregnancy_warning_pct`, `ddi_warning_pct`, `top_herbs`, `top_pairs`, `top_diseases`, `top_mechanisms`, `top_comparative_formulas` |
| disease | `top_patterns`, `top_methods`, `top_formulas`, `top_patent_medicines`, `top_confounding_diseases`, `top_acupoints` |
| syndrome | `top_core_symptoms`, `top_formulas`, `top_herbs`, `top_transmission_targets`, `top_confounding_syndromes`, `top_acupoints` |
| herb | `top_targets`, `top_pair_herbs`, `cyp450_impact_stats`, `top_ddi_drug_classes`, `top_processed_products`, `top_formulas` |

Common to all: `domain`, `folder_name`, `dimension`, `draft_title`, `sample_size_N`.
Top-N entries are `{ "<name-key>": str, "freq": int, "pct": float }` triples.

## 8. Guardrails (must be respected by the agent)

- **Aggregate-only data.** No patient-level records, no identifiable personal data, no protected
  clinical source text, no reproduction of copyrighted full texts. Do not attempt to
  reverse-engineer individual cases from percentages.
- **Not clinical advice.** CYP450/DDI alerts, pregnancy warnings and dosage statistics are
  bibliometric research signals. Never present them as prescribing guidance, diagnosis or a
  substitute for professional judgement; always attach the disclaimer.
- **Attribution.** CC BY 4.0 — credit **TRANSCEND DATA LLC**, link https://www.tcmindex.top,
  and cite the minted Hugging Face (`10.57967/hf/12804`) or Kaggle (`10.34740/KAGGLE/DSV/25032714`)
  DOI from `doi_registry.json` / `doi_export_for_website.json`. Never cite a PENDING Zenodo DOI.
- **Language fallback.** If a locale is missing, follow the fallback chain rather than
  fabricating translations; labels from `08_seo_metadata_6lang.json` are authoritative.
- **No estimates.** Quote `hub_stats.json` for counts; do not extrapolate topic numbers.

## 9. Maintenance

`huggingface_doi` and `kaggle_doi` are already minted; the Zenodo concept DOI and
four sub-corpus DOIs are optional reserves. When Zenodo syncs, fill `zenodo_hub_doi`
(or `hub_doi`) plus `formula_doi` / `disease_doi` / `syndrome_doi` / `herb_doi` in
`doi_registry.json`, then run `python inject_doi.py` from the hub root. It rebuilds
all `README*.md` badges (pending keys render as HTML comments, never broken images),
updates BibTeX / DOI tokens, `CITATION.cff`, `.zenodo.json` and the manifest Zenodo
URLs, and regenerates `doi_export_for_website.json` for the `www.tcmindex.top` D1
table and JSON-LD. Use `--check` to validate, `--dry-run` to preview and `--backup`
for copies; `previous_dois` supports replacing a DOI that has changed.
