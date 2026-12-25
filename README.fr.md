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

> Index multilingue et ouvert de quatre corpus de revues thématiques en médecine chinoise computationnelle — conçu pour la diffusion mondiale, les agents IA et l'attribution de DOI.

## Portails multilingues et index des catégories (Multilingual Portals & Category Index)

Routage unifié : `https://www.tcmindex.top/www/{lang}/{function}/{target}.html`. Locales prises en charge : `en`, `zh-CN`, `zh-TW`, `ja`, `fr`, `es`.

### Matrice 6 langues × portails

Chaque ligne correspond à une langue ; chaque cellule est un lien direct vers l'entrée fonctionnelle de cette langue.

| Langue | Accueil | Thèmes | Revues | Recherche | API développeurs | Tarifs |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: |
| English (`en`) | [Home](https://www.tcmindex.top/www/en/home/index.html) | [Themes](https://www.tcmindex.top/www/en/themes/index.html) | [Papers](https://www.tcmindex.top/www/en/papers/index.html) | [Search](https://www.tcmindex.top/www/en/search/index.html) | [API](https://www.tcmindex.top/www/en/developers/index.html) | [Pricing](https://www.tcmindex.top/www/en/pricing/index.html) |
| 简体中文 (`zh-CN`) | [Home](https://www.tcmindex.top/www/zh-CN/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-CN/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-CN/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-CN/search/index.html) | [API](https://www.tcmindex.top/www/zh-CN/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-CN/pricing/index.html) |
| 繁體中文 (`zh-TW`) | [Home](https://www.tcmindex.top/www/zh-TW/home/index.html) | [Themes](https://www.tcmindex.top/www/zh-TW/themes/index.html) | [Papers](https://www.tcmindex.top/www/zh-TW/papers/index.html) | [Search](https://www.tcmindex.top/www/zh-TW/search/index.html) | [API](https://www.tcmindex.top/www/zh-TW/developers/index.html) | [Pricing](https://www.tcmindex.top/www/zh-TW/pricing/index.html) |
| 日本語 (`ja`) | [Home](https://www.tcmindex.top/www/ja/home/index.html) | [Themes](https://www.tcmindex.top/www/ja/themes/index.html) | [Papers](https://www.tcmindex.top/www/ja/papers/index.html) | [Search](https://www.tcmindex.top/www/ja/search/index.html) | [API](https://www.tcmindex.top/www/ja/developers/index.html) | [Pricing](https://www.tcmindex.top/www/ja/pricing/index.html) |
| Français (`fr`) | [Home](https://www.tcmindex.top/www/fr/home/index.html) | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) | [Search](https://www.tcmindex.top/www/fr/search/index.html) | [API](https://www.tcmindex.top/www/fr/developers/index.html) | [Pricing](https://www.tcmindex.top/www/fr/pricing/index.html) |
| Español (`es`) | [Home](https://www.tcmindex.top/www/es/home/index.html) | [Themes](https://www.tcmindex.top/www/es/themes/index.html) | [Papers](https://www.tcmindex.top/www/es/papers/index.html) | [Search](https://www.tcmindex.top/www/es/search/index.html) | [API](https://www.tcmindex.top/www/es/developers/index.html) | [Pricing](https://www.tcmindex.top/www/es/pricing/index.html) |

### Accès direct aux quatre domaines

Les liens de domaine de ce README pointent par défaut vers `fr` (`/www/fr/...`) ; changez de langue via la matrice ci-dessus.

| Domaine | Slug du dépôt | API `domain_id` | Portail thèmes | Liste des revues |
| :--- | :--- | :---: | :--- | :--- |
| Formula | [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | `1` | [Formula themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Formula reviews](https://www.tcmindex.top/www/fr/papers/formula/index.html) |
| Disease | [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | `4` | [Disease themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Disease reviews](https://www.tcmindex.top/www/fr/papers/disease/index.html) |
| Syndrome | [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | `3` | [Syndrome themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Syndrome reviews](https://www.tcmindex.top/www/fr/papers/syndrome/index.html) |
| Herb | [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | `2` | [Herb themes](https://www.tcmindex.top/www/fr/themes/index.html) | [Herb reviews](https://www.tcmindex.top/www/fr/papers/herb/index.html) |

## En un coup d'œil

Les chiffres ci-dessous proviennent d'un balayage complet du disque de `Paper_Workspaces_4Domains` (2026-12-25, UTC+8) : aucune estimation, aucune extrapolation.

| Domaine | Répertoire | Slug du dépôt | Sujets | N cumulé | Fichiers | Taille (Go) |
| :--- | :--- | :--- | ---: | ---: | ---: | ---: |
| formulas | `01_Formula_Workspaces` | [`tcm-index-formulas`](https://www.tcmindex.top/www/fr/papers/formula/index.html) | 3,928 | 175,958 | 35,495 | 0.725 |
| diseases | `02_Disease_Workspaces` | [`tcm-index-diseases`](https://www.tcmindex.top/www/fr/papers/disease/index.html) | 1,861 | 44,915 | 16,744 | 0.322 |
| syndromes | `03_Syndrome_Workspaces` | [`tcm-index-syndromes`](https://www.tcmindex.top/www/fr/papers/syndrome/index.html) | 16,647 | 767,172 | 149,746 | 2.964 |
| herbs | `04_Herb_Workspaces` | [`tcm-index-herbs`](https://www.tcmindex.top/www/fr/papers/herb/index.html) | 7,888 | 428,604 | 70,957 | 1.281 |
| **TOTAL** | — | [`tcm-index-hub`](https://github.com/tcm-index/tcm-index-hub) | **30,324** | **1,416,649** | **272,942** | **5.293** |

Chaque sujet est un cluster stratifié avec son propre effectif N. Le N cumulé somme les N de tous les sujets de l'index (les clusters peuvent se chevaucher par conception : il s'agit d'un effectif d'analyse, non d'entités uniques).

## Carte des dépôts

La colonne `domain_id` correspond au contrat de l'API REST en production (`1=formula, 2=herb, 3=syndrome, 4=disease`).

| Slug du dépôt | Domaine | API domain_id | Périmètre |
| :--- | :--- | :---: | :--- |
| [`tcm-index-formulas`](https://github.com/tcm-index/tcm-index-formulas) | formulas | `1` | Revues de science formulaire computationnelle et de métrologie des doses |
| [`tcm-index-diseases`](https://github.com/tcm-index/tcm-index-diseases) | diseases | `4` | Revues intégratives des règles syndrome-thérapeutique par maladie |
| [`tcm-index-syndromes`](https://github.com/tcm-index/tcm-index-syndromes) | syndromes | `3` | Réseaux d'évolution des syndromes et différenciation quantitative |
| [`tcm-index-herbs`](https://github.com/tcm-index/tcm-index-herbs) | herbs | `2` | Pharmacologie systémique et alertes de sécurité CYP450/DDI |

## Anatomie d'un sujet

Chaque dossier complet contient les neuf ressources suivantes (30 301 sujets complets sur 30 324 ; les 23 dossiers partiellement générés sont listés dans `hub_stats.json`).

| Fichier | Contenu |
| :--- | :--- |
| `00_cluster_stats_report.json` | Statistiques agrégées anonymisées en JSON (fréquences, pourcentages, Top-N) |
| `01_cluster_stats_tables.md` | Tableaux Markdown à trois lignes, prêts pour la publication |
| `03_review_paper_zh.md` | Corps de revue en chinois simplifié |
| `04_review_paper_en.md` | Corps de revue en anglais |
| `05_review_paper_zhtw.md` | Corps de revue en chinois traditionnel |
| `06_review_paper_zh.tex` | Source LaTeX (chinois simplifié) |
| `07_review_paper_en.tex` | Source LaTeX (anglais) |
| `08_seo_metadata_6lang.json` | Métadonnées SEO / découvrabilité en 6 langues |
| `README.md` | README par sujet avec bloc de citation et navigation |

## Couverture multilingue

Corps de revue : 简体中文 / English / 繁體中文. Métadonnées SEO et README du hub : `zh-CN`, `zh-TW`, `en`, `ja`, `fr`, `es`. Le frontmatter Hugging Face / ModelScope déclare `language: [en, zh, ja, fr, es]` (le chinois simplifié et traditionnel partagent le code `zh` sur ces plateformes).

## Anonymisation et conformité

- **Statistiques agrégées uniquement.** Tous les fichiers JSON / Markdown / LaTeX contiennent des statistiques de fréquences agrégées anonymisées et des textes narratifs synthétisés par IA. Aucune donnée patient, aucune information personnelle identifiable, aucun texte clinique protégé.
- **Aucun original protégé.** Aucune reproduction intégrale d'articles, monographies, pharmacopées ou bases propriétaires protégés par le droit d'auteur ; les termes et entités sont normalisés en codes et libellés structurés.
- **Pas d'avis clinique.** Les alertes CYP450/DDI et les pourcentages de contre-indication gravidique sont des signaux bibliométriques destinés à la recherche et à l'indexation, et non une aide à la décision clinique ou un conseil de prescription.
- **Licence ouverte.** Publié sous CC BY 4.0. Attribution à TRANSCEND DATA LLC et lien vers `https://www.tcmindex.top` obligatoires ; citez le DOI dès son attribution.
- **Opérateur.** TRANSCEND DATA LLC (Wyoming, États-Unis) · https://www.tcmindex.top

## Comment citer

Un fichier `CITATION.cff` (CFF 1.2.0) lisible par machine est fourni à la racine. Avant l'attribution du DOI Zenodo, utilisez ce modèle BibTeX — le champ `doi` est un espace réservé que `inject_doi.py` remplace automatiquement :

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

`CITATION.cff` alimente également le bouton « Cite this repository » de GitHub et le hook GitHub Release de Zenodo.

## État des DOI

Le Concept DOI du hub et les quatre DOI de sous-corpus sont en attente. Renseignez `doi_registry.json`, puis lancez `python inject_doi.py` pour mettre à jour tous les README, `CITATION.cff`, `.zenodo.json` et générer le fichier d'import du site.

| Ressource | DOI (à attribuer) | Résolution |
| :--- | :--- | :--- |
| Hub · Concept DOI | `10.5281/zenodo.PENDING_HUB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HUB_DOI |
| tcm-index-formulas | `10.5281/zenodo.PENDING_FORMULA_DOI` | https://doi.org/10.5281/zenodo.PENDING_FORMULA_DOI |
| tcm-index-diseases | `10.5281/zenodo.PENDING_DISEASE_DOI` | https://doi.org/10.5281/zenodo.PENDING_DISEASE_DOI |
| tcm-index-syndromes | `10.5281/zenodo.PENDING_SYNDROME_DOI` | https://doi.org/10.5281/zenodo.PENDING_SYNDROME_DOI |
| tcm-index-herbs | `10.5281/zenodo.PENDING_HERB_DOI` | https://doi.org/10.5281/zenodo.PENDING_HERB_DOI |

## Pour les agents IA

Ce dépôt est conçu pour être lisible par les agents. Commencez par `SKILL.md`, puis chargez les compétences ciblées dans `skills/`.

API REST en production (contrat de la passerelle Cloudflare Workers, identique à `website/src/services/tcmApi.ts`) :

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc|n_asc|title`, `lang`, `page`, `page_size`) | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Papers](https://www.tcmindex.top/www/fr/papers/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Themes](https://www.tcmindex.top/www/fr/themes/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [API docs](https://www.tcmindex.top/www/fr/developers/index.html) |

Référence complète REST API / MCP : [Documentation développeurs / API](https://www.tcmindex.top/www/fr/developers/index.html).

Surface d'outils MCP (JSON-RPC 2.0, déploiement privé / entreprise) : `/mcp/tools/clinical_cot_reasoning` (chaîne CoT des quatre examens et topologie de transmission des syndromes) et le bac à sable de vérification CYP450/DDI. L'accès public en lecture passe par les points REST ci-dessus ; le déploiement MCP Server relève de l'offre entreprise.

## Procédure de renseignement des DOI

1. Attribuez les DOI sur Zenodo (Concept DOI du hub + 4 sous-corpus) ou Figshare.
2. Modifiez `doi_registry.json` — remplacez les cinq valeurs `10.5281/zenodo.PENDING_*_DOI`.
3. `python inject_doi.py --check` pour valider, puis `python inject_doi.py` (ou `--dry-run` d'abord).
4. Importez `doi_export_for_website.json` dans la table d'index des articles D1 de `www.tcmindex.top`.
5. Commitez, posez un tag Release et laissez le hook GitHub de Zenodo attribuer le DOI de version.

## Licence et contact

Sous licence **CC BY 4.0**. Opéré par **TRANSCEND DATA LLC (Wyoming, USA)** · https://www.tcmindex.top · Titres de jeux de données, slugs et tags par plateforme : `repo_naming_manifest.json`.

---

Statistiques issues d'un balayage complet de `Paper_Workspaces_4Domains`, reproductibles via `hub_stats.json`.
