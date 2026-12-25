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

## Portails de catégories détaillées (Deep Category Portals)

Tous les liens ci-dessous sont construits pour la locale `fr` de ce README. Chaque URL de catégorie provient de la liste blanche sitemap publiée (`website/public/sitemap_core.xml`) et les slugs retenus sont les catégories réelles les plus fréquentes de `theme_label_stats` — aucun slug inventé. Les raccourcis de recherche utilisent le paramètre réel `search/index.html?q=...`.

### Listes des revues des quatre corpus

| Corpus | Liste des revues |
| :--- | :--- |
| Formula | [Reviews](https://www.tcmindex.top/www/fr/papers/formula/index.html) |
| Disease | [Reviews](https://www.tcmindex.top/www/fr/papers/disease/index.html) |
| Syndrome | [Reviews](https://www.tcmindex.top/www/fr/papers/syndrome/index.html) |
| Herb | [Reviews](https://www.tcmindex.top/www/fr/papers/herb/index.html) |

### Pages de catégories thématiques les plus fréquentes

Les pages de catégories suivent la route réelle `/www/{lang}/themes/{domain}/{slug}.html` ; `Entities` est le nombre d'entités indexées pour chaque catégorie.

| Domaine | Slug de catégorie (réel) | Entités | Page de catégorie |
| :--- | :--- | ---: | :--- |
| `formula` | `F1__清热剂` | 11,236 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F1__%E6%B8%85%E7%83%AD%E5%89%82.html) |
| `formula` | `F1__温里剂` | 9,558 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F1__%E6%B8%A9%E9%87%8C%E5%89%82.html) |
| `formula` | `F1__补益剂` | 9,018 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F1__%E8%A1%A5%E7%9B%8A%E5%89%82.html) |
| `formula` | `F1__清热解毒剂` | 4,322 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F1__%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92%E5%89%82.html) |
| `formula` | `F1__解表剂` | 2,986 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F1__%E8%A7%A3%E8%A1%A8%E5%89%82.html) |
| `formula` | `F5__清热主导型` | 35,815 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F5__%E6%B8%85%E7%83%AD%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F5__补益主导型` | 17,864 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F5__%E8%A1%A5%E7%9B%8A%E4%B8%BB%E5%AF%BC%E5%9E%8B.html) |
| `formula` | `F4__归肝经` | 48,962 | [Category page](https://www.tcmindex.top/www/fr/themes/formula/F4__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `disease` | `Dis1__皮肤科` | 2,142 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis1__%E7%9A%AE%E8%82%A4%E7%A7%91.html) |
| `disease` | `Dis1__中医内科` | 1,824 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__消化内科` | 1,531 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis1__%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91.html) |
| `disease` | `Dis1__急诊科` | 1,829 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis1__%E6%80%A5%E8%AF%8A%E7%A7%91.html) |
| `disease` | `Dis1__中医外科` | 1,681 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis1__%E4%B8%AD%E5%8C%BB%E5%A4%96%E7%A7%91.html) |
| `disease` | `Dis2__ICD_R_类` | 1,633 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis2__ICD_R_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_L_类` | 1,602 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis2__ICD_L_%E7%B1%BB.html) |
| `disease` | `Dis2__ICD_K_类` | 1,156 | [Category page](https://www.tcmindex.top/www/fr/themes/disease/Dis2__ICD_K_%E7%B1%BB.html) |
| `syndrome` | `Syn1__脾系病证` | 31,836 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn1__%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肝系病证` | 28,266 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn1__%E8%82%9D%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__心系病证` | 22,433 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn1__%E5%BF%83%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肺系病证` | 19,106 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn1__%E8%82%BA%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn1__肾系病证` | 17,295 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn1__%E8%82%BE%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__大肠系病证` | 7,319 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn2__%E5%A4%A7%E8%82%A0%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `Syn2__经络系病证` | 6,841 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/Syn2__%E7%BB%8F%E7%BB%9C%E7%B3%BB%E7%97%85%E8%AF%81.html) |
| `syndrome` | `label__累及脾` | 31,836 | [Category page](https://www.tcmindex.top/www/fr/themes/syndrome/label__%E7%B4%AF%E5%8F%8A%E8%84%BE.html) |
| `herb` | `Herb1__归肝经` | 12,286 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb1__%E5%BD%92%E8%82%9D%E7%BB%8F.html) |
| `herb` | `Herb1__归肺经` | 9,230 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb1__%E5%BD%92%E8%82%BA%E7%BB%8F.html) |
| `herb` | `Herb1__归胃经` | 9,129 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb1__%E5%BD%92%E8%83%83%E7%BB%8F.html) |
| `herb` | `Herb1__归脾经` | 8,384 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb1__%E5%BD%92%E8%84%BE%E7%BB%8F.html) |
| `herb` | `Herb3__影响CYP_A` | 22,444 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_A.html) |
| `herb` | `Herb3__影响CYP_C` | 21,924 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb3__%E5%BD%B1%E5%93%8DCYP_C.html) |
| `herb` | `Herb3__影响P-gp` | 21,920 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/Herb3__%E5%BD%B1%E5%93%8DP-gp.html) |
| `herb` | `label__归肝经__平` | 4,034 | [Category page](https://www.tcmindex.top/www/fr/themes/herb/label__%E5%BD%92%E8%82%9D%E7%BB%8F__%E5%B9%B3.html) |

### Raccourcis de recherche globale

| Requête | Lien direct |
| :--- | :--- |
| `清热解毒` | [Search](https://www.tcmindex.top/www/fr/search/index.html?q=%E6%B8%85%E7%83%AD%E8%A7%A3%E6%AF%92) |
| `归肝经` | [Search](https://www.tcmindex.top/www/fr/search/index.html?q=%E5%BD%92%E8%82%9D%E7%BB%8F) |
| `CYP450` | [Search](https://www.tcmindex.top/www/fr/search/index.html?q=CYP450) |
| `脾系病证` | [Search](https://www.tcmindex.top/www/fr/search/index.html?q=%E8%84%BE%E7%B3%BB%E7%97%85%E8%AF%81) |
| `消化内科` | [Search](https://www.tcmindex.top/www/fr/search/index.html?q=%E6%B6%88%E5%8C%96%E5%86%85%E7%A7%91) |
| `解表剂` | [Search](https://www.tcmindex.top/www/fr/search/index.html?q=%E8%A7%A3%E8%A1%A8%E5%89%82) |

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

Un `CITATION.cff` (CFF 1.2.0) lisible par machine est fourni à la racine. **Les citations principales** sont les deux DOI permanents déjà attribués ci-dessous (Hugging Face et Kaggle) ; le Concept DOI Zenodo reste une réserve facultative, `PENDING`.

**Hugging Face (citation principale)**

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

**Kaggle (citation principale)**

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

`CITATION.cff` déclare les deux DOI dans `identifiers` et alimente le bouton « Cite this repository » de GitHub. Les champs Zenodo restent facultatifs : une fois le DOI attribué, renseignez `zenodo_hub_doi` dans `doi_registry.json` puis lancez `python inject_doi.py`.

Zenodo est désormais archivé automatiquement via le hook GitHub Release ; le dernier DOI dynamique s'obtient sur [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235).

## État des DOI

Les deux **DOI principaux attribués** figurent en tête et constituent les citations canoniques. Les cinq entrées Zenodo sont des **réserves facultatives** (`PENDING`) : aucun badge n'est affiché et elles ne bloquent pas la publication. Une fois Zenodo synchronisé, renseignez `doi_registry.json` et lancez `python inject_doi.py` pour mettre à jour tous les README, `CITATION.cff`, `.zenodo.json` et le fichier d'import du site.

L'archivage Zenodo est **actif** via le hook GitHub Release ; le dernier DOI dynamique se résout sur [latestdoi](https://zenodo.org/badge/latestdoi/1511380235).

| Ressource | Plateforme | DOI | Statut | Résolution |
| :--- | :--- | :--- | :--- | :--- |
| **Hub · Hugging Face Dataset** | Hugging Face | `10.57967/hf/12804` | **Active / Minted** | [https://doi.org/10.57967/hf/12804](https://doi.org/10.57967/hf/12804) |
| **Hub · Kaggle Dataset** | Kaggle | `10.34740/KAGGLE/DSV/25032714` | **Active / Minted** | [https://doi.org/10.34740/KAGGLE/DSV/25032714](https://doi.org/10.34740/KAGGLE/DSV/25032714) |
| Hub · Zenodo Concept DOI (GitHub-linked) | Zenodo | `10.5281/zenodo.PENDING_HUB_DOI` (concept reserve) | **Active (GitHub-linked)** | [https://zenodo.org/badge/latestdoi/1511380235](https://zenodo.org/badge/latestdoi/1511380235) |
| tcm-index-formulas (optional) | Zenodo | `10.5281/zenodo.PENDING_FORMULA_DOI` | Optional / PENDING | — |
| tcm-index-diseases (optional) | Zenodo | `10.5281/zenodo.PENDING_DISEASE_DOI` | Optional / PENDING | — |
| tcm-index-syndromes (optional) | Zenodo | `10.5281/zenodo.PENDING_SYNDROME_DOI` | Optional / PENDING | — |
| tcm-index-herbs (optional) | Zenodo | `10.5281/zenodo.PENDING_HERB_DOI` | Optional / PENDING | — |

## Pour les agents IA

Ce dépôt est conçu pour être lisible par les agents. Commencez par `SKILL.md`, puis chargez les compétences ciblées dans `skills/`.

API REST en production (contrat de la passerelle Cloudflare Workers, identique à `website/src/services/tcmApi.ts`) :

| Endpoint | Purpose | Docs / Live |
| :--- | :--- | :--- |
| `GET /api/v1/papers` | List/filter review papers (`domain`, `q`, `dim`, `only_full`, `sort=n_desc\|n_asc\|title`, `lang`, `page`, `page_size`) | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/papers/overview` | Aggregate counts for the four corpora | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}` | Full paper detail: `stats`, `seo`, `tables_markdown`, `body_markdown`, `tex_urls`, `pdf_urls`, `files` | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/papers/{domain}/{folder}/tex` · `/pdf` | LaTeX / PDF asset resolution | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/search` | Cross-domain entity search (`q`, `domain`, `lang`) | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/entity/{domain}/{code}` · `/api/v1/resolve/{code_or_alias}` | Entity detail and alias resolution | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/catalog/{domain}` · `/api/v1/themes/overview` · `/api/v1/themes/{domain}/{category_slug}` | Catalog and theme taxonomy | [Search](https://www.tcmindex.top/www/fr/search/index.html) |
| `GET /api/v1/health` · `/api/v1/entitlements` | Health check and access-tier matrix | [Search](https://www.tcmindex.top/www/fr/search/index.html) |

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
