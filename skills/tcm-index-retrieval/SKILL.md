---
name: tcm-index-retrieval
description: >-
  Search, list and resolve the 30,324 TCM Index review papers and their entities
  through the /api/v1 REST contract. Use when an agent needs to find a formula,
  herb, syndrome or disease review, its folder name, or its full detail payload.
license: CC-BY-4.0
version: 1.0.0
---

# Skill · TCM Index Retrieval

Parent: [`../../SKILL.md`](../../SKILL.md). Read `../../repo_naming_manifest.json` to map a
Chinese domain name to an English slug / `domain_id` before querying.

## Domain resolution

| User says | `domain` | `domain_id` | Workspace directory | Slug |
| :--- | :--- | ---: | :--- | :--- |
| 方剂 / formula(s) / 1 | `formula` | 1 | `01_Formula_Workspaces` | `tcm-index-formulas` |
| 药材 / herb(s) / 2 | `herb` | 2 | `04_Herb_Workspaces` | `tcm-index-herbs` |
| 证候 / 症状 / syndrome(s) / 3 | `syndrome` | 3 | `03_Syndrome_Workspaces` | `tcm-index-syndromes` |
| 疾病 / disease(s) / 4 | `disease` | 4 | `02_Disease_Workspaces` | `tcm-index-diseases` |

Accepted aliases come from `website/local_api_server.py` `DOMAIN_ALIASES`; the numeric
order differs from the folder order — always use the table above.

## Workflow

1. **Discover** — `GET /api/v1/papers/overview` for corpus-level counts, or
   `GET /api/v1/themes/overview` for the theme/dimension taxonomy.
2. **Filter** — `GET /api/v1/papers` with any of:
   - `domain` (slug or id), `q` (matches `title_zh`, `title_en`, `folder_name`),
   - `dim` (folder-name prefix, e.g. `F1`, `Dis2`, `Syn1`, `Herb3`),
   - `only_full=1` (exclude the 23 partially generated topics),
   - `sort=n_desc|n_asc|title`, `lang`, `page`, `page_size` (max 100).
   Only rows with `has_stats = 1` are returned.
3. **Resolve** — take `folder` (exact workspace directory name, URL-encode it) and call
   `GET /api/v1/papers/{domain}/{folder}?lang=<lang>`.
   The response carries `stats`, `seo`, `locale_seo`, `tables_markdown`, `body_markdown`,
   `assets`, `tex_urls`, `pdf_urls`, `files`, `body_available_langs`.
4. **Assets** — `GET /api/v1/papers/{domain}/{folder}/tex` and `/pdf` for LaTeX/PDF URLs.
5. **Entity lookup** — `GET /api/v1/search?q=<term>&lang=<lang>`;
   `GET /api/v1/resolve/{code_or_alias}` → `{code, domain, type, name}`;
   then `GET /api/v1/entity/{domain}/{code}?lang=<lang>` → `{entity, adapted, raw}`.
   `GET /api/v1/catalog/{domain}?prefix=<p>` enumerates a code prefix.

## Offline path resolution

```
Paper_Workspaces_4Domains/<workspace>/<folder>/
├── 00_cluster_stats_report.json
├── 01_cluster_stats_tables.md
├── 03_review_paper_zh.md
├── 04_review_paper_en.md
├── 05_review_paper_zhtw.md
├── 06_review_paper_zh.tex
├── 07_review_paper_en.tex
├── 08_seo_metadata_6lang.json
└── README.md
```

Use the `00_INDEX.json` in each workspace as an offline list of
`{folder, title, N}` when the API is unreachable.

## Examples

```bash
curl -s "https://www.tcmindex.top/api/v1/papers?domain=syndrome&dim=Syn1&only_full=1&sort=n_desc&page_size=10"
curl -s "https://www.tcmindex.top/api/v1/search?q=黄连解毒汤&lang=zh-CN"
curl -s "https://www.tcmindex.top/api/v1/resolve/甘草"
```

## Failure handling

- `lang` fallback chain: `zh-CN → zh-TW → en → ja → fr → es`; check
  `requested_lang`, `body_lang`, `fallback`, `body_available_langs` before quoting text.
- If `body_markdown` is null but `has_full_paper=true`, read the local
  `0[345]_review_paper_*.md` instead.
- Never invent a `folder` name: derive it from `items[].folder` or `00_INDEX.json`.
- Report `sample_size_N` with every quantitative claim; cite the DOI from
  `../../doi_export_for_website.json` once minted.
