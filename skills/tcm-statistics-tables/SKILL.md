---
name: tcm-statistics-tables
description: >-
  Extract and interpret anonymised aggregate statistics JSON and publication-ready
  Markdown three-line tables (三线表) from any of the 30,324 TCM Index review topics.
  Use for bibliometrics, Top-N rankings, evidence tables or dataset construction.
license: CC-BY-4.0
version: 1.0.0
---

# Skill · Statistics & Three-Line Tables

Parent: [`../../SKILL.md`](../../SKILL.md). Retrieval: [`../tcm-index-retrieval/SKILL.md`](../tcm-index-retrieval/SKILL.md).

## Sources

| Layer | Location | Format |
| :--- | :--- | :--- |
| Live API | `GET /api/v1/papers/{domain}/{folder}` → `stats`, `tables_markdown` | JSON + Markdown |
| Offline | `<folder>/00_cluster_stats_report.json` | JSON |
| Offline | `<folder>/01_cluster_stats_tables.md` | Markdown 三线表 |
| Per-topic index | `<workspace>/00_INDEX.json` | `{folder, title, N}` |

## JSON schema (common fields)

```json
{
  "domain": "Herb|Formula|Disease|Syndrome",
  "folder_name": "...",
  "dimension": "归经分布×四气五味",
  "draft_title": "...",
  "sample_size_N": 1476,
  "<top_*>": [{"<name-key>": "NF-κB", "freq": 1192, "pct": 80.8}]
}
```

`freq` is an absolute count within the cluster; `pct` = `freq / sample_size_N * 100`
rounded to one decimal. Always recompute and sanity-check `pct` against `sample_size_N`.

## Domain-specific key map

| Domain | Statistic groups |
| :--- | :--- |
| Formula | `herb_count_stats`, `total_grams_stats`, `pregnancy_warning_pct`, `ddi_warning_pct`, `top_herbs`, `top_pairs`, `top_diseases`, `top_mechanisms`, `top_comparative_formulas` |
| Disease | `top_patterns`, `top_methods`, `top_formulas`, `top_patent_medicines`, `top_confounding_diseases`, `top_acupoints` |
| Syndrome | `top_core_symptoms`, `top_formulas`, `top_herbs`, `top_transmission_targets`, `top_confounding_syndromes`, `top_acupoints` |
| Herb | `top_targets`, `top_pair_herbs`, `cyp450_impact_stats`, `top_ddi_drug_classes`, `top_processed_products`, `top_formulas` |

## Three-line table convention

`01_cluster_stats_tables.md` uses classic 三线表 (top rule, header rule, bottom rule):

```markdown
# <draft_title>

- **数据域**：... | **纳入药材味数**：$N = 1476$ 味

## 表 1：... (Top 10)
| 排名 | 分子靶点/通路 | 频次($n$) | ... |
| :---: | :--- | :---: | ... |
| 1 | NF-κB | 1192 | ... |
```

- Table 1 in the herb domain triples targets / pair herbs / high-risk DDI drug classes.
- Table 2 in the herb domain covers `cyp450_impact_stats` (enzyme, n, pct) and
  `top_processed_products` (规格, 频次).

## Agent rules

1. Always state `sample_size_N` next to any percentage; percentages are cluster-internal,
   not population prevalences.
2. Do not merge or sum frequencies across topics — clusters overlap by design
   (cumulative N = 1,416,649 is an analytic sample count, not unique entities).
3. Preserve the original `freq` / `pct` values; do not re-rank by an inferred metric.
4. When converting a table to CSV/Parquet for Kaggle/Hugging Face, keep `cluster_id`,
   `domain`, `sample_size_N`, `rank`, `name`, `freq`, `pct` columns.
5. Data is aggregate and anonymised: never attempt to reconstruct individual records,
   and never present these signals as clinical evidence (see parent SKILL.md §8).
6. Cite `../../CITATION.cff` / the DOI from `../../doi_registry.json` in any output that
   redistributes derived tables.
