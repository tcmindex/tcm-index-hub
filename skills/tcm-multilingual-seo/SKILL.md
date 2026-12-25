---
name: tcm-multilingual-seo
description: >-
  Work with 6-locale (zh-CN, zh-TW, en, ja, fr, es) SEO metadata, paper titles,
  abstracts and citation records of the TCM Index Hub. Use for multilingual
  discovery, dataset cards, Hugging Face / ModelScope metadata, BibTeX/CFF citation
  generation and DOI-aware publishing workflows.
license: CC-BY-4.0
version: 1.0.0
---

# Skill · Multilingual SEO, Metadata & Citation

Parent: [`../../SKILL.md`](../../SKILL.md).
Naming: [`../../repo_naming_manifest.json`](../../repo_naming_manifest.json).
DOI: [`../../doi_registry.json`](../../doi_registry.json), [`../../inject_doi.py`](../../inject_doi.py).

## Locale contract

| Code | Used in | Notes |
| :--- | :--- | :--- |
| `zh-CN` | Review body `03_review_paper_zh.md`, SEO locale, README | Simplified Chinese |
| `zh-TW` | Review body `05_review_paper_zhtw.md`, SEO locale, README | Traditional Chinese |
| `en` | Review body `04_review_paper_en.md`, SEO locale, README (default) | English |
| `ja` | SEO locale, README | Japanese |
| `fr` | SEO locale, README | French |
| `es` | SEO locale, README | Spanish |

`08_seo_metadata_6lang.json` structure:

```json
{
  "cluster_id": "...", "domain": "Herb", "sample_size_N": 1476,
  "supported_languages": ["zh-CN","zh-TW","en","ja","fr","es"],
  "locales": {
    "zh-CN": {
      "seo_title": "...", "seo_description": "...", "seo_keywords": ["..."],
      "paper_title": "...", "summary": "...", "methodology_note": "..."
    }
  }
}
```

Fallback chain (`website/local_api_server.py` `LANG_FALLBACK`):
`zh-CN → zh-TW → en → ja → fr → es`.
API detail returns `seo`, `locale_seo`, `lang`, `requested_lang`, `body_lang`.
Never fabricate a missing locale — follow the fallback chain and label it.

## Platform metadata

Hugging Face / ModelScope dataset cards (and every `README*.md`) carry YAML frontmatter:

```yaml
---
license: cc-by-4.0
language: [en, zh, ja, fr, es]
tags: [traditional-chinese-medicine, computational-tcm, knowledge-graph, bibliometrics, mcp]
pretty_name: TCM Index Hub
---
```

`repo_naming_manifest.json` holds the per-platform English slug, Dataset Title
(English main title + Chinese subtitle) and Tags for GitHub, Hugging Face,
ModelScope, Kaggle and Zenodo — always use those exact strings when publishing.

## Citation & DOI workflow

1. `CITATION.cff` (CFF 1.2.0) is authoritative for GitHub "Cite this repository"
   and the Zenodo GitHub release hook; `.zenodo.json` holds deposition metadata.
2. BibTeX template lives in every `README*.md` with `doi = {PENDING_DOI}`.
3. Once DOIs are minted (Zenodo concept DOI + 4 sub-corpora, or Figshare):
   - fill the five keys in `doi_registry.json`;
   - `python inject_doi.py --check` → `python inject_doi.py`;
   - the script rewrites all `README*.md` badges/BibTeX, `CITATION.cff`, `.zenodo.json`,
     and emits `doi_export_for_website.json` for the `www.tcmindex.top` D1 paper-index table.
4. Always resolve DOIs as `https://doi.org/<doi>` and keep
   `10.5281/zenodo.PENDING_*_DOI` placeholders visible until a real DOI exists.

## Agent rules

- Use `locales.<lang>.seo_keywords` verbatim for tags/discovery; do not machine-translate
  Chinese medical terms (证候, 归经, 君臣佐使) without noting the translation.
- Keep `paper_title` distinct from `seo_title`; the latter is short and metric-oriented.
- Preserve `methodology_note` when summarising — it documents the orthogonal
  stratification design and de-biasing steps.
- Attribution: CC BY 4.0, TRANSCEND DATA LLC, https://www.tcmindex.top.
