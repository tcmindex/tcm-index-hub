---
name: tcm-cyp450-ddi
description: >-
  Query CYP450 / P-gp enzyme-impact statistics, herb–drug interaction (DDI) drug-class
  warnings, processed-product distributions and pregnancy/DDI warning percentages
  across the TCM Index herb and formula corpora. Use for herb safety research,
  interaction-review pipelines and drug-interaction alerting prototypes.
license: CC-BY-4.0
version: 1.0.0
---

# Skill · CYP450 / DDI Safety Alerts

Parent: [`../../SKILL.md`](../../SKILL.md).
Related: [`../tcm-statistics-tables/SKILL.md`](../tcm-statistics-tables/SKILL.md),
[`../tcm-index-retrieval/SKILL.md`](../tcm-index-retrieval/SKILL.md).

## Where the signals live

| Signal | Field | Domain |
| :--- | :--- | :--- |
| CYP450 / P-gp enzyme impact | `cyp450_impact_stats` (enzyme, involved-herb count, pct) | Herb |
| High-risk western drug classes | `top_ddi_drug_classes` | Herb |
| Processed / prepared specifications | `top_processed_products` | Herb |
| Pair herbs (compatibility) | `top_pair_herbs` | Herb |
| Molecular targets | `top_targets` | Herb |
| Pregnancy contraindication share | `pregnancy_warning_pct` | Formula |
| DDI warning share | `ddi_warning_pct` | Formula |
| Dose / gram distribution | `total_grams_stats`, `herb_count_stats` | Formula |

Live: `GET /api/v1/papers/{domain}/{folder}` → `stats.<field>` and `tables_markdown`.
Offline: `<folder>/00_cluster_stats_report.json` and `01_cluster_stats_tables.md`.
MCP tool: `tcm_index_check_cyp450_ddi` (see `../tcm-index-tools.json`).
A live executable checker sandbox is described in
`website/src/data/extendedEntities.ts` (`Live Executable CYP450 & Drug Interaction Checker
for MCP Tool Sandbox`) and `/mcp/tools/clinical_cot_reasoning` covers four-examination CoT
plus syndrome-transmission topology.

## Worked example (real on-disk values)

Cluster `Herb1_0001_归大肠经__寒_N1476`, N = 1476:

| Enzyme / transporter | n | pct |
| :--- | ---: | ---: |
| CYP3A4 | 1418 | 96.1% |
| CYP1A2 | 1400 | 94.9% |
| CYP2C9 | 1388 | 94.0% |
| P-gp | 1381 | 93.6% |
| CYP2D6 | 613 | 41.5% |

Top DDI drug classes: 活菌制剂 473, 降糖药 402, 强心苷类 378, 非甾体抗炎药 272,
免疫抑制剂 262, 他汀类 191, 抗凝药 190, 降压药 180, 口服降糖药 138, 抗心律失常药 121.
Top targets: NF-κB 1192 (80.8%), AMPK 582 (39.4%), COX-2 431 (29.2%).

## Reasoning workflow for an agent

1. Resolve the herb/formula cluster (`tcm-index-retrieval`), record `sample_size_N`.
2. Pull `cyp450_impact_stats` (or `pregnancy_warning_pct` / `ddi_warning_pct` for formulas).
3. Join with `top_ddi_drug_classes` / `top_processed_products` / `top_pair_herbs` for context.
4. Rank by `pct` descending and label each as "bibliometric signal, N = …".
5. Cross-check against `08_seo_metadata_6lang.json` → `locales.<lang>.seo_description`
   for the human-curated summary, which often states the headline percentages.
6. Emit a structured alert object, e.g.:

```json
{
  "cluster_id": "Herb1_0001_归大肠经__寒_N1476",
  "sample_size_N": 1476,
  "enzyme_alerts": [{"enzyme": "CYP3A4", "n": 1418, "pct": 96.1}],
  "ddi_classes": ["活菌制剂", "降糖药", "强心苷类"],
  "disclaimer": "Bibliometric research signal only. Not clinical decision support."
}
```

## Mandatory guardrails

- **These are aggregate bibliometric signals**, not pharmacokinetic measurements,
  inhibition constants, or verified interaction mechanisms. Do not phrase them as
  "inhibits CYP3A4" for a specific patient or product.
- Never output a prescribing recommendation, dose adjustment, contraindication verdict
  or "safe/unsafe" binary judgment. Say "requires monitoring / flagged in the literature
  corpus" instead.
- Attach the disclaimer: *"CYP450/DDI alerts and pregnancy-warning percentages are
  bibliometric signals for research and indexing, not clinical decision support,
  prescribing guidance or a substitute for professional judgement."*
- Keep attribution to TRANSCEND DATA LLC, https://www.tcmindex.top and CC BY 4.0.
